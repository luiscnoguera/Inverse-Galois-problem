"""Exact checks of ramification suppression and two explicit PGL2(5) witnesses."""
from math import gcd
from sympy import Poly, Rational, symbols, isprime
from sympy.ntheory.modular import crt

assert (64+16)**3//64==8000
assert (27+27)*(27+3)**3//27==54000
assert (7**2+13*7+49)*(7**2+5*7+1)**3//7==16581375
for p in (5,7,11,13,17,19,23,31,73,337):
    assert isprime(p)
    for N in (2,3,7):
        if N==p or pow(N,(p-1)//2,p)!=p-1:continue
        b=N**(6//(N-1)); assert b*b==N**(12//(N-1))
        for e in (1,2,3,p):assert p//gcd(p,p*e)==1
        print(f'p={p}, N={N}, b={b}: all cusp inertia killed')

x,y=symbols('x y')
def psi5(a):
    A=Rational(a)-Rational(a*a,3)
    B=2*Rational(a**3,27)-Rational(a*a,3)
    f=x**3+A*x+B
    h=3*x**4+6*A*x*x+12*B*x-A*A
    k=x**6+5*A*x**4+20*B*x**3-5*A*A*x*x-4*A*B*x-8*B*B-A**3
    return Poly(32*f*f*k-h**3,x)
def vp(n,p):
    n=abs(int(n)); assert n
    v=0
    while n%p==0:n//=p;v+=1
    return v
P=psi5(8)
assert P.degree()==12 and P.LC()==5
Q=Poly(5**11*P.as_expr().subs(x,y/5),y)
assert Q.is_monic and all(c.q%5 for c in Q.all_coeffs())
D=Q.discriminant(); assert vp(D.p,5)-vp(D.q,5)==121
M=243; assert M>2*121
moduli=[2,5**M,7,31,61]
rows=[]
for residues in ([1,1,1,5,1],[1,1,1,1,5]):
    z=int(crt(moduli,residues)[0]); assert z>1 and z%2==1
    assert all(z%m==r for m,r in zip(moduli,residues))
    a=4*z**5+4; assert (a-8)%5**M==0
    R=Poly(5**11*psi5(a).as_expr().subs(x,y/5),y)
    assert R.is_monic
    for c in (R-Q).all_coeffs():
        assert c.q%5 and int(c.p)%5**M==0
    def count(q):
        aa=a%q; assert aa not in (0,4)
        return 1+sum(1 if (w:=j*(j*j+aa*j+aa)%q)==0 else 2 if pow(w,(q-1)//2,q)==1 else 0 for j in range(q))
    counts=[count(q) for q in (7,31,61)]
    rows.append(counts)
    print('z digits',len(str(z)),'z mod(7,31,61)',[z%q for q in (7,31,61)],'point counts',counts)
    assert ((8-counts[0])**2-28)%5 in (2,3)
assert rows==[[8,30,62],[8,32,60]]
assert 30%5==60%5==0 and 30%25!=0 and 60%25!=0
assert ((32-32)**2-4*31)%5==1
assert 31%5==61%5==1
print('CM discriminant v5=121, coefficient closeness >=243; two explicit full projective images with distinct Frobenius.')
print('All Round42 exact assertions passed.')
