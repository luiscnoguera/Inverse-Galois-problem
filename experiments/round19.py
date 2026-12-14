from itertools import combinations, product
from math import gcd

# UT_5(F2), 10 bits for strictly upper triangular matrix.
n=5
pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
ix={p:k for k,p in enumerate(pairs)}
def e(i,j): return 1<<ix[i,j]
def mul(a,b):
    c=a^b
    for i,k,j in combinations(range(n),3):
        if a&e(i,k) and b&e(k,j): c^=e(i,j)
    return c
def inv(a):
    v=0
    for _ in range(7): v=mul(v,a)
    assert mul(v,a)==0
    return v
def comm(a,b): return mul(mul(mul(inv(a),inv(b)),a),b)
def gen(gs):
    seen={0}; queue=[0]
    for v in queue:
        for s in gs:
            w=mul(v,s)
            if w not in seen: seen.add(w);queue.append(w)
    return seen
simple=[e(i,i+1) for i in range(n-1)]
assert len(gen(simple))==1024
mask=sum(simple)
P={a for a in range(1024) if not(a&mask)}
assert len(P)==64
assert gen([comm(e(i,j),e(j,k)) for i,j,k in combinations(range(n),3)])==P
assert comm(e(0,2),e(2,4))==e(0,4)!=0
assert all((mul(a,b)&mask)==((a^b)&mask) for a,b in product(range(1024),repeat=2))
assert gcd(3,len(P))==1
assert 3*1024==3072 and 3*16==48
print('UT5(F2): order 1024, nonabelian Frattini kernel 64, pullback order 3072')

# Bockstein reductions evaluated on binary lines.
for r in range(1,13):
    supports=[s for k in (1,2,3) for s in combinations(range(r),k)]
    bits=[sum(1<<i for i in s) for s in supports]
    rows=[sum(1<<j for j,b in enumerate(bits) if b&a==b) for a in bits]
    assert all(row>>i==1 for i,row in enumerate(rows))
    for v in range(1<<r):
        for s,b in zip(supports,bits):
            val=[(v>>i)&1 for i in s]
            if len(s)==1: q=val[0]**4
            elif len(s)==2: q=val[0]**2*val[1]**2
            else:
                a,c,d=val;q=(a*a*c*d+a*c*c*d+a*c*d*d)%2
            assert q==int(v&b==b)
    print('rank',r,'degree-four detector dimension',len(supports))
for m in [4,8,16,32,64,128]:
    columns=[((-1)%m,0,0),((m//2)**2%m,0,1),(0,1,1)]
    assert columns[1][0]==0
    image={tuple((sum(a*c[j] for a,c in zip(k,columns)))%n for j,n in enumerate([m,2,2])) for k in product(range(m),range(2),range(2))}
    assert len(image)==4*m
print('dihedral restriction generators verified')
for n in range(1,9):
    h=60*5**(3*(n-1));print(n,h,32*h)
assert 32*60*5**9==3750000000
assert 32*60*5**12==468750000000
