from math import gcd
from sympy import primerange
from fractions import Fraction
# D12 represented by r^i s^j.
G=[(i,j) for i in range(6) for j in range(2)]
def mul(a,b):return ((a[0]+(-1)**a[1]*b[0])%6,(a[1]+b[1])%2)
def inv(a):return ((-(-1)**a[1]*a[0])%6,a[1])
def gen(xs):
    seen={(0,0)}; stack=[(0,0)]
    while stack:
        a=stack.pop()
        for x in xs:
            b=mul(a,x)
            if b not in seen:seen.add(b);stack.append(b)
    return seen
def order(a):
    b=a;n=1
    while b!=(0,0):b=mul(b,a);n+=1
    return n
triples=[]
for a in G:
    for b in G:
        c=inv(mul(a,b))
        if len(gen([a,b]))==12:
            assert sorted(map(order,(a,b,c)))==[2,2,6]
            refl=[g for g in (a,b,c) if g[1]]
            assert len(refl)==2 and (refl[0][0]-refl[1][0])%2==1
            triples.append((a,b,c))
print('Generating product-one ordered triples:',len(triples))
assert len(triples)==36
assert pow(93%13,6,13)==12
assert 1+3*2**2==13
for H in range(1,8):
    vals=[Fraction(a,b) for b in range(1,H+1) for a in range(-H,H+1) if gcd(a,b)==1 and a not in (0,b) and a*b*(a-b)%13==0]
    if H<7:assert not vals
    else:assert sorted(vals)==[Fraction(-7,6),Fraction(-6,7)]
print('Minimum collision height:',H,'parameters:',vals)
ps=[p for p in primerange(11,100001) if p not in (31,) and pow(93%p,(p-1)//2,p)==p-1]
assert len(ps)==4824
assert ps[:10]==[13,37,41,43,47,59,61,71,73,79]
print('Obstruction primes through 100000:',len(ps),'first ten:',ps[:10])
