import sympy as s
from itertools import product
x=s.symbols("x"); q=3701
f=x**5-7402*x**3-3701*x**2+14804*x+11103
assert s.isprime(q) and q%25==1 and q%125!=1
assert s.Poly(f,x).count_roots(-s.oo,s.oo)==5
assert s.discriminant(f,x)==(3*97*1607*q*q)**2
for p,ds in ((2,[5]),(5,[1,1,3])):
    ff=s.Poly(f,x,modulus=p)
    assert s.gcd(ff,ff.diff()).degree()==0
    assert sorted(g.degree() for g,e in s.factor_list(ff)[1])==ds
print("A5 3701: five real roots, discriminant, Frobenius types, v5(q-1)=2")
I=s.eye(2); M=s.Matrix([[0,-1],[1,-1]]); B=s.Matrix([[0,1],[1,0]]); J=I+2*M
assert M**3==B**2==I and B*M*B==M.inv()
assert J**2==-3*I and J*M==M*J and B*J*B==-J
def normalize(T):
    v=list(T); a=next(a for a in v if a); return tuple(z/a for z in v)
G=[M**i*B**j*J**k for i,j,k in product(range(3),range(2),range(2))]
assert len(set(map(normalize,G)))==12
assert s.discriminant(x**3-x-1,x)==-23
assert not any((a*a-69*b*b-2*c*c)%9==0 and (a%3 or b%3 or c%3)
               for a,b,c in product(range(9),repeat=3))
assert s.Rational(1,2)**2-69*s.Rational(1,2)**2==-17
print("12 projective matrices, 729 mod9 residues, rational norm -17; all certificates passed")
