"""Round 23 exact finite cohomology and group model certificates."""
from itertools import permutations,product,combinations
G=[p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
e=tuple(range(5))
def mm(a,b):return tuple(a[b[i]] for i in range(5))
def inv(a):return tuple(a.index(i) for i in range(5))
def pw(a,n):
    r=e
    for _ in range(n):r=mm(r,a)
    return r
sy5=sorted({frozenset(pw(g,i) for i in range(5)) for g in G if g!=e and pw(g,5)==e},key=lambda p:sorted(p))
assert len(sy5)==6
act={g:tuple(sy5.index(frozenset(mm(mm(g,h),inv(g)) for h in P)) for P in sy5) for g in G}
def aw(g,v):
    v|=(v.bit_count()%2)<<5
    return sum(((v>>i)&1)<<act[g][i] for i in range(6))&31
pairs=list(combinations(range(5),2))
def wedge(a,b):return sum((((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<k for k,(i,j) in enumerate(pairs))
W={g:[wedge(aw(g,1<<i),aw(g,1<<j)) for i,j in pairs] for g in G}
def apply(A,v):
    r=0
    while v:
        i=(v&-v).bit_length()-1;r^=A[i];v&=v-1
    return r
assert all([apply(W[g],w) for w in W[h]]==W[mm(g,h)] for g,h in product(G,repeat=2))
def rank(cols):
    B={}
    for v in cols:
        while v:
            i=v.bit_length()-1
            if i in B:v^=B[i]
            else:B[i]=v;break
    return len(B)
s=(1,0,3,2,4);t=(0,2,4,3,1)
vals={e:[0]*20};todo=[e]
for g in todo:
    for k,h in enumerate([s,t]):
        gh=mm(g,h)
        v=[vals[g][i]^(W[g][i%10] if i//10==k else 0) for i in range(20)]
        if gh not in vals:vals[gh]=v;todo.append(gh)
assert len(todo)==60
rows=[];cyc=[]
for g in G:
    for k,h in enumerate([s,t]):
        gh=mm(g,h)
        v=[vals[g][i]^(W[g][i%10] if i//10==k else 0)^vals[gh][i] for i in range(20)]
        rows.extend(sum((v[i]>>j&1)<<i for i in range(20)) for j in range(10))
    if g!=e and pw(g,2)==e:
        cols=[W[g][i]^(1<<i) for i in range(10)]
        for a in range(1,1024):
            if all((a&c).bit_count()%2==0 for c in cols):
                cyc.append(sum(((a&v).bit_count()%2)<<i for i,v in enumerate(vals[g])))
br=rank([sum((W[g][i]^(1<<i))<<(10*k) for k,g in enumerate([s,t])) for i in range(10)])
assert rank(rows)==br==10 and rank(rows+cyc)==10
print('wedge dual: 20 unknowns, cocycle rank 10, coboundary rank 10, H1=0')

def mul(a,b,r):
    x,c=a;y,d=b;ps=list(combinations(range(r),2))
    return tuple((v+w)%4 for v,w in zip(x,y)),c^d^sum(((x[j]*y[i])%2)<<k for k,(i,j) in enumerate(ps))
def identity(r):return (0,)*r,0
def pp(a,n,r):
    b=identity(r)
    for _ in range(n):b=mul(b,a,r)
    return b
r=2;small=list(product(product(range(4),repeat=r),range(2)))
assert len(small)==32
assert all(pp(a,4,r)==identity(r) for a in small)
assert all(mul(mul(a,b,r),c,r)==mul(a,mul(b,c,r),r) for a,b,c in product(small,repeat=3))
r=5;xs=[(tuple(int(j==i) for j in range(r)),0) for i in range(r)]
for k,(i,j) in enumerate(combinations(range(r),2)):
    a,b=xs[i],xs[j]
    comm=mul(mul(mul(pp(a,3,r),pp(b,3,r),r),a,r),b,r)
    assert comm==((0,)*r,1<<k)
assert all((wedge(a,b)==0)==(a==0 or b==0 or a==b) for a,b in product(range(32),repeat=2))
assert 60*4**5*2**10==62914560
q=3433
import sympy as sy
assert sy.isprime(q) and q%4==1
roots=[173,1360,1518,1856,1959]
assert all((a**5-25*a**3-7*a*a+116*a-45)%q==0 for a in roots)
assert len(set(roots))==5
print('q=3433 split, tame relation permits independent images in C4^5, wedge obstructs')
print('All Round 23 exact checks passed')
