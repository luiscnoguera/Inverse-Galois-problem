"""Exact polynomial and arithmetic certificates for Round 44; not full arithmetic geometry."""
from math import comb, factorial
import sympy as s
x,t,w=s.symbols('x t w')
# X_0(2) branch indices and Tate normalization.
assert s.expand((t+16)**3-1728*t-(t-8)**2*(t+64))==0
assert s.cancel(s.diff((t+16)**3/t,t)-2*(t-8)*(t+16)**2/t**2)==0
assert s.cancel((4096*w+16)**3/(4096*w)-(1+256*w)**3/w)==0
jinv=w/(1+256*w)**3
assert s.series(jinv+744*jinv**2,w,0,3).removeO()==w-24*w*w
for p in (5,7,17,23,73,257,65537):
    assert s.isprime(p)
    for n in (1,2,3,4): assert p**n>2*n
    if p in (5,17,257,65537): assert (p-1)&(p-2)==0
print('X0(2) ramification, Tate normalization and Hensel bound checked.')
# Mestre: rational split poles, skew matrix kernel, exact derivative square.
for n in (5,7,9,11):
    a=list(range(n)); M=s.Matrix(n,n,lambda i,j:0 if i==j else s.Rational(1,a[i]-a[j]))
    v=M.nullspace()[0]; den=s.ilcm(*[z.q for z in v]); c=[int(z*den) for z in v]
    assert M*s.Matrix(c)==s.zeros(n,1) and all(c)
    P=s.Poly(s.prod(x-z for z in a),x)
    parts=[P.exquo(s.Poly(x-z,x)) for z in a]
    Q=-sum((c[i]**2*parts[i] for i in range(n)),s.Poly(0,x))
    R=sum((c[i]*parts[i] for i in range(n)),s.Poly(0,x))
    assert (P.degree(),Q.degree(),R.degree())==(n,n-1,n-1)
    assert Q.diff()*P-P.diff()*Q==R**2
    assert all(s.gcd(U,V).degree()==0 for U,V in [(P,Q),(P,R),(Q,R),(R,R.diff())])
    D=s.Poly(s.resultant(R.as_expr(),Q.as_expr()-t*P.as_expr(),x),t)
    assert D.degree()==n-1 and s.gcd(D,D.diff()).degree()==0
    print(f'Mestre n={n}: {n-1} distinct finite critical values, all inertia C3; c={c}')
# M23 quadratic-conjugate branch pair: degree-23 rational power map.
d=-23;m=23
P=s.Poly(sum(comb(m,k)*d**((k+1)//2)*x**(m-k) for k in range(1,m+1,2)),x)
Q=s.Poly(sum(comb(m,k)*d**(k//2)*x**(m-k) for k in range(0,m+1,2)),x)
T=s.Poly(x*x-d,x)
assert (P.degree(),Q.degree())==(22,23) and s.gcd(P,Q).degree()==0
assert P**2-d*Q**2==-d*T**m
assert P.diff()*Q-P*Q.diff()==-m*d*T**(m-1)
assert P.LC()==-529 and Q.LC()==1
assert s.factorint(2688)=={2:7,3:1,7:1}
assert s.factorint(10200960)=={2:7,3:2,5:1,7:1,11:1,23:1}
print('M23: branch-pair power map exact; unramified at infinity over t=0.')
# Sample kernel orders: S_3 is not odd, use C7 semidirect C3 (2^3=1 mod7).
assert pow(2,3,7)==1 and 2%7!=1
assert 7200*21==151200
assert factorial(7)//2*factorial(8)//2==50803200
assert 10200960*5*11*23==12904214400
assert 7200*5**9*21==295312500000
print('All Round44 certificates passed.')
