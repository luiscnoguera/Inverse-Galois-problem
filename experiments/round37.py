"""Exact counterexample to naive fusion, from the R34 elliptic curve."""
from fractions import Fraction as F
from math import isqrt
import sympy as sy
x,r,s=sy.symbols("x r s")
f=x*(x-r)*(x-s)
assert sy.expand(sy.diff(f,x)**2+4*f*(r+s-2*x)-(x*x-r*s)**2)==0
R,S=4996875,7422987
M,U,V=F(-103077,628),F(224183,628),F(273481,628)
a,b=M*M,39*M*U*V
assert b*b==a*(a-R)*(a-S)
z=(a*a-R*S)**2/(4*b*b)
assert z==F(85127404442723789443866928933589180398489,245101840304943457216449192757824)
def square(q):return q>=0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator
assert square(z) and not square(z-1)
assert (z-1).numerator%5==0 and (z-1).numerator%25!=0
assert not square(z*(z-1))
# F2^2: diagonal inertia projects onto each factor but misses a common quotient.
N={(0,0),(1,0),(0,1),(1,1)};D={(0,0),(1,1)}
assert len({x[0] for x in D})==len({x[1] for x in D})==2
assert len(N)//len(D)==2
print("Round37: doubling identity, exact nontrivial individual specializations and fusion defect verified.")
