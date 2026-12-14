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

# Round 4: finite projective permutation certificates and exact quintic factors.
def projective_perm(p,a,b,c,d):
    def image(j):
        if j==p:
            return p if c%p==0 else a*pow(c,-1,p)%p
        den=(c*j+d)%p
        return p if den==0 else (a*j+b)*pow(den,-1,p)%p
    return Permutation([image(j) for j in range(p+1)])
for p in [5,7,11,13,17,19,29,31,41]:
    k,m=(2,4) if p%8 in [3,5] else (3,6)
    assert s.legendre_symbol(k,p)==-1
    A=projective_perm(p,0,-1,k,0)
    C0=projective_perm(p,1,1,0,1)
    assert A.order()==2 and C0.order()==p and (A*C0).order()==m
    assert PermutationGroup(A,C0).order()==p*(p*p-1)
    print("PGL2 triple",p,k,m,p*(p*p-1))
a=s.Rational(3125,256)
for n in [5,6,7,8,9,10,11,12]:
    eps=(-1)**(n*(n-1)//2); C=(n-1)**(n-1)
    if n%2:
        T=s.Rational(n**n,C)-eps*u**2
        assert s.cancel(eps*(s.Rational(n**n,C)-T)-u**2)==0
    else:
        T=n**n/(C+eps*u**2)
        assert s.cancel(eps*(n**n/T-C)-u**2)==0
z=s.symbols("z")
P=(z*z-1)*(2+z)**2-a
Q=(z*z-1)*(2-z)**2-a
assert s.gcd(P,Q)==1 and s.discriminant(P,z)!=0 and s.discriminant(Q,z)!=0
assert all(f.subs(z,j)!=0 for f in [P,Q] for j in [0,1,-1,2,-2])
for q,r,expected in [(23,7,[(5,),(1,2,2)]),(47,12,[(1,2,2),(5,)]),(97,10,[(5,),(1,1,3)]),(167,62,[(1,1,3),(5,)])]:
    assert s.isprime(q) and r*r%q==3 and s.legendre_symbol(2,q)==1
    types=[]
    for sign in [-1,1]:
        T=(-459*pow(256,-1,q)+sign*8*r)%q
        fs=s.factor_list(s.Poly(x**5-T*x+T,x,modulus=q))[1]
        assert all(mult==1 for _,mult in fs)
        types.append(tuple(sorted(f.degree() for f,_ in fs)))
    assert types==expected
    print("order 14400 certificate:",q,r,types)
assert 60**2*4==14400
print("Round 4 checks passed.")

# Round 5: exact rank witness, spin-obstruction parity and cubic parameter.
from fractions import Fraction as Fr
px,py=Fr(-4),Fr(-4)
assert py**2==px*(px+2)*(px+6)
slope=(3*px**2+16*px+12)/(2*py)
xx=slope**2-8-2*px
yy=slope*(px-xx)-py
assert (xx,yy)==(Fr(1,4),Fr(15,8))
assert yy**2==xx*(xx+2)*(xx+6)
assert 9*xx+24==Fr(105,4)
assert s.expand((9*x+24)**3-756*(9*x+24)+4320-729*x*(x+2)*(x+6))==0
assert s.discriminant(x*(x+2)*(x+6),x)==2304
for n in range(5,100,2):
    r=(n-1)//2 if n%4==1 else (n-3)//2
    assert r%2==0 and ((r%4==2)==(n%8 in [5,7]))
a5=s.Rational(3125,256)-u*u
assert s.expand(s.discriminant(x**5-a5*x+a5,x)-(u*a5**2*16)**2)==0
w,h=s.symbols("w h")
orbit=[w,(w-1)/w,1/(1-w)]
hh=s.cancel(sum(orbit))
assert s.cancel(hh-(w**3-3*w+1)/(w*(w-1)))==0
assert s.cancel(s.prod(orbit)+1)==0
assert s.cancel(sum(orbit[i]*orbit[j] for i in range(3) for j in range(i+1,3))-hh+3)==0
f=x**3-h*x**2+(h-3)*x+1
assert s.expand(s.discriminant(f,x)-(h*h-3*h+9)**2)==0
assert s.Poly(f.subs(h,1),x).is_irreducible
print("Round 5 arithmetic and transformation identities passed.")
