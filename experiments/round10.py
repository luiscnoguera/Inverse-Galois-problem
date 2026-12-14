"""Round 10 arithmetic certificates; regular Aut(A6) input is Malle–Matzat."""
import sympy as s
from math import lcm
from itertools import product
x,t,z=s.symbols("x t z")
c=2**14*3**12*5**5
F=(x*x-405)**4*(x*x+50*x+945)
assert c==27209779200000
Q=x**3+45*x**2+675*x-2025
R=x**4-40*x**3-450*x**2+37800*x-435375
assert s.expand(s.diff(F,x)-10*(x*x-405)**3*Q)==0
assert s.expand(F-c-Q**2*R)==0
assert s.expand(s.discriminant(F-c*t,x)-2**136*3**108*5**55*t**6*(t-1)**3)==0
assert s.expand(2*(z*z-2*z+2)**2-(-z*z+4*z-2)**2-(z*z-2)**2)==0
def types(T,p):
    assert s.isprime(p)
    assert s.legendre_symbol(2,p)==1 and s.legendre_symbol(5,p)==1
    fs=s.Poly(F-c*T,x,modulus=p).factor_list()[1]
    assert all(m==1 for _,m in fs)
    return tuple(sorted(g.degree() for g,m in fs))
data={
    2:(1,1,{31:(5,5),41:(1,1,4,4),239:(1,3,3,3),71:(1,1,2,2,2,2)}),
    50:(5,7,{31:(1,1,4,4),41:(5,5),79:(1,3,3,3)}),
    1682:(29,41,{31:(5,5),71:(1,1,4,4),191:(1,3,3,3)})
}
for T,(u,w,checks) in data.items():
    assert 2*u*u-w*w==1 and T==2*u*u and T-1==w*w
    assert T not in (0,1)
    for p,d in checks.items():
        assert types(T,p)==d
        print("Frobenius",T,p,d)
    assert lcm(*(lcm(*d) for d in checks.values()))==60
assert lcm(*types(2,31))!=lcm(*types(50,31))
assert lcm(*types(50,31))!=lcm(*types(1682,31))
assert lcm(*types(2,71))!=lcm(*types(1682,71))
for u,v,w in product(range(3),repeat=3):
    if (3*u*u-25*v*v-w*w)%3==0:
        assert v==w==0
assert 360*4==1440 and 360**2*4==518400 and 360**3*4==186624000
print("Round 10 exact arithmetic certificates passed.")
