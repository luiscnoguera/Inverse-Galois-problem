"""Finite controls for the cyclic-witness fusion formulation."""
from itertools import permutations
from sympy.combinatorics import Permutation, PermutationGroup
from sympy import symbols, discriminant, Poly
G=set(permutations(range(3)))
one=tuple(range(3))
def mul(a,b):
    return tuple(a[b[i]] for i in range(3))
def inv(a):
    return tuple(a.index(i) for i in range(3))
def conj(a,b):
    return mul(mul(a,b),inv(a))
def sig(H):
    return {min(conj(g,h) for g in G) for h in H}
def subgen(gens):
    H={one}
    while True:
        R=H|{mul(h,g) for h in H for g in gens}
        if R==H:
            return H
        H=R
from itertools import combinations
subs={frozenset(subgen(c)) for k in range(7) for c in combinations(G,k)}
assert len(subs)==6
assert all(sig(H)!=sig(G) for H in subs if H!=G)
a=(1,2,0); b=(1,0,2)
assert mul(a,b)!=mul(b,a)
assert len(subgen([a,b]))==6
# A direct product of cyclic groups is abelian, unlike S3.
C6=[(i,j) for i in range(3) for j in range(2)]
def prod(u,v):return ((u[0]+v[0])%3,(u[1]+v[1])%2)
assert all(prod(u,v)==prod(v,u) for u in C6 for v in C6)
x=symbols("x")
assert Poly(x**3-2,x).is_irreducible and discriminant(x**3-2,x)==-108
# Orders alone fail to detect a proper subgroup of C2 x C2.
V={(0,0),(1,0),(0,1),(1,1)}
H={(0,0),(1,0)}
order=lambda g:1 if g==(0,0) else 2
assert {order(g) for g in H}=={order(g) for g in V}
assert H!=V
print("S3 and V4 fusion controls passed.")
