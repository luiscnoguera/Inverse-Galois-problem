from itertools import permutations
from fractions import Fraction
import sympy as s
a,t,x=s.symbols('a t x')
C=8*a**4-688*a**3+16524*a**2-157464*a+531441
H=2*a**2*(2*a**2-44*a+243)
D=t*t+C*t+H*H
assert s.expand(C+2*H-(2*a-27)**4)==0
assert s.expand(D-(t-H)**2-t*(2*a-27)**4)==0
p=41
assert s.isprime(p) and pow(3,20,p)==p-1
assert all(pow(z%p,20,p)==1 for z in [-1,2,5])
def vpunit(a):
    v=0
    while a%p==0:a//=p;v+=1
    return v,a%p
def hilbert(a,b):
    v,u=vpunit(a);w,z=vpunit(b)
    return pow((-1)**(v*w)*pow(u,w,p)*pow(z,v,p)%p,(p-1)//2,p)
for a,b in permutations([3,41,123],2):
    assert hilbert(a,b)==p-1
    for c in [2,5]:assert hilbert(a,-c*b)==p-1
print('all six labelings fail both conic families at 41')
I=s.eye(2);A=s.Matrix([[1,0],[0,-1]]);B=s.Matrix([[0,1],[1,0]])
assert A*A==B*B==I and A*B==-B*A
R=s.Matrix([[0,-1],[1,-1]]);J=s.Matrix([[0,1],[1,0]])
assert R**3==I and J**2==I and J*R*J==R**-1
B=(I-R)*J
assert B**2==3*I and B*R==R**-1*B
j=lambda z: s.cancel((z*z-z+1)**3/(z*z*(z-1)**2))
assert s.cancel(j(1-x)-j(x))==s.cancel(j(1/x)-j(x))==0
for p0,q0,delta in [(-1,-1,-23),(-21,14,31752)]:
    f=s.Poly(x**3+p0*x+q0,x)
    assert f.is_irreducible and s.discriminant(f)==delta
    assert not s.integer_nthroot(abs(delta),2)[1] or delta<0
    g=s.Poly(delta*(x*x-x+1)**3+27*p0**3*x*x*(x-1)**2,x).primitive()[1]
    assert g.degree()==6 and g.is_irreducible
    print('S3 cubic',f.as_expr(),'discriminant',delta,'j/256',Fraction(-27*p0**3,delta),'sextic',g.as_expr())
assert 31752==2*126**2
assert pow(2,1,3)==2
print('Round 29 exact tests passed')
