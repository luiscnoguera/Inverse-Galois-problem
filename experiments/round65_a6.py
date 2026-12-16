# Exact targeted certificate for Round 65. Requires numpy.
from itertools import product
from math import gcd
from collections import Counter
from functools import lru_cache
import numpy as np

# F9=F3[i], i^2=-1. Encode a+b*i as a+3*b.
def add(a,b):return (a%3+b%3)%3+3*((a//3+b//3)%3)
def neg(a):return (-(a%3))%3+3*((-(a//3))%3)
def mul(a,b):
 x,y=a%3,a//3;z,w=b%3,b//3
 return (x*z-y*w)%3+3*((x*w+y*z)%3)
inv={a:next(b for b in range(1,9) if mul(a,b)==1) for a in range(1,9)}
sq={mul(a,a) for a in range(1,9)}
def frob(a):return mul(mul(a,a),a)
I=tuple(range(10))
def comp(a,b):return tuple(a[i] for i in b)
def inverse(a):return tuple(a.index(i) for i in range(10))
def power(a,n):
 r=I
 for _ in range(n):r=comp(r,a)
 return r
def order(a):
 r=a;n=1
 while r!=I:r=comp(r,a);n+=1
 return n
G={}
for a,b,c,d in product(range(9),repeat=4):
 det=add(mul(a,d),neg(mul(b,c)))
 if not det or next(x for x in (a,b,c,d) if x)!=1:continue
 for e in (0,1):
  p=[]
  for x in range(10):
   if x==9:n,m=a,c
   else:
    if e:x=frob(x)
    n,m=add(mul(a,x),b),add(mul(c,x),d)
   p.append(mul(n,inv[m]) if m else 9)
  G[tuple(p)]=(int(det not in sq),e)
assert len(G)==1440
P=sorted(G);idx={p:i for i,p in enumerate(P)};N=len(P);one=idx[I]
Q=[G[p] for p in P];S=[i for i in range(N) if Q[i]==(0,0)]
assert len(S)==360
arr=np.array(P,dtype=np.int64);weights=10**np.arange(9,-1,-1);codes=arr@weights
M=np.empty((N,N),np.int32)
for i in range(N):M[i]=np.searchsorted(codes,arr[i][arr]@weights)
IV=[idx[inverse(p)] for p in P]
C=np.array([M[M[g],IV[g]] for g in range(N)])
M=M.tolist();C=C.tolist()
rem=set(range(N));cl=[];ci={}
while rem:
 a=min(rem);R={C[g][a] for g in range(N)};rem-=R
 for x in R:ci[x]=len(cl)
 cl.append(R)
assert len(cl)==13
assert all(idx[power(P[min(R)],j)] in R for R in cl for j in range(1,order(P[min(R)])+1) if gcd(j,order(P[min(R)]))==1)
def gen(t):
 seen={one};todo=[one]
 for x in todo:
  for y in t:
   z=M[x][y]
   if z not in seen:seen.add(z);todo.append(z)
 return len(seen)
for i,j,k,n in [(1,3,12,48),(8,9,10,40)]:
 a=min(cl[i]);bs=[b for b in cl[j] if ci[IV[M[a][b]]]==k]
 assert len(bs)==n==N//len(cl[i])
 assert any(gen((a,b))==N for b in bs)
 print('Rigid triple',i,j,k,'fixed-first candidates',n)
def h(t,i,s):
 x,y=t[i:i+2];xy=(C[x][y],x) if s==1 else (y,C[IV[y]][x]);return t[:i]+xy+t[i+2:]
def braid(t,i):
 for j in range(2,i,-1):t=h(t,j,1)
 t=h(h(t,i,1),i,1)
 for j in range(i+1,3):t=h(t,j,-1)
 return t
def cycles(p):
 seen=set();out=[]
 for i in range(len(p)):
  if i in seen:continue
  j=i;n=0
  while j not in seen:seen.add(j);n+=1;j=p[j]
  assert j==i;out.append(n)
 return sorted(out)
reps={}
for g in range(N):reps.setdefault(Q[g],g)
K=cl[5];kt={};central={}
for k in sorted(K):
 if k in kt:continue
 cs=[]
 for g in S:
  x=C[IV[g]][k];kt[x]=(k,g)
  if x==k:cs.append(g)
 central[k]=cs
@lru_cache(None)
def canon(t):
 k,g=kt[t[-1]];u=tuple(C[g][x] for x in t[:-1])
 return min(tuple(C[c][x] for x in u) for c in central[k])+(k,)
def outer(t,b):return canon(tuple(C[reps[b]][x] for x in t))
def ocan(t):return min(outer(t,b) for b in reps)
# Exact enumeration of all relative Nielsen classes of the selected type.
aa=[];rem=set(cl[1])
while rem:
 a=min(rem);rem-={C[g][a] for g in S};aa.append(a)
allts=set()
for a in aa:
 ca=[g for g in S if C[g][a]==a];rem=set(cl[3])
 while rem:
  b=min(rem);rem-={C[g][b] for g in ca};cab=[g for g in ca if C[g][b]==b];ks=set(K)
  while ks:
   k=min(ks);ks-={C[g][k] for g in cab};c=M[IV[M[a][b]]][IV[k]]
   if ci[c]==8:allts.add(canon((a,b,c,k)))
seen=set();records=[]
for t in sorted(allts):
 if t in seen:continue
 q=[t];idx2={t:0};edges=[[],[],[]]
 for x in q:
  for i in range(3):
   y=canon(braid(x,i))
   if y not in idx2:idx2[y]=len(q);q.append(y)
   edges[i].append(idx2[y])
 assert set(q)<=allts
 seen.update(q)
 if gen(t)!=1440:continue
 qs=set(q)
 for b in reps:qs.update(outer(x,b) for x in q)
 seen.update(qs)
 os=sorted({ocan(x) for x in qs});oi={x:i for i,x in enumerate(os)}
 oe=[[oi[ocan(canon(braid(x,i)))] for x in os] for i in range(3)]
 n=len(os);cs=[cycles(p) for p in oe];g=1+(n-sum(map(len,cs)))//2
 assert [dict(Counter(c)) for c in cs]==[{1:1,2:2,3:3},{1:2,2:2,4:2},{1:1,4:2,5:1}]
 assert all(oe[0][oe[1][oe[2][j]]]==j for j in range(n)) or all(oe[2][oe[1][oe[0][j]]]==j for j in range(n))
 assert {b for b in reps if outer(t,b) in set(q)}=={(0,0),(0,1)}
 hits=[]
 for i,p in enumerate(oe):
  vis=set()
  for j in range(n):
   if j in vis:continue
   jj=j;w=0
   while jj not in vis:vis.add(jj);jj=p[jj];w+=1
   x=os[j];y=x
   for _ in range(w):y=canon(braid(y,i))
   b=[b for b in reps if outer(x,b)==y];assert len(b)==1
   if b[0]!=(0,0):
    xx=x
    for jj in range(2,i,-1):xx=h(xx,jj,1)
    pp=M[xx[i]][xx[i+1]]
    hits.append((i,w,b[0],order(P[pp]),gen(xx[i:i+2]),gen(xx[:i]+xx[i+2:])))
 assert sorted(hits)==[(1,1,(0,1),4,20,8)]*2
 records.append((n,len(q),len(qs),g))
 print('Hurwitz degree, relative component, total relative, genus:',records[-1])
 print('Relative ramification:',hits)
assert seen==allts
assert records==[(14,28,56,0)]
print('Round 65 exact targeted certificate passed.')
