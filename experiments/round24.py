from itertools import permutations,product,combinations
# Central product (Q8 semidirect C3)*C4.
q8=list(product(range(2),range(4)))
def qm(a,b):
    s,i=a;t,j=b
    if i==0 or j==0:return s^t,i^j
    if i==j:return s^t^1,0
    return s^t^int((i,j) not in [(1,2),(2,3),(3,1)]),i^j
def rot(a,r):
    s,i=a;return s,0 if not i else (i-1+r)%3+1
E=list(product(q8,range(3),range(2)))
def mul(x,y):
    a,r,t=x;b,u,v=y
    c,i=qm(a,rot(b,r));return ((c^(t&v),i),(r+u)%3,t^v)
one=((0,0),0,0)
def pw(x,n):
    r=one
    for _ in range(n):r=mul(r,x)
    return r
def inv(x):return next(y for y in E if mul(x,y)==one)
assert all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x,y,z in product(E,repeat=3))
I=[x for x in E if x[1:]==(0,1)]; F=[x for x in E if x[1]!=0]
assert len(E)==48 and len(I)==8 and len(F)==32
assert all(mul(y,x)!=mul(pw(x,3),y) for x,y in product(I,F))
assert sum(pw(x,2)==one for x in I)==6
N=[x for x in E if x[1:]==(0,0)]
classes={frozenset(mul(mul(n,x),inv(n)) for n in N) for x in I if pw(x,2)==one}
assert len(classes)==3
c=((0,0),1,0)
assert all(frozenset(mul(mul(c,x),inv(c)) for x in S)!=S for S in classes)
print('order',len(E),'tame checks',len(I)*len(F),'involution classes',len(classes))
# A5 action on M=F2^6/<1>.
G=[p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
e=tuple(range(5))
def mm(a,b):return tuple(a[b[i]] for i in range(5))
def gi(a):return tuple(a.index(i) for i in range(5))
def gp(a,n):
    r=e
    for _ in range(n):r=mm(r,a)
    return r
sy5=sorted({frozenset(gp(g,i) for i in range(5)) for g in G if g!=e and gp(g,5)==e},key=lambda p:sorted(p))
act={g:tuple(sy5.index(frozenset(mm(mm(g,h),gi(g)) for h in P)) for P in sy5) for g in G}
def ap(A,v):
    r=0
    while v:
        i=(v&-v).bit_length()-1;r^=A[i];v&=v-1
    return r
M={g:[1<<act[g][i] if act[g][i]<5 else 31 for i in range(5)] for g in G}
ps=list(combinations(range(5),2))
def wedge(a,b):return sum((((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<k for k,(i,j) in enumerate(ps))
def q(v):return sum(((v>>i&1)*(v>>j&1))<<k for k,(i,j) in enumerate(ps))
W={g:[wedge(M[g][i],M[g][j]) for i,j in ps] for g in G}
assert all([ap(M[g],v) for v in M[h]]==M[mm(g,h)] for g,h in product(G,repeat=2))
def rank(vs):
    B={}
    for v in vs:
        while v:
            i=v.bit_length()-1
            if i in B:v^=B[i]
            else:B[i]=v;break
    return len(B)
def eqs(g):
    rows=[]
    for i in range(5):
        a=M[g][i];rhs=q(a)
        cols=[(W[g][j%10] if j//10==i else 0)^((1<<(j%10)) if a>>(j//10)&1 else 0) for j in range(50)]
        rows.extend(sum(((v>>k)&1)<<j for j,v in enumerate(cols))|(((rhs>>k)&1)<<50) for k in range(10))
    return rows
rows=[r for g in G for r in eqs(g)]
mask=(1<<50)-1
assert rank(r&mask for r in rows)==48 and rank(rows)==49
print('square module: rank 48, augmented 49 (nonsplit)')
for g in G:
    if g==e or gp(g,2)!=e:continue
    rows1=eqs(g)
    assert rank(rows1)==rank(r&mask for r in rows1)
print('square module splits on involutions; odd-order restrictions split by averaging')
assert rank(W[g][i]^(1<<i) for g in G for i in range(10))==10
print('dual invariant space is zero')
assert all(q(a^b)==q(a)^q(b)^wedge(a,b) for a,b in product(range(32),repeat=2))
assert pow(3,3,7)==6 and pow(3,1,7) not in (1,6)
print('Round 24 finite checks passed')
