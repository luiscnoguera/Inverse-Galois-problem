from math import isqrt
from fractions import Fraction
from sympy import isprime

D=30
for k in range(1,10000):
    w=1+D*k
    p=w*w+5*D*D
    q=w*w+10*D*D
    if isprime(p) and isprime(q):
        break
else:
    raise AssertionError("No simultaneous primes in range")
assert (k,w,p,q)==(2,61,8221,12721)
assert p==90**2+11**2
assert q==89**2+3*40**2
t=Fraction(4500,3721)
assert 1+t==Fraction(90,w)**2+Fraction(11,w)**2
assert 1+2*t==Fraction(89,w)**2+3*Fraction(40,w)**2
print("Simultaneous norm certificates verified:",t,p,q)
# This illustrates the Brauer specialization lemma. It does not
# certify a full symmetric field or the conditional existence theorem.
