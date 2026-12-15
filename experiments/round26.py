from itertools import product
from math import gcd
import sympy as s

def vp(n,p):
    v=0
    while n%p==0:
        n//=p;v+=1
    return v

def f(x):return x**5-25*x**3-7*x*x+116*x-45
for k,q,roots in [(1,8821,[466,2829,3690,5215,5442]),(2,3433,[173,1360,1518,1856,1959]),(3,12433,[1400,5518,8595,10567,11219]),(4,37537,[6501,9079,9502,13471,36521])]:
    assert s.isprime(q) and vp(q-1,2)==k+1
    assert len(set(x%q for x in roots))==5 and all(f(x)%q==0 for x in roots)
    print('binary candidate',q,'depth',k,'verified split')
q=19751;roots=[-303,-2817,-7744,9298,1566]
assert s.isprime(q) and vp(q-1,5)==3
assert len(set(x%q for x in roots))==5 and all(f(x)%q==0 for x in roots)
assert vp(10267-1,3)==1
assert 60*2*5==600
for h,a,b in [(6,8,25),(10,4,9),(15,8,25),(1,16,9)]:
    assert gcd(a,b)==1
    actual={(j%(h*a),j%(h*b)) for j in range(h*a*b)}
    expected={(x,y) for x,y in product(range(h*a),range(h*b)) if x%h==y%h}
    assert actual==expected and len(actual)==h*a*b
for h in (2,4,8):
    for n in (2,3,4):
        m=2**n
        def delta(v):return tuple((v[(i-1)%h]-v[i])%m for i in range(h))
        T=list(product((0,m//2),repeat=h))
        assert {delta(v) for v in T}=={v for v in T if sum(v)%m==0}
print('Round 26 exact arithmetic and finite tests passed.')
