from pathlib import Path
import runpy
from itertools import permutations
runpy.run_path(str(Path(__file__).with_name("round70.py")))
G=list(permutations(range(5)));identity=tuple(range(5))
def mul(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def powg(a,n):
 b=identity
 for _ in range(n):b=mul(a,b)
 return b
def cyc(a):
 seen=set();out=[]
 for i in range(len(a)):
  if i not in seen:
   j=i;k=0
   while j not in seen:seen.add(j);k+=1;j=a[j]
   out.append(k)
 return tuple(sorted(out))
P=sorted({tuple(sorted(powg(g,j) for j in range(5))) for g in G if cyc(g)==(5,)})
assert len(P)==6
H=[g for g in G if tuple(sorted(mul(mul(g,h),inv(g)) for h in P[0]))==P[0]]
assert len(H)==20 and any(cyc(g)==(1,2,2) for g in H) and any(cyc(g)==(1,4) for g in H)
patterns={}
for g in G:
 p=tuple(P.index(tuple(sorted(mul(mul(g,h),inv(g)) for h in C))) for C in P)
 ct=cyc(g);rt=cyc(p)
 assert patterns.setdefault(ct,rt)==rt
 if (5-len(ct))%2==0:assert any(k%2 for k in rt)
print("S5 cycle partitions -> six-point partitions:",patterns)
import sympy as s
u,t,x,v=s.symbols("u t x v")
f=((x+8)*(x-1)**4+4*(x+2)*(x-1)**2*u+2*x*u**2)**2+t*(x*x+8)
Q=t*t+(8*u**4-688*u**3+16524*u*u-157464*u+531441)*t+4*u**4*(2*u*u-44*u+243)**2
assert s.expand(s.discriminant(f,x)+2**29*t**5*Q**3)==0
assert s.expand(s.discriminant(Q,t)+(2*u-27)**4*(8*u-81)**3)==0
T=2*(8*u-81)*(2*u-27)**2*v-4*u**4+360*u**3-8856*u*u+86022*u-295245
assert s.expand(Q.subs(t,T)-2*(2*u-27)**4*(8*u-81)**2*(u+2*v*v+v-10))==0
print("Malle discriminants and substitution verified.")
ps=[p for p in s.primerange(5,10001) if p%24 in (1,23) and s.legendre_symbol(7,p)==-1]
assert len(ps)==152
print("New modular primes through 10000:",len(ps),ps[:12])
