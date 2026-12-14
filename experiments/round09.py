"""Round 9 exact certificates. Geometric monodromy is a cited theorem."""
import sympy as s
from math import lcm
x,t,h=s.symbols("x t h")
F=9*x**9+108*x**7+72*x**6+486*x**5+504*x**4+1228*x**3+888*x**2+1369*x
Q=9*x**4+42*x**2+24*x+37
assert s.expand(s.diff(F,x)-Q**2)==0
assert s.gcd(Q,s.diff(Q,x))==1
D=243*t*t+180144*t+100495552
assert s.expand(s.discriminant(F-t,x)-3**14*D**4)==0
assert s.factor(D.subs(t,s.Rational(16384,81)*(h-s.Rational(3,2))-s.Rational(1112,3))/(h*h-3*h+9))==s.Rational(268435456,27)
def P(k):return x**3-k*x*x+(k-3)*x+1
assert s.expand(s.discriminant(P(h),x)-(h*h-3*h+9)**2)==0
assert s.Poly(P(1),x).is_irreducible and s.discriminant(P(1),x)==49
assert s.Poly(P(0),x).is_irreducible and s.discriminant(P(0),x)==81
M=9/(3-h); N=3-9/h
assert s.cancel(M.subs(h,N)-h)==0
assert s.cancel(M.subs(h,M)-N)==0
assert s.cancel(M*M-3*M+9-9*(h*h-3*h+9)/(3-h)**2)==0
def types(f,p):
    cs=[int(c.p)*pow(int(c.q),-1,p)%p for c in s.Poly(f,x).all_coeffs()]
    fs=s.Poly.from_list(cs,x,modulus=p).factor_list()[1]
    assert all(e==1 for _,e in fs)
    return tuple(sorted(g.degree() for g,e in fs))
assert types(P(s.Rational(9,2)),5)==(3,)
assert types(P(-6),5)==(1,1,1)
assert types(F+s.Rational(38216,81),5)==(1,1,7)
for T,k,conductor,checks in [
    (s.Rational(6376,27),1,7,[(13,(1,1,7)),(41,(9,)),(139,(1,2,2,2,2))]),
    (s.Rational(-1816,27),0,9,[(17,(9,)),(19,(1,1,7)),(73,(1,2,2,2,2))]),
    (-s.Rational(1112,3),-3,9,[(17,(9,)),(19,(1,1,7)),(397,(1,2,2,2,2))])
]:
    hh=s.Rational(3,2)+s.Rational(81,16384)*(T+s.Rational(1112,3))
    assert 3-9/hh==k
    for p,expected in checks:
        assert p%conductor in [1,conductor-1]
        assert types(P(k),p)==(1,1,1)
        assert types(F-T,p)==expected
        print("Frobenius",T,p,expected)
    assert lcm(*(lcm(*d) for _,d in checks))==126
def partitions(n,m=1):
    if n==0:yield ()
    for a in range(m,n+1):
        for tail in partitions(n-a,a):yield (a,)+tail
def pp_orders(n):
    out=set()
    for p in partitions(n):
        if (n-len(p))%2:continue
        o=lcm(*p)
        if len(s.factorint(o))==1:out.add(o)
    return out
assert pp_orders(11)==pp_orders(12)=={2,3,4,5,7,8,9,11}
assert 12%3==0
assert 504*3==1512
print("Round 9 exact certificates passed.")
