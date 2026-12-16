"""Round 51 exact arithmetic controls. Requires sympy; no external data."""
from itertools import product
from math import isqrt
import sympy as s
x=s.symbols('x')
def f(b):
    return x**7-22*x**6+141*x**5-(202+b)*x**4+(b-430)*x**3+768*x**2+320*x-512
for b in (1,452):
    for p,degrees in ((11,[7]),(41,[1,2,4])):
        factors=s.factor_list(f(b),modulus=p)[1]
        assert all(e==1 for _,e in factors)
        assert sorted(s.degree(g,x) for g,_ in factors)==degrees
    assert s.Poly(f(b),x).count_roots(-s.oo,s.oo)==(7 if b==1 else 3)
assert (452-1)%(11*41)==0
st=s.sturm(f(452),x)
assert [s.degree(g,x) for g in st]==list(range(7,-1,-1))
plus=[int(s.sign(s.LC(s.Poly(g,x)))) for g in st]
minus=[v*(-1)**s.degree(g,x) for g,v in zip(st,plus)]
assert plus==[1,1,1,-1,-1,-1,1,1]
assert minus==[-1,1,-1,-1,1,-1,-1,1]
assert sum(a!=b for a,b in zip(minus,minus[1:]))-sum(a!=b for a,b in zip(plus,plus[1:]))==3
q=5881
assert q%840==1 and all(q%p for p in range(2,isqrt(q)+1))
g=x**3+12*x+75
assert g.subs(x,-4)<0<g.subs(x,-3) and s.discriminant(g,x)==-27*q
assert s.Poly(g,x).is_irreducible
for a,r,z in [(-1,75,16),(2,97,42),(3,77,4),(5,99,28),(7,83,12)]:
    assert r*r-q==a*z*z
    assert pow(a%q,(q-1)//2,q)==1
D={(-1)**e*2**f*3**g*5**h*7**i for e,f,g,h,i in product(range(2),repeat=5)}
assert len(D)==32 and all(abs(d)%q!=0 for d in D)
assert pow(11,(q-1)//2,q)==q-1
print('PSL2(7): two congruences, real obstruction, Sturm certificate verified.')
print('Outer descent: q=5881, irreducible cubic, five exact norm identities, 32 squareclasses, negative d=11 verified.')
