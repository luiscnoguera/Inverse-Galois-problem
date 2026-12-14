"""Exact Round 11 arithmetic; external arithmetic geometry is not formalized."""
import sympy as s
from itertools import product, permutations
from math import lcm
x=s.symbols("x")
C=2**14*3**12*5**5
F=(x*x-405)**4*(x*x+50*x+945)
qs=[41,241,401]
assert all(s.isprime(q) and q%40==1 and s.legendre_symbol(2,q)==s.legendre_symbol(5,q)==1 for q in qs)
assert all(s.legendre_symbol(a,b)==1 for a,b in permutations(qs,2))
def valunit(a,p):
    e=0
    while a%p==0:
        a//=p; e+=1
    return e,a
def hilbert(a,b,p):
    if p==-1: return -1 if a<0 and b<0 else 1
    e,u=valunit(a,p); f,v=valunit(b,p)
    if p==2: return (-1)**(((u-1)*(v-1)//4+e*(v*v-1)//8+f*(u*u-1)//8)%2)
    return int((-1)**((e*f*((p-1)//2))%2)*s.legendre_symbol(u%p,p)**f*s.legendre_symbol(v%p,p)**e)
classes=[int(s.prod(q**e for q,e in zip(qs,es))) for es in product([0,1],repeat=3)]
for a,b in product(classes,repeat=2):
    assert all(hilbert(a,-5*b,p)==1 for p in [-1,2,5,*qs])
def types(t,p):
    assert s.isprime(p) and t.q%p!=0
    r=int(t.p)*pow(int(t.q),-1,p)%p
    fac=s.Poly(F-C*r,x,modulus=p).factor_list()[1]
    assert all(m==1 for _,m in fac)
    return tuple(sorted(g.degree() for g,m in fac))
points=[(41,241,9,1,46),(41,401,89,4,541),(241,401,233,12,3577)]
ts=[]
for a,b,u,v,w in points:
    assert a*u*u-5*b*v*v==w*w
    t=s.Rational(a*u*u,w*w); ts.append(t)
    assert 5*(t-1)==b*(s.Rational(5*v,w))**2
assert ts==[s.Rational(3321,2116),s.Rational(324761,292681),s.Rational(13083649,12794929)]
checks=[
    {83:(1,1,4,4),113:(5,5),739:(1,3,3,3)},
    {83:(5,5),113:(1,1,4,4),223:(1,3,3,3)},
    {83:(1,1,4,4),113:(1,1,2,2,2,2),337:(1,3,3,3),733:(5,5)}
]
for t,cs in zip(ts,checks):
    for p,d in cs.items():
        assert all(s.legendre_symbol(q,p)==1 for q in qs)
        assert types(t,p)==d
        print("Frobenius",t,p,d)
    assert lcm(*(lcm(*d) for d in cs.values()))==60
assert lcm(*types(ts[0],83))!=lcm(*types(ts[1],83))
assert lcm(*types(ts[1],83))!=lcm(*types(ts[2],83))
assert lcm(*types(ts[0],113))!=lcm(*types(ts[2],113))
assert 93**2-41*8**2==25*241
assert 360**3*8==373248000 and 2*360**3*8==746496000
t=s.Rational(4,3)
assert 3*s.Rational(2,3)**2-75*s.Rational(1,15)**2==1
assert C*t==36279705600000
for p,d in [(11,(5,5)),(59,(1,1,4,4)),(61,(1,3,3,3))]:
    assert s.legendre_symbol(3,p)==s.legendre_symbol(5,p)==1
    assert types(t,p)==d
bad=[(3,11,3),(3,33,5),(11,3,3),(11,33,3),(33,3,5),(33,11,3)]
for a,b,p in bad:
    coeff=[a,-5*b,-1]
    idx=[i for i,z in enumerate(coeff) if z%p==0]
    assert len(idx)==1 and coeff[idx[0]]%(p*p)!=0
    other=[i for i in range(3) if i!=idx[0]]
    for v in product(range(p),repeat=3):
        if sum(c*z*z for c,z in zip(coeff,v))%p==0:
            assert all(v[i]==0 for i in other)
    assert hilbert(a,-5*b,p)==-1
assert s.discriminant(x**3-17*x+17,x)==17**2*41
assert all(hilbert(41,-1,p)==hilbert(41,5,p)==1 for p in [-1,2,5,41])
print("Round 11 exact certificates passed.")
