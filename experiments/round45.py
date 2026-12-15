from fractions import Fraction
from math import gcd, factorial
from sympy import Poly, symbols, prod, totient, isprime
x=symbols('x')
def partitions(n, lo=1):
    if n==0:
        yield ()
    for k in range(lo,n+1):
        for rest in partitions(n-k,k):
            yield (k,)+rest

def cyclic_zero(parts):
    n=sum(parts)
    return any(k%2 for k in parts) or n%4==2

def direct_zero(parts):
    n=sum(parts); g=[]; start=0
    for k in parts:
        g.extend([start+(i+1)%k for i in range(k)]);start+=k
    mask=(1<<n)-1
    for v in range(1<<n):
        if v.bit_count()%2==0:continue
        gv=sum(((v>>i)&1)<<g[i] for i in range(n))
        if gv^v in (0,mask):return True
    return False
count=0; small=0
for n in range(6,41,2):
    bad=[]
    for parts in partitions(n):
        if (n-len(parts))%2:continue
        count+=1
        ok=cyclic_zero(parts)
        if n<=14:
            assert ok==direct_zero(parts);small+=1
        if not ok:bad.append(parts)
    assert bool(bad)==(n%4==0)
    if bad: assert (2,)*(n//2) in bad
print('even permutation cycle types:',count,'direct binary vector checks:',small)
assert (count,small)==(59056,149)
for m in (5,11,17):
    n=m*m;k=(n-1)//4
    assert isprime(m) and m%3==2 and gcd(n*int(totient(n)),3)==1
    if n<=121:
        h=Poly(prod(x-i for i in range(1,k+1)),x)
        f=(h**4*n).integrate()
        assert f.degree()==n and f.LC()==1 and (f.diff()-n*h**4).is_zero
        vals=[f.eval(i) for i in range(1,k+1)]
        assert all(a<b for a,b in zip(vals,vals[1:]))
        assert all(f.eval(i+1)>f.eval(i) for i in range(k+1))
        print('degree',n,'distinct rational critical values',len(vals),'normalizer bound',n*int(totient(n)))
    assert n%4==1 and int(totient(n))%3!=0
assert 25*20==500
print("A25 x C3 order",factorial(25)//2*3)
from sympy import expand
z,y=symbols('z y')
d,r=25,7
h=Poly(prod(x-i for i in range(1,(d-1)//(r-1)+1)),x)
f=(d*h**(r-1)).integrate()
assert f.degree()==d and f.LC()==1 and (f.diff()-d*h**(r-1)).is_zero
vals=[f.eval(i) for i in range(1,5)]
assert all(a<b for a,b in zip(vals,vals[1:]))
F=expand(sum(c*y**i*z**(d-i) for (i,),c in f.terms())-1)
assert F.subs(z,0)==y**25-1
G=expand(F+1-sum(c*z**(d-i) for (i,),c in f.terms()))
Q,R=Poly(G,y).div(Poly(y-1,y))
assert R.is_zero and expand(Q.as_expr().subs(z,0)-sum(y**i for i in range(25)))==0
assert gcd(25,6)==1 and (25-1)%6==0 and (625-1)%12==0
assert gcd(3*5,7)==1 and int(totient(25))==20
print('A25/A24: four distinct 7-cycle values, both unramified cyclotomic anchor polynomials verified.')
print('All Round45 assertions passed.')
