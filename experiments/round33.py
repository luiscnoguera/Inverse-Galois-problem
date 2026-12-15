from itertools import product
from collections import Counter, defaultdict
from math import lcm
# F9 = F3[i]/(i^2+1). Encode a+b*i as a+3*b.
def add(x,y):return (x%3+y%3)%3+3*((x//3+y//3)%3)
def neg(x):return (-x%3)%3+3*(-(x//3)%3)
def mul(x,y):
 a,b=x%3,x//3;c,d=y%3,y//3
 return (a*c-b*d)%3+3*((a*d+b*c)%3)
def powf(x,k):
 r=1
 while k:
  if k&1:r=mul(r,x)
  x=mul(x,x);k//=2
 return r
inv={x:powf(x,7) for x in range(1,9)}
assert all(mul(x,inv[x])==1 for x in inv)
squares={mul(x,x) for x in range(1,9)}
def det(a,b,c,d):return add(mul(a,d),neg(mul(b,c)))
I=tuple(range(10))
def comp(x,y):return tuple(x[t] for t in y)
def pp(x,n):
 r=I
 while n:
  if n&1:r=comp(r,x)
  x=comp(x,x);n//=2
 return r
def order(x):
 seen=set();n=1
 for i in I:
  if i in seen:continue
  j=i;k=0
  while j not in seen:seen.add(j);k+=1;j=x[j]
  n=lcm(n,k)
 return n
G={}
for a,b,c,d in product(range(9),repeat=4):
 D=det(a,b,c,d)
 if not D:continue
 first=next(x for x in (a,b,c,d) if x)
 if first!=1:continue
 for e in range(2):
  P=[]
  for x in I:
   if x==9:u,v=a,c
   else:
    z=powf(x,3**e);u,v=add(mul(a,z),b),add(mul(c,z),d)
   P.append(mul(u,inv[v]) if v else 9)
  G[tuple(P)]=(int(D not in squares),e)
assert len(G)==1440
O={x:order(x) for x in G}; by=defaultdict(list)
for x,v in G.items():by[v].append(x)
def gen(*gs):
 S={I};queue=[I]
 for z in queue:
  for g in gs:
   w=comp(z,g)
   if w not in S:S.add(w);queue.append(w)
 return frozenset(S)

# Ordered four-point inner Nielsen set; exact arithmetic only.
L=sorted(G)
iv={g:tuple(g.index(i) for i in I) for g in L}
def cj(h,g):return comp(comp(h,g),iv[h])
A=[g for g in L if G[g]==(0,1) and O[g]==2]
B=[g for g in L if G[g]==(0,1) and O[g]==4]
C=[g for g in L if G[g]==(1,0) and O[g]==2]
assert [len(x) for x in (A,B,C)]==[30,90,36]
assert all({cj(h,X[0]) for h in L}==set(X) for X in (A,B,C))
a=A[0];cent=[h for h in L if cj(h,a)==a]
transport={cj(h,a):iv[h] for h in L}
def canon(t):
 h=transport[t[0]];u=tuple(cj(h,g) for g in t)
 return min(tuple(cj(k,g) for g in u) for k in cent)
raw=[]
for b,c in product(B,C):
 d=iv[comp(comp(a,b),c)]
 if d in C:raw.append((a,b,c,d))
assert len(raw)==312
reps={canon(t) for t in raw};assert len(reps)==8
N=sorted(t for t in reps if len(gen(*t))==1440);assert len(N)==6
index={t:i for i,t in enumerate(N)}
def braid(t,i):
 t=list(t);x,y=t[i:i+2];t[i:i+2]=[cj(x,y),x];return tuple(t)
def word(t,w):
 for i in w:t=braid(t,i)
 return t
def perm(w):return [index[canon(word(t,w))] for t in N]
p,q=perm([0,0]),perm([1,1]);r=perm([1,1,0,0])
assert all(sorted(x)==list(range(6)) for x in (p,q,r))
def cycles(P):
 rem=set(range(6));out=[]
 while rem:
  i=min(rem);o=[];j=i
  while j in rem:rem.remove(j);o.append(j);j=P[j]
  assert j==i;out.append(o)
 return out
assert [sorted(map(len,cycles(v))) for v in (p,q,r)]==[[1,5],[1,1,4],[1,1,4]]
orb={0};todo=[0]
for i in todo:
 for j in [p[i],q[i]]:
  if j not in orb:orb.add(j);todo.append(j)
assert len(orb)==6
assert 1+(6-sum(len(cycles(v)) for v in (p,q,r)))//2==0
for v,w,expected in [(p,[0,0],[(1,(0,0)),(5,(0,0))]),(q,[1,1],[(1,(0,1)),(1,(0,1)),(4,(0,0))]),(r,[1,1,0,0],[(1,(0,0)),(1,(0,0)),(4,(0,0))])]:
 data=[]
 for o in cycles(v):
  t=N[o[0]];u=word(t,w*len(o));hh=[h for h in L if tuple(cj(h,g) for g in u)==t]
  assert len(hh)==1;data.append((len(o),G[hh[0]]))
 assert sorted(data)==expected
 print('cusp ramification and adjustment labels:',sorted(data))

# Index-five cusp: explicit normalizer calculation.
t0=next(t for t in N if O[comp(t[0],t[1])]==5)
z=comp(t0[0],t0[1]);main=gen(z,t0[2],t0[3]);tail=gen(t0[0],t0[1])
assert len(main)==10 and len(tail)==120 and word(t0,[0,0]*5)==t0
nm=[h for h in L if all(cj(h,g) in main for g in main)]
nt=[h for h in L if all(cj(h,g) in tail for g in tail)]
assert len(nm)==40 and set(nt)==set(tail)
assert all(G[h][0]==0 for h in nt)
for h in nm:
 k=next(k for k in range(1,5) if cj(h,z)==pp(z,k))
 assert G[h][1]==int(k in (2,3))
print('Round33 cusp normalizer certificates passed')
from fractions import Fraction as F
from math import gcd
from sympy import isprime
s=F(-6);qm=5*s*s-4*s+1;lam=-32*s**5/((s-1)**4*(5*s*s+4*s+1));t=4*lam/3;a=1-t;r=a*(1-lam);x=a*a;y=a*a*2*lam/3
assert qm==205 and lam==F(248832,376957) and t==F(331776,376957) and a==F(45181,376957)
A=45181*157;assert isprime(45181) and isprime(157) and a==F(A,(157*49)**2)
assert 5*qm*t*(t-lam)==41*(5*2*lam/3)**2
assert pow(A%41,20,41)==40
assert y*y==x*(x-a)*(x-r) and y!=0
Ns=[]
for p in (11,13):
 def m(z):return z.numerator*pow(z.denominator,-1,p)%p
 R,T=m(a),m(r);assert R*T*(R-T)%p!=0
 Np=1+sum(1 if z==0 else 2 if pow(z,(p-1)//2,p)==1 else 0 for z in (i*(i-R)*(i-T)%p for i in range(p)))
 Ns.append(Np)
assert Ns==[16,12] and gcd(*Ns)==4
print('Round33 explicit T-prime and non-torsion certificate passed',A,Ns)
