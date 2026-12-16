"""Standalone finite certificate for R63. No external packages."""
from itertools import product
from math import gcd
from collections import Counter
from functools import lru_cache
mul=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2)); inv=(0,1,3,2)
def norm(v):
    c=next(i for i in v if i);return tuple(mul[inv[c]][i] for i in v)
pts=sorted({norm(v) for v in product(range(4),repeat=3) if any(v)})
ix={v:i for i,v in enumerate(pts)}
def dot(v,w):return mul[v[0]][w[0]]^mul[v[1]][w[1]]^mul[v[2]][w[2]]
def linear(a,v):return tuple(dot(a[i:i+3],v) for i in (0,3,6))
def perm(s,e):
    a=tuple(map(int,s));dl={}
    for l in pts:
        im=[linear(a,v) for v in pts if dot(l,v)==0]
        ls=[w for w in pts if all(dot(w,v)==0 for v in im)]
        assert len(ls)==1;dl[l]=ls[0]
    out=[]
    for side in (0,1):
        for v in pts:
            w=tuple(mul[i][i] for i in v) if e&1 else v
            j=side^bool(e&2);w=norm(linear(a,w)) if j==0 else dl[w]
            out.append(ix[w]+21*j)
    return bytes(out)
I=bytes(range(42));tail=bytes(range(42,256))
def comp(a,b):return b.translate(a+tail)
def inverse(a):return bytes(a.index(i) for i in I)
def conj(a,b):return comp(comp(a,b),inverse(a))
def order(a):
    b=a;n=1
    while b!=I:b=comp(b,a);n+=1
    return n
def power(a,k):
    z=I
    while k:
        if k&1:z=comp(z,a)
        a=comp(a,a);k//=2
    return z
def closure(gs):
    ts=[g+tail for g in gs];seen={I};q=[I]
    for a in q:
        for t in ts:
            b=a.translate(t)
            if b not in seen:seen.add(b);q.append(b)
    return seen
def cls(a,gs):
    seen={a};q=[a]
    for x in q:
        for g in gs:
            y=conj(g,x)
            if y not in seen:seen.add(y);q.append(y)
    return seen
def cycles(p):
    seen=set();out=[]
    for i in range(len(p)):
        if i in seen:continue
        k=i;cy=[]
        while k not in seen:seen.add(k);cy.append(k);k=p[k]
        out.append(cy)
    return out
D=perm('200010001',0);F=perm('100010001',1);T=perm('100010001',2);J=comp(F,T)
def audit(case,z,ss):
    d=comp(D,J);c=comp(z,inverse(d));x=perm(ss,0);a=comp(z,x)
    gens=[a,x,c,d];qs=[z,I,c,d]
    assert comp(comp(comp(a,x),c),d)==I and order(x)==2
    assert all(conj(J,y)==conj(z,y) for y in (a,x))
    assert all(conj(J,y)==y for y in (c,d))
    assert len(closure([c,d]))==12 and len(closure([a,x]))==(16 if case==1 else 12)
    pi={I:I};G=[I]
    for u in G:
        for g,h in zip(gens,qs):
            v=comp(g,u);w=comp(h,pi[u])
            if v not in pi:pi[v]=w;G.append(v)
            else:assert pi[v]==w
    assert len(G)==241920 and len(set(pi.values()))==12
    sizes=[]
    for y in gens:
        C=cls(y,gens);o=order(y);sizes.append(len(C))
        assert all(power(y,k) in C for k in range(1,o) if gcd(k,o)==1)
    assert tuple(map(order,gens))==((8,2,2,6) if case==1 else (6,2,2,6))
    assert sizes==([7560,315,360,6720] if case==1 else [20160,315,1008,6720])
    Cd=[g for g in G if conj(g,d)==d and pi[g] in (I,J)]
    Cd0=[g for g in Cd if pi[g]==I]
    assert (len(Cd),len(Cd0))==(12,6)
    @lru_cache(None)
    def canon(p,q,marked):
        return min((conj(g,p),conj(g,q)) for g in (Cd0 if marked else Cd))
    def move(pair,i,marked):
        p,q=pair;r=comp(inverse(comp(p,q)),inverse(d))
        if i==0:
            t=comp(p,q);return canon(conj(t,p),conj(t,q),marked)
        t=comp(q,r);return canon(p,conj(t,q),marked)
    def orbit(marked):
        st=canon(a,x,marked);Q=[st];seen={st}
        for u in Q:
            for i in range(2):
                v=move(u,i,marked)
                if v not in seen:seen.add(v);Q.append(v)
        idx={u:i for i,u in enumerate(Q)}
        P=[[idx[move(u,i,marked)] for u in Q] for i in range(2)]
        P.append([P[1][P[0][i]] for i in range(len(Q))])
        assert all(len(set(p))==len(Q) for p in P)
        return Q,P
    U,P=orbit(False);V,R=orbit(True)
    assert len(V)==2*len(U)
    genera=[];counts=[]
    for pp in (P,R):
        cc=[Counter(map(len,cycles(p))) for p in pp]
        genera.append(1+(len(pp[0])-sum(sum(c.values()) for c in cc))//2)
        counts.append([sum(c.values()) for c in cc])
        print('case',case,'degree',len(pp[0]),'cycles',cc,'genus',genera[-1])
    assert (len(U),len(V),genera)==((326,652,[39,83]) if case==1 else (2909,5818,[560,1132]))
    total=[2*n-m for n,m in zip(*counts)]
    assert sum(total)==(12 if case==1 else 26)
    if case==1:assert total==[12,0,0]
    ram=[];idx={u:i for i,u in enumerate(V)}
    for cy in cycles(P[0]):
        u=U[cy[0]];i=idx[canon(*u,True)];j=i
        for _ in cy:j=R[0][j]
        if j!=i:ram.append((len(cy),u))
    assert Counter(n for n,u in ram)==(Counter({1:8,3:4}) if case==1 else Counter({1:2,3:1}))
    for n,(p,q) in ram:
        H=closure([p,q]);s=power(p,13)
        ok=any(conj(g,p)==s and conj(g,q) in H for g in G)
        if case==1:assert len(H) in (16,336) and not ok
        else:assert ok
        print('case',case,'width',n,'H',len(H),'Frob13 normalizer test',ok)
    canon.cache_clear()
audit(1,T,'100010111')
audit(2,F,'131322120')
assert pow(2,6,13)==12 and pow(2,12,13)==1
assert len({pow(u,6,13) for u in range(1,13)})==2
assert all(sum(pow(u,6,13)==v for u in range(1,13))==6 for v in (1,12))
print('All finite checks passed.')
