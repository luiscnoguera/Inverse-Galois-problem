"""Round 15 exact arithmetic; group cohomology arguments are in ROUND-15.md."""
import sympy as s
from itertools import product
from math import lcm
x,a,t=s.symbols('x a t')
def fac(f,p):
    cs=[int(c.p)*pow(int(c.q),-1,p)%p for c in s.Poly(f,x).all_coeffs()]
    return s.Poly.from_list(cs,x,modulus=p).factor_list()[1]
def types(f,p):
    fs=fac(f,p)
    assert all(e==1 for _,e in fs)
    return tuple(sorted(g.degree() for g,e in fs))
f=x**5-23*x**3+55*x*x-33*x-1
assert s.discriminant(f,x)==13613**2 and s.isprime(13613)
assert s.Poly(f,x).count_roots(-s.oo,s.oo)==5
assert types(f,2)==(5,) and types(f,13)==(1,1,3)
assert s.Poly(f-(x-6308)*(x+5365)**2*(x-2211)**2,x,modulus=13613).is_zero
g=s.prod(x-i for i in range(5))-1
assert s.discriminant(g,x)==38569 and s.isprime(38569)
assert s.Poly(g,x).count_roots(-s.oo,s.oo)==5 and types(g,2)==(5,)
assert sorted((h.degree(),e) for h,e in fac(g,38569))==[(1,2),(3,1)]
C=8*a**4-688*a**3+16524*a*a-157464*a+531441
D=t*t+C*t+4*a**4*(2*a*a-44*a+243)**2
assert s.expand(D.subs(a,0)-t*(t+531441))==0
assert s.expand(D.subs(a,s.Rational(81,8))-(t+s.Rational(531441,1024))**2)==0
F=((x+8)*(x-1)**4+4*(x+2)*(x-1)**2*a+2*x*a*a)**2+t*(x*x+8)
f0=F.subs({a:0,t:-6377292})
assert s.expand(f0)==x**10+8*x**9-36*x**8-120*x**7+966*x**6-2520*x**5+3612*x**4-3144*x**3-6375627*x*x-496*x-51018272
assert 6377292==3*729**2*4 and -2*(-6377292+531441)==22*729**2
f1=1024*F.subs({a:s.Rational(81,8),t:-3})
assert all(c.q==1 for c in s.Poly(f1,x).all_coeffs())
assert s.expand(f1)==1024*x**10+8192*x**9+46080*x**8+208896*x**7+683328*x**6+1919232*x**5+4271520*x**4+7376640*x**3+10842657*x*x+9574976*x+8086528
for f,A,B,checks in [(f0,3,22,[(13,(5,5)),(97,(1,3,3,3)),(109,(1,1,4,4))]),(f1,3,2,[(23,(1,1,4,4)),(47,(5,5)),(191,(1,3,3,3))])]:
    for p,d in checks:
        assert s.legendre_symbol(A,p)==s.legendre_symbol(B,p)==1
        assert types(f,p)==d
    assert lcm(*(lcm(*d) for _,d in checks))==60
for u,w in product(range(5),repeat=2):
    if (3*u*u-w*w)%5==0: assert u==w==0
for u,w in product(range(7),repeat=2):
    if (6*u*u-w*w)%7==0: assert u==w==0
print("Round 15: both quotient fields and both A6 descents passed.")
