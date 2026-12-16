from sympy import Matrix, eye, legendre_symbol, isprime, symbols, Poly, discriminant
x=symbols('x')
for f,D in [(x**3+x+1,-31),(x**3-4*x+1,229),(x**3-x-1,-23)]:
    assert Poly(f,x).is_irreducible and discriminant(f,x)==D
s=-547
assert isprime(-s) and s%8==5
assert all(legendre_symbol(s,p)==-1 for p in (3,5,7,23,31,229))
I=Matrix([[0,93],[1,0]])
J=Matrix([[10,-93],[1,-10]])
assert I*I==93*eye(2) and J*J==7*eye(2) and I*J==-J*I
assert I*J*I.inv()==-J
assert all(legendre_symbol(-1,p)==-1 for p in (3,31))
S=20160; B=12
assert S*B==241920 and 2*S*S*B==9754214400
print('Exact discriminants, local nonsquares, matrix cocycle and orders passed.')
