"""Round 17 exact certificates: norm equations, Cayley group and A5 detector."""
from fractions import Fraction as F
from itertools import product, permutations
import sympy as s

# Biquadratic arithmetic in basis 1,sqrt(D),sqrt(E),sqrt(D*E).
class K:
    def __init__(self,D,E): self.D,self.E=D,E
    def q(self,*x): return tuple(F(v) for v in (*x,*([0]*(4-len(x)))))
    def add(self,a,b): return tuple(x+y for x,y in zip(a,b))
    def mul(self,a,b):
        r=[F(0)]*4
        for i,j in product(range(4),repeat=2):
            common=i&j
            r[i^j]+=a[i]*b[j]*(self.D if common&1 else 1)*(self.E if common&2 else 1)
        return tuple(r)
    def act(self,g,a): return tuple(x*(-1 if (g&i).bit_count()%2 else 1) for i,x in enumerate(a))
    def norm(self,a):
        r=self.q(1)
        for g in range(4): r=self.mul(r,self.act(g,a))
        assert r[1:]==self.q(0)[1:]
        return r[0]
    def inv(self,a):
        r=self.q(1)
        for g in (1,2,3): r=self.mul(r,self.act(g,a))
        n=self.norm(a); assert n
        return tuple(x/n for x in r)
    def div(self,a,b): return self.mul(a,self.inv(b))
    def sq(self,a): return self.mul(a,a)

k=K(229,5)
c=k.q(2,F(1,8),F(1,8),0); b=k.q(2,1,5,0)
u=k.div(k.mul(k.sq(c),b),k.act(2,b))
a=k.add(k.q(1),k.inv(u))
assert a==k.q(F(719,32),F(-45,32),F(285,32),F(-19,32))
assert k.norm(c)==-1
assert k.mul(k.act(1,u),u)==k.q(1)
assert k.mul(k.div(k.act(1,a),a),k.div(k.act(2,b),b))==k.sq(c)
k=K(2,5)
c=k.q(0,F(-1,2),-1,F(-1,2))
assert k.norm(c)==-1
assert s.legendre_symbol(2,5)==-1

x=s.symbols('x')
primes=[]
for d,a in [(2,3),(3,4),(5,6),(11,8)]:
    b=a*a-d; f=x**4-2*a*x*x+b
    assert b>0 and s.isprime(b) and s.isprime(d)
    primes.extend([d,b])
    assert s.Poly(f,x).is_irreducible and s.Poly(f,x).count_roots(-s.oo,s.oo)==4
    print('D8',f,'classes',d,b,'disc',s.discriminant(f,x))
assert len(set(primes))==8
assert 120*4**4==30720 and 2*4**4==512

# Cayley relation group for V4.
def shift(x,g): return sum(((x>>i)&1)<<(i^g) for i in range(4))
def act(g,v): return shift(v&15,g)|(shift(v>>4,g)<<4)
def bd(v):
    a,b=v&15,v>>4
    return a^shift(a,1)^b^shift(b,2)
def mul(A,B):
    v,g=A; w,h=B
    return v^act(g,w),g^h
U=[(v,g) for v,g in product(range(256),range(4)) if bd(v)==(1^(1<<g))]
assert len(U)==128 and sum(g==0 for _,g in U)==32
def gen(gs):
    seen={(0,0)}; todo=[(0,0)]
    for p in todo:
        for q in gs:
            r=mul(p,q)
            if r not in seen: seen.add(r);todo.append(r)
    return seen
assert all(len(gen([x,y]))==128 for x in U if x[1]==1 for y in U if y[1]==2)
print('U: order 128, all 1024 generating lift pairs checked')

# A5 on six Sylow 5-subgroups, W = even-sum subspace.
G=[p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
e=tuple(range(5))
def mm(a,b): return tuple(a[b[i]] for i in range(5))
def inv(a): return tuple(a.index(i) for i in range(5))
def pw(a,n):
    r=e
    for _ in range(n): r=mm(r,a)
    return r
sy5=sorted(set(frozenset(pw(g,i) for i in range(5)) for g in G if g!=e and pw(g,5)==e),key=lambda p:sorted(p))
assert len(sy5)==6
act={g:tuple(sy5.index(frozenset(mm(mm(g,h),inv(g)) for h in P)) for P in sy5) for g in G}
P=[e,(1,0,3,2,4),(2,3,0,1,4),(3,2,1,0,4)]
assert set(P)<=set(G)
assert all(not all(act[g][i]==i for g in P) for i in range(6))
assert all(sum(act[g][i]==i for i in range(6))==2 for g in G if g!=e and pw(g,2)==e)
non=[g for g in G if g!=e]; ix={g:i for i,g in enumerate(non)}
def aw(g,v):
    v|=(v.bit_count()%2)<<5
    return sum(((v>>i)&1)<<act[g][i] for i in range(6))&31
def rank(cols):
    B={}
    for v in cols:
        while v:
            j=v.bit_length()-1
            if j in B: v^=B[j]
            else: B[j]=v; break
    return len(B)
cols=[0]*(5*len(non))
for j,(g,h) in enumerate(product(non,repeat=2)):
    gh=mm(g,h)
    for i in range(5):
        cols[5*ix[g]+i]^=(1<<i)<<(5*j)
        cols[5*ix[h]+i]^=aw(g,1<<i)<<(5*j)
        if gh!=e: cols[5*ix[gh]+i]^=(1<<i)<<(5*j)
r=rank(cols)
br=rank(sum((aw(g,1<<i)^(1<<i))<<(5*j) for j,g in enumerate(non)) for i in range(5))
assert (295-r,br,295-r-br)==(6,4,2)
z={g:(1^1<<act[g][0])&31 for g in G}
assert all(z[mm(g,h)]==z[g]^aw(g,z[h]) for g,h in product(G,repeat=2))
assert all(any(z[g]==aw(g,v)^v for v in range(32)) for g in G)
assert not any(all(z[g]==aw(g,v)^v for g in P) for v in range(32))
assert 60*32==1920
print('A5 W: H1 dimension 2; delta cyclically trivial, nontrivial on V4')

# Clear denominators in the exact norm/coinvariant relation, check polynomial ideal.
S,R=s.symbols('S R')
A=719-45*S+285*R-19*S*R
B=2+S+5*R
poly=s.expand((16+S+R)**2*A*B-64*A.subs(S,-S)*B.subs(R,-R))
q,r=s.div(poly,S*S-229,S)
q,r=s.div(r,R*R-5,R)
assert s.expand(r)==0
print('Round 17 all exact checks passed.')
