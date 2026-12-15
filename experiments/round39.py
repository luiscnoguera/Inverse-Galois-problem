"""Round39 exact arithmetic and finite linear-algebra certificates."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, prod, isqrt
from sympy import factorint, isprime

def sf(n):
    return (-1 if n < 0 else 1)*prod(int(p) for p,e in factorint(abs(n)).items() if e%2)
def count(p,r,s):
    assert isprime(p) and r*s*(r-s)%p != 0
    return 1+sum(1 if z==0 else 2 if pow(z,(p-1)//2,p)==1 else 0
                 for z in (i*(i-r)*(i-s)%p for i in range(p)))
r,s=-2,3
x,y=F(-1),F(2)
assert y*y==x*(x-r)*(x-s)
assert (count(7,r,s),count(13,r,s))==(8,12)
assert gcd(count(7,r,s),count(13,r,s))==4
w=(x*x-r*s)/(2*y)
assert w==F(7,4) and w*w+1==F(65,16)
assert sf(65)==65 and 65*65-16*65==65*49==3185
print('Ramified obstruction: x(2P)=49/16; cyclic quartic X^4-130X^2+3185.')

def h2(a,b):
    def oddpart(x):
        v=0
        while x%2==0:x//=2;v+=1
        return v,x
    v,u=oddpart(a);w,t=oddpart(b)
    return (((u-1)//2)*((t-1)//2)+v*((t*t-1)//8)+w*((u*u-1)//8))%2
B=[[h2(a,b) for b in [-1,2,5]] for a in [-1,2,5]]
assert B==[[1,0,0],[0,0,1],[0,1,0]]
def pair(x,y,M):return sum(x[i]*M[i][j]*y[j] for i in range(len(x)) for j in range(len(y)))%2
nonzero=[x for x in product(range(2),repeat=3) if any(x)]
assert all(not (pair(x,x,B)==pair(x,y,B)==pair(y,y,B)==0) for x,y in combinations(nonzero,2))
A=((0,1),(1,1))
def act(v):return tuple(sum(A[i][j]*v[j] for j in range(2))%2 for i in range(2))
V=list(product(range(2),repeat=2))
assert all(act(act(act(v)))==v and (v==(0,0) or act(v)!=v) for v in V)
forms=[]
for a,b,c in product(range(2),repeat=3):
    M=((a,b),(b,c))
    if all(pair(act(v),act(w),M)==pair(v,w,M) for v,w in product(V,repeat=2)):
        forms.append(M)
assert forms==[((0,0),(0,0)),((0,1),(1,0))]
print('Q2 pairing and C3 irreducible invariant-form controls passed.')
R,S=4996875,7422987;s=F(3,8)
Qm,Qp=5*s*s-4*s+1,5*s*s+4*s+1
lam=-32*s**5/((s-1)**4*Qp);k=5*Qm/41
assert (Qm,Qp,lam,k)==(F(13,64),F(205,64),F(-62208,128125),F(65,2624))
assert k*(1-lam)==F(1573,8200)**2
assert (8200**2*3*k,8200**2*3*k*(1-lam))==(R,S)
M,U,V=F(-103077,628),F(224183,628),F(273481,628)
x,y=M*M,39*M*U*V
assert y*y==x*(x-R)*(x-S) and y!=0
assert (count(7,R,S),count(17,R,S))==(8,20)
rows=[(F(1,2),2041,7,17),(F(1),1261273,17,31),
      (F(2),192644881,7,47),(F(1,3),2878681,7,47),
      (F(3),1634521,23,79),(F(3,2),806714857,7,17)]
for u,d,p,q in rows:
    t=1-3*u*u;v2=k*t*(t-lam)
    assert t not in (0,1,lam) and sf(v2.numerator*v2.denominator)==d
    c2=v2/d;c=F(isqrt(c2.numerator),isqrt(c2.denominator))
    assert c*c==c2
    X=8200**2*9*k*u*u;Y=8200**3*9*k*u*c
    assert d*Y*Y==X*(X-R)*(X-S) and Y!=0
    assert pow(d%p,(p-1)//2,p)==pow(d%q,(q-1)//2,q)==1
    np,nq=count(p,R,S),count(q,R,S)
    assert gcd(np,nq)==4 and np%q and nq%p
    print(f'u={u}; F=Q(sqrt({d})); v={c} sqrt({d}); E point=({X},{Y} sqrt({d})); counts {p}:{np}, {q}:{nq}')
D=[3,41]+[d for _,d,_,_ in rows]
assert all(sf(prod(c))!=1 for i in range(1,len(D)+1) for c in combinations(D,i))
print('255 nonempty squareclass products: independent; six anti-invariant nontorsion points.')
print('All Round39 arithmetic assertions passed.')
