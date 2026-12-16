from sympy import symbols, Poly, Rational, discriminant, factor, factorint, primerange
from math import gcd, isqrt
x,t=symbols('x t'); f=12*x**5-75*x**4+160*x**3-120*x**2
assert factor(f.diff(x))==60*x*(x-2)**2*(x-1)
assert [f.subs(x,i) for i in (0,1,2)]==[0,-23,-16]
assert factor(discriminant(f-t,x))==64800000*t*(t+16)**2*(t+23)
assert factorint(64800000)=={2:8,3:4,5:5}
S=20160; A=241920; B=12
assert all(n%35 for n in [960,360,168,72])
assert 720//B==60 and 252//B==21 and 84//B==7
assert gcd(60,7)==1 and 60*7*B==5040
for d in [-1,2,5,7,11,193]:
    for u in range(1,50):
        if u*u==5*d: continue
        tv=Rational(115*d,u*u-5*d)
        if tv in [0,-16,-23]: continue
        assert (u*tv)**2==5*d*tv*(tv+23)
        g=Poly(f-tv,x).clear_denoms()[1].primitive()[1]
        if not g.is_irreducible: continue
        disc=g.discriminant()
        ratio=Rational(disc,d)
        assert ratio>0 and isqrt(int(ratio.p))**2==ratio.p and isqrt(int(ratio.q))**2==ratio.q
        witnesses=[]
        for p in primerange(3,250):
            if g.LC()%p==0 or disc%p==0: continue
            deg=sorted(h.degree() for h,e in Poly(g,x,modulus=p).factor_list()[1] for _ in range(e))
            if deg in [[1,1,1,2],[2,3]]:
                witnesses=[p,deg]; break
        if witnesses:
            print(d,u,tv,g.as_expr(),witnesses); break
    else: raise AssertionError(d)
print('Exact checks passed; irreducibility and transposition type certify S5 in each sample.')
