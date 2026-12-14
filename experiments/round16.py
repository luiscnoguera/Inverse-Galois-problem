"""Round 16 exact finite checks. Does not certify the global arithmetic theorems."""
from itertools import product
from math import gcd
import sympy as s
x=s.symbols('x')
a=x**5-23*x**3+55*x*x-33*x-1
b=s.prod(x-i for i in range(5))-1
assert s.discriminant(a,x)==13613**2 and s.isprime(13613)
assert s.discriminant(b,x)==38569 and s.isprime(38569)
assert s.Poly(a,x).count_roots(-s.oo,s.oo)==s.Poly(b,x).count_roots(-s.oo,s.oo)==5
for q in (5,25):
    sl=gl=0
    for a0,b0,c0,d0 in product(range(q),repeat=4):
        det=(a0*d0-b0*c0)%q
        sl+=det==1
        gl+=gcd(det,q)==1
    assert sl==gl//(q-q//5)==120*(q//5)**3
    print('matrix counts',q,sl)
for n in range(1,7):
    print('level',n,'order',120*5**(3*(n-1)),'ramification bounds',2+3*(n-1),1+3*(n-1))
assert 120*5**9==234375000 and 120*5**12==29296875000
assert 2+3*3==11 and 1+3*3==10
# The real quartic radical and cyclic C8 obstruction.
z=s.sqrt(5)
assert s.simplify((5+z)*(5-z)/4)==5
assert all((5*j-j)%8==4 for j in (1,3,5,7))
assert 4%4==0 and 4%8!=0
print('Round 16 exact arithmetic passed.')
