"""Exact finite checks for modular outer-action and congruence recovery."""
from itertools import product
from random import Random
from sympy import isprime, factorint

I=(1,0,0,1); U=(1,1,0,1); X=(0,1,0,0)
def mm(a,b,m):
    x,y,z,w=a; A,B,C,D=b
    return ((x*A+y*C)%m,(x*B+y*D)%m,(z*A+w*C)%m,(z*B+w*D)%m)
def power(a,n,m):
    r=I
    while n:
        if n&1:r=mm(r,a,m)
        a=mm(a,a,m);n//=2
    return r
def add(a,b,m):return tuple((x+y)%m for x,y in zip(a,b))
def rank(v,p):
    v=[list(r) for r in v];r=0
    for j in range(len(v[0])):
        pivot=next((i for i in range(r,len(v)) if v[i][j]%p),None)
        if pivot is None:continue
        v[pivot],v[r]=v[r],v[pivot]
        z=pow(v[r][j],-1,p);v[r]=[z*a%p for a in v[r]]
        for i in range(len(v)):
            if i!=r:
                z=v[i][j];v[i]=[(a-z*b)%p for a,b in zip(v[i],v[r])]
        r+=1
    return r
rng=Random(40)
checks=0
for p in (5,7,23,73,337):
    assert isprime(p)
    for j in range(4):
        A=tuple(int(k==j) for k in range(4));s=(0,0,0,0)
        for i in range(p):s=add(s,mm(mm((1,i,0,1),A,p),(1,-i,0,1),p),p)
        assert s==(0,0,0,0)
    conj=[mm(mm((1,0,i,1),X,p),(1,0,-i,1),p) for i in (0,1,-1)]
    assert rank(conj,p)==3 and all((a+d)%p==0 for a,b,c,d in conj)
    samples=product(range(p),repeat=3) if p<=23 else ((rng.randrange(p),rng.randrange(p),rng.randrange(p)) for _ in range(4096))
    cnt=0
    for a,b,c in samples:
        M=mm((1+p*a,p*b,p*c,1-p*a),U,p*p)
        assert power(M,p,p*p)==(1,p,0,1)
        cnt+=1
    for j in range(1,5):
        m=p**(j+2)
        for A in ((1,0,0,-1),(0,1,0,0),(0,0,1,0)):
            M=tuple((i+p**j*a)%m for i,a in zip(I,A))
            assert power(M,p,m)==tuple((i+p**(j+1)*a)%m for i,a in zip(I,A))
    checks+=cnt
    print(f'p={p}: {cnt} lift powers; 4 conjugation sums; rank 3; 12 propagation checks')
assert checks==20827
print('Total first-layer powers:',checks)
assert pow(7,11,23)==22 and pow(7,36,73)==72
assert all(pow(x,168,337)==1 for x in (2,3,7)) and pow(5,168,337)==336
assert 12**2-19==125 and 337*19==6403
assert pow(2,2,5)==4 and factorint(125)=={5:3}
def count(t,q):
    assert isprime(q) and t%q not in (0,1)
    return 1+sum(1 if (v:=x*(x-1)*(x-t)%q)==0 else 2 if pow(v,(q-1)//2,q)==1 else 0 for x in range(q))
def vp(x,p):
    a=0
    while x%p==0:x//=p;a+=1
    return a
for p,t,q,n in ((23,28128,5,4),(23,2208,5,4),(73,98112,11,16)):
    assert vp(t,2)>=5 and vp(t,3)==1
    assert vp(256*(t*t-t+1)**3,2)-vp(t*t*(t-1)**2,2)<0
    assert count(t,q)==n
    a=q+1-n;d=(a*a-4*q)%p
    assert pow(d,(p-1)//2,p)==p-1
    assert (16*(t*t-t+1))%3!=0 and vp(16*t*t*(t-1)**2,3)==2
    print(f'E_{t}: ell={p}, Frobenius at {q}, trace={a}, nonsquare={d}; v3(Delta)=2')
assert count(28128,23)==24 and 28128%23==22 and 24%11!=0
assert 2208%23==0 and (23-1)%3!=0
assert 98112%73==0 and (73-1)%37!=0
print('Complementary odd-prime depth profiles verified from reduction data.')
for ell,d,N,target,bad,k,q,r,t_expected,j_expected,a_expected,delta_expected in (
    (23,-46,7,2,47,1,31,4,9,28,4,7),
    (73,146,7,2,5,1,11,5,6,7,2,33),
    (337,19,5,6403,3,2,61,18,49,6,-2,97)):
    ellstar=(-1)**((ell-1)//2)*ell
    assert ellstar*d==target*(ell if ell!=337 else 1)**2
    assert pow(N,(ell-1)//2,ell)==ell-1
    assert d%bad==1 and vp(abs(1-d),bad)==k and bad not in (2,ell,N)
    assert (N*k)%ell!=0
    assert r*r%q==d%q and q not in (2,3,ell,N) and q!=bad
    if N==5:assert (12*12-d)==125 and 125%bad!=0
    t=(7 if N==7 else 12+r)*(1+r)*pow((1-r)%q,-1,q)%q
    assert t==t_expected
    j=((t*t+13*t+49)*(t*t+5*t+1)**3 if N==7 else (t*t+10*t+5)**3)*pow(t,-1,q)%q
    assert j==j_expected and j not in (0,1728%q)
    w=j*pow((j-1728)%q,-1,q)%q;A=-3*w%q;B=-2*w%q
    a=-sum(0 if (v:=(x**3+A*x+B)%q)==0 else 1 if pow(v,(q-1)//2,q)==1 else -1 for x in range(q))
    delta=(a*a-4*q)%ell
    assert a==a_expected and delta==delta_expected and pow(delta,(ell-1)//2,ell)==ell-1
    print(f'Q-curve: ell={ell}, det squareclass {target}, pole {bad}: {-N*k}, trace {a} at {q}, nonsquare {delta}')
assert power((1,1,6,7),3,9)==I
print('Characteristic 3 negative control and all explicit Q-curve certificates passed.')
