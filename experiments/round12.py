"""Exact certificates for the odd Frattini bridge and binary obstruction.
Field F4 = F2[w]/(w^2+w+1); all matrix arithmetic exact.
The arithmetic script does not prove Poitou-Tate or the local-global theorem.
"""
from itertools import product
import sympy as s
x=s.symbols('x')
f=x**5-x**4-11*x**3+x**2+12*x-4
assert s.discriminant(f,x)==7048**2==2**6*881**2
assert s.Poly(f,x).count_roots(-s.oo,s.oo)==5
for q,expected in [(3,[(1,1),(2,1),(2,1)]),(5,[(5,1)]),(17,[(1,1),(1,1),(3,1)]),(2,[(1,2),(1,3)]),(881,[(1,3),(2,1)])]:
    factors=s.Poly(f,x,modulus=q).factor_list()[1]
    assert sorted((g.degree(),m) for g,m in factors)==expected
    print('factor',q,expected)
def matmul(A,B,m):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%m,(a*f+b*h)%m,(c*e+d*g)%m,(c*f+d*h)%m)
def powmat(A,n,m):
    B=(1,0,0,1)
    for _ in range(n): B=matmul(B,A,m)
    return B
lifts=[]
for a,b,c,d in product(range(5),repeat=4):
    A=(1+5*a,1+5*b,5*c,1+5*d)
    if (A[0]*A[3]-A[1]*A[2])%25==1:
        assert powmat(A,5,25)==(1,5,0,1)
        assert powmat(A,25,25)==(1,0,0,1)
        lifts.append(A)
assert len(lifts)==125
print('SL2 mod25 unipotent lifts:',len(lifts))
def mul(a,b):
    v=0
    for i in range(2):
        if b>>i&1: v^=a<<i
    if v&4: v^=7
    return v
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (mul(a,e)^mul(b,g),mul(a,f)^mul(b,h),mul(c,e)^mul(d,g),mul(c,f)^mul(d,h))
def inv(g):
    a,b,c,d=g
    return d,b,c,a
def act(g,v):
    a,b,c,d=inv(g);u,w=v
    return mul(u,a)^mul(w,c),mul(u,b)^mul(w,d)
def add(v,w):return tuple(a^b for a,b in zip(v,w))
def z(g):
    a,b,c,d=g
    return (mul(mul(d,c),mul(d,c)),mul(mul(a,b),mul(a,b)))
G=[g for g in product(range(4),repeat=4) if mul(g[0],g[3])^mul(g[1],g[2])==1]
V=list(product(range(4),repeat=2))
assert len(G)==60 and len(V)==16
assert all(z(mm(g,h))==add(z(g),act(g,z(h))) for g,h in product(G,repeat=2))
assert all(any(z(g)==add(act(g,v),v) for v in V) for g in G)
assert not any(all(z(g)==add(act(g,v),v) for g in G) for v in V)
assert len({act(g,(1,0)) for g in G})==15
assert 60*125==7500
print('SL2(F4): 3600 cocycle identities, 60 individual coboundaries, no global coboundary; irreducible F2-module')
