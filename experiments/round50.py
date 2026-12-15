"""Independent exact certificate on 21 points and 21 lines of PG(2,4)."""
from itertools import product
from math import gcd
mul=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
inv=(0,1,3,2)
def norm(v):
    c=next(i for i in v if i)
    return tuple(mul[inv[c]][i] for i in v)
pts=sorted({norm(v) for v in product(range(4), repeat=3) if any(v)})
assert len(pts)==21
ix={v:i for i,v in enumerate(pts)}
def dot(v,w):return mul[v[0]][w[0]]^mul[v[1]][w[1]]^mul[v[2]][w[2]]
def linear(a,v):return tuple(dot(a[i:i+3],v) for i in (0,3,6))
def dual(a):
    table={}
    for l in pts:
        im=[linear(a,v) for v in pts if dot(l,v)==0]
        ls=[w for w in pts if all(dot(w,v)==0 for v in im)]
        assert len(ls)==1;table[l]=ls[0]
    return table
def perm(s,e):
    a=tuple(map(int,s));dl=dual(a);out=[]
    for side in (0,1):
        for v in pts:
            w=tuple(mul[i][i] for i in v) if e&1 else v
            j=side^bool(e&2)
            w=norm(linear(a,w)) if j==0 else dl[w]
            out.append(ix[w]+21*j)
    return bytes(out)
I=bytes(range(42));tail=bytes(range(42,256))
def table(a):return a+tail
def comp(a,b):return b.translate(table(a))
def inverse(a):return bytes(a.index(i) for i in I)
def power(a,k):
    z=I
    while k:
        if k&1:z=comp(z,a)
        a=comp(a,a);k//=2
    return z
def order(a):
    b=a;n=1
    while b!=I:b=comp(b,a);n+=1
    return n
def closure(a,b):
    gs=[table(a),table(b)];seen={I};q=[I]
    for x in q:
        for g in gs:
            z=x.translate(g)
            if z not in seen:seen.add(z);q.append(z)
    return seen
def cls(x,gens):
    invs=[inverse(g) for g in gens];ts=[table(g) for g in gens];seen={x};q=[x]
    for a in q:
        for t,i in zip(ts,invs):
            z=bytes(a[j] for j in i).translate(t)
            if z not in seen:seen.add(z);q.append(z)
    return seen
for sa,ea,sb,eb,sc,ec,expected in [
 ('001010100',1,'133002020',2,'001203023',3,((2,8,6),(360,7560,13440),672)),
 ('001010100',1,'131331032',2,'012111322',3,((2,8,12),(360,7560,20160),1008))]:
    a,b,c=perm(sa,ea),perm(sb,eb),perm(sc,ec)
    assert comp(comp(a,b),c)==I
    orders=tuple(map(order,(a,b,c)));assert orders==expected[0]
    G=closure(a,b);assert len(G)==241920
    C=[cls(x,(a,b)) for x in (a,b,c)]
    sizes=tuple(map(len,C));assert sizes==expected[1]
    for x,o,cl in zip((a,b,c),orders,C):
        assert all(power(x,j) in cl for j in range(1,o) if gcd(j,o)==1)
    candidates={v for v in C[1] if inverse(comp(a,v)) in C[2]}
    assert len(candidates)==expected[2]
    cent=[g for g in G if comp(g,a)==comp(a,g)]
    assert len(cent)==672
    orb={comp(comp(g,b),inverse(g)) for g in cent}
    assert len(orb)==672 and orb<=candidates
    assert len(candidates-orb)<len(cent)
    print('Independent point-line audit:',orders,sizes,len(G),len(candidates),len(cent),len(orb),flush=True)
print('Both rational rigid triples verified.')
coords=[(i,j) for i in range(5) for j in range(i+1,5)]
bit={v:1<<i for i,v in enumerate(coords)}
def um(a,b):
    c=a^b
    for i,j in coords:
        for k in range(i+1,j):
            if a&bit[i,k] and b&bit[k,j]:c^=bit[i,j]
    return c
def ui(a):
    x=0
    for _ in range(7):x=um(x,a)
    assert um(x,a)==0
    return x
def uc(a,b):return um(um(um(a,b),ui(a)),ui(b))
def ugen(gs):
    seen={0};q=[0]
    for x in q:
        for g in gs:
            y=um(x,g)
            if y not in seen:seen.add(y);q.append(y)
    return seen
adj=[bit[i,i+1] for i in range(4)]
nonadj=[bit[i,j] for i,j in coords if j-i>=2]
assert len(ugen(adj))==1024 and len(ugen(nonadj))==64
for i,j in coords:
    if j-i>=2:assert uc(bit[i,i+1],bit[i+1,j])==bit[i,j]
assert uc(bit[0,2],bit[2,4])==bit[0,4]
print('UT5(2): order 1024, Frattini kernel order 64, nontrivial commutator verified.')
assert (2//gcd(2,3),8//gcd(8,1),6//gcd(6,3))==(2,8,2)
assert 241920//7560==32 and 32*4==128
assert 12//2+12//2+12//6==14
