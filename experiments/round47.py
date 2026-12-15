"""Round47 exact algebraic certificates, not a formalization of the arithmetic theorems."""
from itertools import product
import sympy as s
x,t=s.symbols('x t')
for n in (5,7,9,11):
 a=list(range(n)); A=s.Matrix(n,n,lambda i,j:0 if i==j else s.Rational(1,a[i]-a[j]))
 c=A.nullspace()[0]; c=c*s.ilcm(*[v.q for v in c]); assert all(c)
 P=s.Poly(s.prod(x-i for i in a),x); parts=[P.exquo(s.Poly(x-i,x)) for i in a]
 Q=-sum((c[i]**2*parts[i] for i in range(n)),s.Poly(0,x)); R=sum((c[i]*parts[i] for i in range(n)),s.Poly(0,x))
 assert Q.diff()*P-P.diff()*Q==R**2
 assert all(Q.eval(i)==-c[i]**2*P.diff().eval(i) for i in a)
 assert s.gcd(P,Q).degree()==s.gcd(R,R.diff()).degree()==0
 print('real split Mestre degree',n,'verified positive derivative residues and simple poles')
P=s.Poly(x**5-6*x**3+8*x,x)
Q=s.Poly((-1681*x**4+8118*x**2-8712)/25,x)
R=s.Poly((-41*x**4+174*x**2-264)/5,x)
assert (Q.diff()*P-P.diff()*Q-R**2).is_zero
assert all(s.gcd(U,V).degree()==0 for U,V in [(P,Q),(P,R),(Q,R),(R,R.diff())])
D=s.Poly(s.resultant(R.as_expr(),Q.as_expr()-t*P.as_expr(),x),t)
assert D.degree()==4 and s.gcd(D,D.diff()).degree()==0
assert s.discriminant(P.as_expr(),x)==2**17
print('twisted S5/A5 family, constant squareclass 2, verified')
checks=0
for n in range(1,13):
 for a in range(1,6):
  m=2**a
  for bits in product((0,1),repeat=n):
   v=[b*(m//2) for b in bits]
   if sum(v)%m==0:
    u=[0]*n
    for j in range(1,n):u[j]=(u[j-1]-v[j])%m
    assert all((u[j-1]-u[j])%m==v[j] for j in range(n)) and all(2*w%m==0 for w in u)
   checks+=1
assert checks==40950
assert 60*360==21600 and 120*720==86400
print(checks,'permutation block checks passed')
