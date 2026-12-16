from itertools import permutations
G=list(permutations(range(6)));I=tuple(range(6));n=4
def mul(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def closure(gs):
 s={I};q=[I]
 for x in q:
  for g in gs:
   y=mul(x,g)
   if y not in s:s.add(y);q.append(y)
 return s
P=closure([(1,0,2,3,4,5),(0,1,3,2,4,5),(2,3,0,1,4,5),(0,1,2,3,5,4)])
assert len(P)==16
# Even-weight vectors in F2^6 modulo the constant vector.
act={}
for g in G:
 row=[]
 for i in range(16):
  x=i|((i.bit_count()%2)<<5)
  y=sum(((x>>j)&1)<<g[j] for j in range(6))
  if y&16:y^=63
  row.append(y&15)
 act[g]=row
for g in P:
 for h in P:
  assert all(act[mul(g,h)][x]==act[g][act[h][x]] for x in range(16))
class Basis:
 def __init__(self):self.p={}
 def red(self,x):
  for j in sorted(self.p,reverse=True):
   if x>>j&1:x^=self.p[j]
  return x
 def add(self,x):
  x=self.red(x)
  if x:self.p[x.bit_length()-1]=x;return True
  return False
 def __len__(self):return len(self.p)
def kernel(cols):
 piv={};ker=[]
 for i,x in enumerate(cols):
  y=1<<i
  while x:
   j=x.bit_length()-1
   if j not in piv:piv[j]=(x,y);break
   a,b=piv[j];x^=a;y^=b
  if not x:ker.append(y)
 return ker
def complex2(Q,need_z=False):
 elems=sorted(Q-{I});ix={g:i for i,g in enumerate(elems)};m=len(elems)
 d1=[0]*(n*m);d2=[0]*(n*m*m) if need_z else None
 def idx2(g,h):return (ix[g]*m+ix[h]) if g!=I and h!=I else None
 for i,g in enumerate(elems):
  for j,h in enumerate(elems):
   o=n*(i*m+j)
   for b in range(n):
    d1[n*j+b]^=act[g][1<<b]<<o
    d1[n*i+b]^=1<<(o+b)
    if mul(g,h)!=I:d1[n*ix[mul(g,h)]+b]^=1<<(o+b)
   if need_z:
    for k,z in enumerate(elems):
     o=n*((i*m+j)*m+k)
     for b in range(n):
      d2[n*(j*m+k)+b]^=act[g][1<<b]<<o
      for l in (idx2(mul(g,h),z),idx2(g,mul(h,z)),idx2(g,h)):
       if l is not None:d2[n*l+b]^=1<<(o+b)
 B=Basis()
 for b in d1:B.add(b)
 if not need_z:return elems,ix,B
 Z=kernel(d2)
 for b in d1:
  z=0
  while b:
   l=b&-b;z^=d2[l.bit_length()-1];b^=l
  assert z==0
 HB=Basis();H=[]
 for z in Z:
  z=B.red(z)
  if HB.add(z):H.append(z)
 print('P order',len(Q),'dimZ2',len(Z),'dimB2',len(B),'dimH2',len(H))
 assert (len(Z),len(B),len(H))==(58,55,3)
 return elems,ix,B,H
E,IX,B,H=complex2(P,True);m=len(E)
def val(c,g,h):return (c>>(n*(IX[g]*m+IX[h])))&15 if g!=I and h!=I else 0
unseen=set(G);reps=[]
while unseen:
 g=min(unseen);coset={mul(mul(x,g),y) for x in P for y in P};unseen-=coset;reps.append(g)
print('double cosets',len(reps))
assert len(reps)==8
cols=[0]*len(H);shift=0
for g in reps:
 gi=inv(g);Q=P&{mul(mul(g,x),gi) for x in P}
 es,_,Bq=complex2(Q)
 for l,c in enumerate(H):
  res=0
  for i,x in enumerate(es):
   for j,y in enumerate(es):
    diff=val(c,x,y)^act[g][val(c,mul(mul(gi,x),g),mul(mul(gi,y),g))]
    res|=diff<<(n*(i*len(es)+j))
  cols[l]|=Bq.red(res)<<shift
 shift+=n*len(es)**2
Z=kernel(cols);print('stable H2 dim',len(Z),Z)
def sgn(g):return sum(g[i]>g[j] for i in range(6) for j in range(i+1,6))%2
delta=0
for i,g in enumerate(E):
 for j,h in enumerate(E):
  v=(1<<g[5])^(1<<5) if sgn(h) else 0
  if v&16:v^=63
  delta|=(v&15)<<(4*(i*m+j))
assert B.red(delta)
assert len(Z)==1
assert len({act[(1,0,2,3,4,5)][x]^x for x in range(16)})==2
assert len({act[(1,0,3,2,5,4)][x]^x for x in range(16)})==4
print('connecting sign nonzero on P; stable as globally defined; twisted modules inequivalent')
