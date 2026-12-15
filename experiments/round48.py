import sympy as s
from math import gcd, prod, lcm, comb
from itertools import product, combinations
x,y=s.symbols('x y'); A=s.Rational(4,751689); C=s.Rational(4*5256144,396985753125)
N=4*(528125*y**6-1584375*y**5-2087394*y**4+6815413*y**3-2087394*y**2-1584375*y+528125)/s.Integer(396985753125)
D=(y*y-y+1)**3
assert s.cancel(N/D-A+C*y*y*(y-1)**2/D)==0
assert s.gcd(N,D)==1
for z in (1/y,1/(1-y),(y-1)/y,1-y,y/(y-1)):
 assert s.cancel((N/D).subs(y,z)-N/D)==0
M=s.Matrix([[0,-1],[1,-1]]); B=s.Matrix([[0,1],[1,0]])
assert M**3==s.eye(2) and B**2==s.eye(2) and B*M*B==M.inv()
print('Six anharmonic maps; linear S3 representation verified')
u,v=s.symbols('u v'); w=-u-v
ap=u*v+v*w+w*u; delta=((u-v)*(u-w)*(v-w))**2
assert s.expand((u-v)**2-(u-v)*(u-w)+(u-w)**2+3*ap)==0
assert s.expand(delta+4*ap**3+27*(-u*v*w)**2)==0
h=x**3-x-1
assert s.discriminant(h,x)==-23 and s.Poly(h,x).is_irreducible
t=A-C*s.Rational(-23,27)
assert t==s.Rational(6674108,132328584375)
print('t=',t)
P=(x**3-120*x+50)**5*(x+1)**5*x
Q=(85*x**5+1582*x**4+5140*x**3-3700*x**2+7250*x+s.Rational(625,2))**3*(130*x**5+3162*x**4+20580*x**3+13700*x**2-27750*x+11250)
F=s.Poly(P-t*Q,x); _,F=F.clear_denoms(); F=F.primitive()[1]
assert F.degree()==21
for p,expected in ((11,[7,14]),(31,[1,5,15])):
 assert F.LC()%p
 fp=s.Poly(F,x,modulus=p)
 assert s.gcd(fp,fp.diff()).degree()==0
 ds=sorted(g.degree() for g,e in s.factor_list(fp)[1])
 assert ds==expected
 print('Frobenius',p,ds,lcm(*ds))
checks=0
for p in (2,3,5):
 for n in range(1,10):
  for i in range(1,n+1):
   for j in range(2,min(n,p**(n-i+1))+1):
    a=n-i+1
    k=max(0,a-j+1)
    assert comb(p**a,j)%p**k==0;checks+=1
assert checks==645
print('weighted binomial checks',checks)
for p,q,r in combinations((2,3,5,7,11),3):
 for a,b,c in product(range(1,5),repeat=3):
  assert lcm(p**a,q**b,r**c)==p**a*q**b*r**c
print('640 coprime-degree fusion checks')
assert 20160*6==120960
print('All Round48 certificates passed.')
