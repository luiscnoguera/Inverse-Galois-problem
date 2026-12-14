"""Reproducible arithmetic checks; not a proof of the arithmetic geometry."""
import sympy as s
from sympy.combinatorics import Permutation, PermutationGroup

x,t=s.symbols("x t")
for f,q,r,roots,order in [(x**3-2,31,4,[4,7,20],48),(x**4-x-1,83,24,[24,69,76,80],384)]:
    assert s.isprime(q)
    assert all(int(f.subs(x,a))%q==0 for a in roots)
    assert len(set(roots))==s.degree(f,x)
    v=int(f.subs(x,r))
    assert v%q==0 and v%(q*q)!=0
    print("polynomial:",s.expand(f.subs(x,x*x+r)),"disc(base):",s.discriminant(f,x),"private valuation:",q,r,v,"proved group order:",order)
assert s.Poly(x**4-x-1,x,modulus=2).is_irreducible
assert s.Poly(x**3+3*x**2+2*x-2,x,modulus=7).is_irreducible
assert s.rem(x**4-x-1,(x-3)*(x**3+3*x**2+2*x-2),x).expand().subs(x,0)%7==0  # full congruence checked below
assert s.Poly(x**4-x-1-(x-3)*(x**3+3*x**2+2*x-2),x,modulus=7).is_zero
a=Permutation(0,1,size=4); b=Permutation(1,2,size=4); c=Permutation(2,3,size=4)
assert PermutationGroup(a,b,c).order()==24 and PermutationGroup(a).order()==2
a=Permutation(0,1)(2,3); b=Permutation(0,2,4)
assert PermutationGroup(a,b).order()==60 and (a*b).order()==5
for n in [9,25,49,81,225]:
    assert s.integer_nthroot(n,2)[1] and n%8==1 and ((n-1)//2)%4==0
    print("affine:",n,"unit order:",s.totient(n),"transpositions:",(n-1)//2)
n=9
F=s.integrate(n*s.prod((x-j)**2 for j in range(1,(n-1)//2+1)),x)
vals=[F.subs(x,j) for j in range(1,(n-1)//2+1)]
assert len(set(vals))==len(vals)
assert s.expand(s.discriminant(F-t,x)-n**n*s.prod((v-t)**2 for v in vals))==0
print("F9:",F,"critical values:",vals)
for ell,q,r in [(2,5,29),(3,19,487),(5,101,9551)]:
    assert s.isprime(q) and s.isprime(r)
    assert (q-1)%(ell**2)==0 and (r-1)%(ell**2)==0
    assert pow(q,(r-1)//ell,r)==1 and pow(r,(q-1)//ell,q)==1
    assert (q-1)%(2*ell)==0 and (r-1)%(2*ell)==0
    print("common quotient:",ell,q,r)
print("All arithmetic checks passed.")

# Round 3: symbolic identities; these do not certify the arithmetic geometry.
u,s0=s.symbols("u s0")
D=s0-(s0-1)*u**2
N=-s0+2*(s0-1)*u-(s0-1)*u**2
Y=s0-2*s0*u+(s0-1)*u**2
assert s.expand(s0*N**2-D**2-(s0-1)*Y**2)==0
R=2*(u*u-2*u+2)**2/(u*u-2)**2
assert s.cancel(R-1-(u*u-4*u+2)**2/(u*u-2)**2)==0
assert s.cancel(R.subs(u,s.Rational(1,2))-2)!=0  # nonconstant check
for n in [9,10]:
    f=x**n-t*x+t
    assert s.expand(s.discriminant(f,x)-(-1)**(n*(n-1)//2)*t**(n-1)*(n**n-(n-1)**(n-1)*t))==0
assert 60**6==46656000000
print("Round 3 symbolic identities passed.")
