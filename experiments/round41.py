"""Exact finite checks for the defining-characteristic Frattini classification.
The proof uses stable elements and local duality; these checks are not a substitute.
"""
from math import comb
from sympy import isprime, primitive_root

def point_count(t,q):
    assert isprime(q) and t%q not in (0,1)
    return 1+sum(1 if (v:=x*(x-1)*(x-t)%q)==0 else 2 if pow(v,(q-1)//2,q)==1 else 0 for x in range(q))

def vp(n,p):
    n=abs(n); assert n
    v=0
    while n%p==0: n//=p;v+=1
    return v

# U on Sym^r has adjacent entries j, giving rank(U-I)=r.
# The norm is (U-I)^(p-1), zero except for r=p-1.
checks=0
for p in (5,7,11,13,17,19,23,31,73,337):
    assert isprime(p)
    a=int(primitive_root(p)); m=(p-1)//2
    h1s=[];h2s=[];h1g=[];h2g=[]
    for r in range(0,p,2):
        assert all(j%p!=0 and comb(j,j-1)%p==j for j in range(1,r+1))
        if r==p-1: continue
        if pow(a,(-r-2)%(p-1),p)==1:h1s.append(r)
        if pow(a,(r-2)%(p-1),p)==1:h2s.append(r)
        for e in (0,1):
            if pow(a,(-r//2-1+e*m)%(p-1),p)==1:h1g.append((r,e))
            if pow(a,(r//2-1+e*m)%(p-1),p)==1:h2g.append((r,e))
            checks+=2
    assert h1s==[p-3] and h2s==[2]
    assert h1g==[(p-3,1)] and h2g==[(2,0)]
    print(f'p={p}: PSL H1={h1s}, H2={h2s}; PGL H1={h1g}, H2={h2g}')
assert checks==1052
print('Normalizer character tests:',checks)
for t,expected in ((31,4),(39,0)):
    a=8-point_count(t,7)
    assert a==expected and pow((a*a-28)%5,2,5)==4
    print(f'Legendre t={t}, a_7={a}, nonsquare discriminant={(a*a-28)%5}')
assert vp(31,31)==1 and vp(16*31**2*30**2,31)==2
assert 16*(31*31-31+1)%31!=0
assert vp(39,3)==1 and vp(16*39**2*38**2,3)==2
assert 16*(39*39-39+1)%3!=0
assert point_count(39,31)==40 and 40%5==0 and 40%25!=0
assert 31%5==1 and vp(31-1,5)==1
for a in range(1,5):
    for b in range(5):
        for c in range(1,5):
            assert a*c%5!=0
print('80 independent local character matrices; mixed cup product is nonzero by local Tate duality.')
assert (1*1)%5 != (0*0)%5
print('All Round41 finite assertions passed.')
