"""Round 14 exact certificates. Malle's generic group is a cited theorem."""
from itertools import product
from math import lcm
import sympy as s
x,a,t=s.symbols('x a t')
g=(x+8)*(x-1)**4+4*(x+2)*(x-1)**2*a+2*x*a*a
f=g*g+t*(x*x+8)
C=8*a**4-688*a**3+16524*a*a-157464*a+531441
D=t*t+C*t+4*a**4*(2*a*a-44*a+243)**2
assert s.expand(s.discriminant(f,x)+2**29*t**5*D**3)==0
assert s.expand(4*D-(2*t+C)**2-(2*a-27)**4*(8*a-81)**3)==0
P=s.expand(f.subs({a:9,t:-243}))
assert P==x**10+8*x**9+36*x**8+168*x**7+498*x**6+1224*x**5+3036*x**4+3624*x**3+7326*x*x+3680*x+4456
assert -(-243)==3*9**2 and 2*D.subs({a:9,t:-243})==11*486**2
assert s.discriminant(P,x)==2**32*3**55*11**3
def types(f,p):
    fs=s.Poly(f,x,modulus=p).factor_list()[1]
    assert all(e==1 for _,e in fs)
    return tuple(sorted(g.degree() for g,e in fs))
orders=[]
for p,expected in [(37,(5,5)),(83,(1,1,4,4)),(229,(1,3,3,3))]:
    assert s.legendre_symbol(3,p)==s.legendre_symbol(11,p)==1
    assert types(P,p)==expected
    orders.append(lcm(*expected))
assert lcm(*orders)==60
assert s.Poly(P,x).count_roots(-s.oo,s.oo)==2
# Individual cyclic descents exist, joint conic fails at 7.
assert 6-5==1 and 6**2-35==1
for u,w in product(range(7),repeat=2):
    if (6*u*u-w*w)%7==0:assert u==w==0
# S5 quotient and possible ramified inertia.
Q=x**5-x-1
assert s.discriminant(Q,x)==19*151
assert types(Q,3)==(5,) and types(Q,2)==(2,3)
for p,expected in [(19,[(1,2),(3,1)]),(151,[(1,1),(1,2),(2,1)])]:
    fs=s.Poly(Q,x,modulus=p).factor_list()[1]
    assert sorted((g.degree(),e) for g,e in fs)==expected
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%25,(a*f+b*h)%25,(c*e+d*g)%25,(c*f+d*h)%25)
def pw(A,n):
    r=(1,0,0,1)
    for _ in range(n):r=mm(r,A)
    return r
for a,b,c,d in product(range(5),repeat=4):
    M=(1+5*a,1+5*b,5*c,1+5*d)
    assert pw(M,5)==(1,5,0,1)
    assert pw(M,25)==(1,0,0,1)
assert 120*125==15000
print("Round 14 certificates passed.")
