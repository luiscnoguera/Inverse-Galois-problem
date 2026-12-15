from itertools import product
P=list(product(range(8),[1,3,5,7]));e=(0,1)
def mul(x,y):return ((x[0]+x[1]*y[0])%8,x[1]*y[1]%8)
def pw(x,n):
    r=e
    for _ in range(n):r=mul(r,x)
    return r
def lab(x):return (x[0]%2,int(x[1] in (3,5)))
def order(x):return next(n for n in range(1,33) if pw(x,n)==e)
def gen(xs):
    H={e};Q=[e]
    for z in Q:
        for x in xs:
            w=mul(z,x)
            if w not in H:H.add(w);Q.append(w)
    return frozenset(H)
assert len(P)==32
assert all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x,y,z in product(P,repeat=3))
assert all(lab(mul(x,y))==tuple(a^b for a,b in zip(lab(x),lab(y))) for x,y in product(P,repeat=2))
assert not any(order(x)==2 and lab(x)==(1,1) for x in P)
N={x for x in P if lab(x)==(0,0)}
r,s=(2,1),(0,7)
assert gen([r,s])==N and len(N)==8
assert order(r)==4 and order(s)==2 and mul(s,r)==mul(pw(r,23),s)
assert pow(3,11,23)==pow(41,11,23)==1 and 23%4==3
x,y=(1,7),(2,5)
assert order(x)==2 and order(y)==4 and mul(x,y)==mul(y,x)
assert len(gen([x,y]))==8 and lab(x)==(1,0) and lab(y)==(0,1)
assert 40%8==0
B=[x for x in P if x[1] in (1,3)]
assert len(B)==16 and all(pw(x,8)==e for x in B)
labels=[(1,0),(0,1),(1,1)]
for a,b in product(labels,repeat=2):
    if a!=b:
        assert not any(lab(x)==a and lab(y)==b and mul(x,y)==mul(y,x) for x,y in product(B,repeat=2))
        assert any(lab(x)==a and lab(y)==b and mul(x,y)==mul(y,x) for x,y in product(P,repeat=2))
assert 41%8==1 and pow(3,20,41)==40
assert 1440==10*144==36*40==45*32
print('Round 30 exact checks passed: 32-group, 8-group, tame D8 witness, Borel exclusion.')
