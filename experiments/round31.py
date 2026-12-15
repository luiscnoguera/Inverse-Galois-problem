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
labels=[(1,0),(0,1),(1,1)]
allgroups=set()
for a,b in product(labels,repeat=2):
 if a==b:continue
 stats=Counter(); groups=set()
 for x in by[a]:
  X=pp(x,41)
  for y in by[b]:
   if comp(y,x)!=comp(X,y):continue
   H=gen(x,y);groups.add(H);stats[(O[x],O[y],len(H))]+=1
 print(a,b,'pairs',sum(stats.values()),'subgroups',len(groups),'stats',sorted(stats.items()))
 assert sum(stats.values())==360 and len(groups)==90
 assert all(k[2]==8 for k in stats)
 allgroups.update(groups)
C3=[g for g in G if O[g]==3]
assert len(C3)==80 and len(allgroups)==90
for H in allgroups:
 assert Counter(O[h] for h in H)=={1:1,2:3,4:4}
 assert all(comp(x,y)==comp(y,x) for x,y in product(H,repeat=2))
 x=next(h for h in H if O[h]==4)
 y=next(h for h in H if O[h]==2 and h!=pp(x,2))
 assert gen(x,y)==H
 for z in C3:
  assert len(gen(x,y,z))==1440
print('all local group/cubic element combinations generate H:',len(allgroups)*len(C3))
import sympy as sy
from fractions import Fraction
c=2**14*3**12*5**5
x=sy.symbols('x')
u=Fraction(-821,819);v=Fraction(-4,819);t=u*u
assert u*u-205*v*v==1 and 5*(t-1)==41*(5*v)**2
for q,tt,ds in [(23,6,(1,3,3,3)),(37,36,(5,5)),(61,47,(1,1,4,4))]:
 assert sy.isprime(q) and pow(3,(q-1)//2,q)==pow(41,(q-1)//2,q)==1
 assert t.numerator*pow(t.denominator,-1,q)%q==tt
 f=sy.Poly((x*x-405)**4*(x*x+50*x+945)-c*tt,x,modulus=q)
 assert f.degree()==10 and sy.gcd(f,f.diff()).degree()==0
 factors=f.factor_list()[1]
 assert all(e==1 for g,e in factors)
 assert tuple(sorted(g.degree() for g,e in factors))==ds
print('S6 input over Q, cubic witness over Q(sqrt3) at 23: exact arithmetic passed')
