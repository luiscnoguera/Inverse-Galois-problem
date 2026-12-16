from itertools import product
from collections import Counter
from math import gcd
from functools import lru_cache
mul=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2)); inv=(0,1,3,2)
def norm(v):
 c=next(i for i in v if i); return tuple(mul[inv[c]][i] for i in v)
pts=sorted({norm(v) for v in product(range(4),repeat=3) if any(v)}); ix={v:i for i,v in enumerate(pts)}
def dot(v,w):return mul[v[0]][w[0]]^mul[v[1]][w[1]]^mul[v[2]][w[2]]
def linear(a,v):return tuple(dot(a[i:i+3],v) for i in (0,3,6))
def perm(s,e):
 a=tuple(map(int,s)); dl={}
 for l in pts:
  im=[linear(a,v) for v in pts if dot(l,v)==0]; ls=[w for w in pts if all(dot(w,v)==0 for v in im)]; assert len(ls)==1; dl[l]=ls[0]
 out=[]
 for side in (0,1):
  for v in pts:
   w=tuple(mul[i][i] for i in v) if e&1 else v; j=side^bool(e&2); w=norm(linear(a,w)) if j==0 else dl[w]; out.append(ix[w]+21*j)
 return bytes(out)
I=bytes(range(42)); tail=bytes(range(42,256))
def comp(a,b):return b.translate(a+tail)
def inverse(a):return bytes(sorted(range(42),key=a.__getitem__))
def power(a,k):
 z=I
 while k:
  if k&1:z=comp(z,a)
  a=comp(a,a);k//=2
 return z
def conjugate(a,g):return comp(comp(g,a),inverse(g))
def closure(gs):
 ts=[g+tail for g in gs]; seen={I};q=[I]
 for x in q:
  for g in ts:
   z=x.translate(g)
   if z not in seen:seen.add(z);q.append(z)
 return seen
def order(a):
 x=a;n=1
 while x!=I:x=comp(x,a);n+=1
 return n
a=perm('001010100',1);b=perm('133002020',2)
G=closure([a,b]);assert len(G)==241920
rem=set(G);classes=[];ci={};ais=[inverse(x) for x in (a,b)]
while rem:
 x=min(rem);orb={x};q=[x]
 for y in q:
  for g,gi in zip((a,b),ais):
   z=comp(comp(g,y),gi)
   if z not in orb:orb.add(z);q.append(z)
 for y in orb:ci[y]=len(classes)
 classes.append(orb);rem-=orb
assert len(classes)==28
for i,C in enumerate(classes):
 x=min(C);o=order(x)
 assert all(ci[power(x,j)]==i for j in range(1,o+1) if gcd(j,o)==1)
K=classes[2];k0=min(K);S={I};gens=[]
for k in sorted(K):
 if k not in S:gens.append(k);S=closure(gens)
 if len(S)==20160:break
assert len(S)==20160
kt={};C=[]
for g in S:
 gi=inverse(g);k=comp(comp(gi,k0),g);kt[k]=g
 if k==k0:C.append((g,gi))
assert len(kt)==315 and len(C)==64
CC=[(g+tail,gi+tail) for g,gi in C]
@lru_cache(maxsize=100000)
def canon(t):
 g=kt[t[-1]];gi=inverse(g);u=tuple(comp(comp(g,x),gi) for x in t[:-1])
 return min(tuple(gi2[:42].translate(x+tail).translate(g2) for x in u) for g2,gi2 in CC)+(k0,)
def h(t,i,sgn):
 x,y=t[i:i+2]
 if sgn==1:xy=(comp(comp(x,y),inverse(x)),x)
 else:xy=(y,comp(comp(inverse(y),x),y))
 return t[:i]+xy+t[i+2:]
def braid(t,i):
 for j in range(2,i,-1):t=h(t,j,1)
 t=h(h(t,i,1),i,1)
 for j in range(i+1,3):t=h(t,j,-1)
 return t
z=perm('100010001',3); assert z not in S
assert all(comp(comp(comp(z,x),inverse(z)),inverse(x)) in S for x in (a,b))
def zact(t):return canon(tuple(conjugate(x,z) for x in t))
def orbit(t):
 t=canon(t);seen={t:0};q=[t];edges=[[],[],[]]
 for v in q:
  for i in (0,1,2):
   w=canon(braid(v,i))
   if w not in seen:seen[w]=len(q);q.append(w)
   edges[i].append(seen[w])
 return q,seen,edges
def cycles(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i in seen:continue
  j=i;n=0
  while j not in seen:seen.add(j);n+=1;j=p[j]
  assert j==i;out.append(n)
 return sorted(out)
CSa=[g for g in S if comp(g,a)==comp(a,g)]
assert len(CSa)==168
assert len({conjugate(a,g) for g in S})==len([x for x in classes[3] if comp(x,inverse(a)) in S])
Bs={x for x in classes[16] if comp(x,inverse(b)) in S};assert len(Bs)==336
bs=[]
while Bs:
 y=min(Bs);orb={conjugate(y,g) for g in CSa};assert orb<=Bs;Bs-=orb;bs.append(y)
assert len(bs)==5
seenall=set();types=Counter();genset={}
for y in bs:
 C=[g for g in CSa if comp(g,y)==comp(y,g)]
 ks=set(K)
 while ks:
  k=min(ks);orb={conjugate(k,g) for g in C};assert orb<=ks;ks-=orb
  c=comp(inverse(comp(a,y)),k);t=canon((a,y,c,k));i=ci[c];types[i]+=1
  genset[t]=i
assert len(genset)==sum(types.values())==684
assert types=={22:132,24:342,27:210}
records=[]
for t,i in sorted(genset.items()):
 if t in seenall:continue
 q,seen,edges=orbit(t);n=len(q);seenall.update(q);assert all(x in genset for x in q)
 assert all(edges[2][edges[1][edges[0][j]]]==j for j in range(n))
 if len(closure(t))!=241920: continue
 invol=[seen[zact(x)] for x in q];assert all(invol[invol[j]]==j and invol[j]!=j for j in range(n));assert all(p[invol[j]]==invol[p[j]] for p in edges for j in range(n))
 reps=sorted({min(j,invol[j]) for j in range(n)});ri={j:i for i,j in enumerate(reps)};pe=[[ri[min(p[j],invol[p[j]])] for j in reps] for p in edges]
 ng=1+(len(reps)-sum(len(cycles(p)) for p in pe))//2;rg=1+(n-sum(len(cycles(p)) for p in edges))//2
 branch=[2*len(cycles(p))-len(cycles(r)) for p,r in zip(pe,edges)]
 records.append((i,n,len(reps),ng,rg))
 print('class',i,'relative',n,'inner',len(reps),'genera',ng,rg,'inner cycles',[dict(Counter(cycles(p))) for p in pe],'double branching',branch)
 if i==22:
  assert branch==[0,0,6]
  assert [Counter(cycles(p)) for p in pe]==[{1:6,2:2,3:6},{1:1,3:3,4:2,5:2},{1:1,3:5,6:2}]
  assert [Counter(cycles(p)) for p in edges]==[{1:12,2:4,3:12},{1:2,3:6,4:4,5:4},{2:1,6:9}]
  from sympy.combinatorics import Permutation, PermutationGroup
  from math import factorial
  pg=PermutationGroup([Permutation(p) for p in pe])
  assert pg.order()==factorial(28)//2
assert seenall==set(genset)
assert sorted(records)==[(22,56,28,0,2),(24,272,136,4,16),(27,204,102,4,17)]
print('All exact relative Nielsen and genus certificates passed.')
