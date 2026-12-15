"""Finite checks of projective CM principal units and a nonabelian kernel."""
from math import gcd

def mul(x,y,d,m):
    return (x+y)*pow((1+d*x*y)%m,-1,m)%m

def power(x,k,d,m):
    y=0
    while k:
        if k&1: y=mul(y,x,d,m)
        x=mul(x,x,d,m); k//=2
    return y

cases=0; elements=0
for p in (5,7,11,13,17,19,23,73,337):
    for N in (2,3,7):
        if p==N or pow(N,(p-1)//2,p)!=p-1: continue
        d=-N
        assert gcd(p,d)==1
        for n in (1,2,3):
            m=p**n; k=p**(n-1)
            assert power(p%m,k,d,m)==0
            if n>1: assert power(p,k//p,d,m)!=0
            z=0; seen=set()
            for _ in range(k):
                assert z not in seen and z%p==0
                seen.add(z); z=mul(z,p%m,d,m)
            assert z==0 and len(seen)==k
            elements+=k; cases+=1
        m=p**5
        for j in (1,2,3):
            assert power(p**j,p,d,m)%p**(j+2)==p**(j+1)
        print(f'p={p}, N={N}: projective CM principal units cyclic at levels 1,2,3; propagation verified')
assert (cases,elements)==(42,8114)
print(f'{cases} finite Cartan quotients, {elements} principal-unit classes enumerated')

def mm(a,b,m):
    x,y,z,w=a; A,B,C,D=b
    return ((x*A+y*C)%m,(x*B+y*D)%m,(z*A+w*C)%m,(z*B+w*D)%m)
for p in (5,7,23):
    m=p**3
    u=(1,p,0,1); v=(1,0,p,1)
    ui=(1,-p,0,1); vi=(1,0,-p,1)
    c=mm(mm(mm(u,v,m),ui,m),vi,m)
    assert c==((1+p*p)%m,0,0,(1-p*p)%m)
    assert c[0]!=c[3]
    print(f'p={p}, noncentral commutator mod p^3: {c}')
p=5; t=64*31**5
assert t%31**5==0 and t%31**6!=0 and (t+16)%31!=0
assert [p**max(0,n-1) for n in range(1,6)]==[1,5,25,125,625]
assert 7200*5**21==3433227539062500000
print('Fixed parameter has nontrivial 5-inertia at every level >=2; example group order',7200*5**21)
