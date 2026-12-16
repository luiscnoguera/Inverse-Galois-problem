"""Round 51 normalizer control, using R50's exact point-line model."""
from itertools import product
from math import gcd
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
def power(a,k):
 z=I
 while k:
  if k&1:z=comp(z,a)
  a=comp(a,a);k//=2
 return z
def closure(a,b):
 gs=[(a+tail,1),(b+tail,2)]; seen={I:0};q=[I]
 for x in q:
  for g,e in gs:
   z=x.translate(g); v=seen[x]^e
   if z not in seen:seen[z]=v;q.append(z)
   else:assert seen[z]==v
 return seen
for bs in ['133002020','131331032']:
 a,b=perm('001010100',1),perm(bs,2); G=closure(a,b);assert len(G)==241920
 for name,x,o in [('a',a,2),('b',b,8),('c',comp(a,b),6 if bs=='133002020' else 12)]:
  assert power(x,o)==I
  r={}
  for k in range(1,o):
   if gcd(k,o)!=1:continue
   y=power(x,k); cnt=[0]*4
   for g,e in G.items():
    if comp(g,x)==comp(y,g):cnt[e]+=1
   r[k]=cnt
  if name=='a':assert r[1]==[168]*4
  if name=='b':assert all(v==[8]*4 for v in r.values())
  print(bs,name,r)
