from sympy import I, symbols, Poly, discriminant, legendre_symbol, isprime, totient, simplify
from math import log
x = symbols('x')
for f,D in [(x**3+x+1,-31),(x**3-4*x+1,229),(x**3-x-1,-23)]:
    assert Poly(f,x).is_irreducible and discriminant(f,x)==D
for q,r,s,z in [(93,41,4,1),(-687,49,1,4),(69,233,28,1)]:
    assert r*r-q*s*s==193*z*z
assert 10**2-93==7
assert all(legendre_symbol(-1,p)==-1 for p in [3,31])
basis=[(0,0),(1,0),(0,1),(1,1)]
# map (a,-b) to (a,b): j -> sqrt(-1)*j
for a,b in [(93,7),(-1,1),(-687,43)]:
    for u,v in basis:
        for s,t in basis:
            w=((u+s)%2,(v+t)%2)
            c=(-1)**(v*s)*a**((u+s)//2)*b**((v+t)//2)
            cm=(-1)**(v*s)*a**((u+s)//2)*(-b)**((v+t)//2)
            assert simplify(cm*I**w[1]-c*I**(v+t))==0
            assert abs(c)==abs(cm)
for M,l,rs in [(840,11,[129361,231001,332641,739201,840841]),(9240,13,[11411401,16096081])]:
    Q=M*l*l
    for r in rs:
        assert isprime(r) and r%M==1 and r%(l*l)==1+l
    print(Q,totient(Q),float((totient(Q)*log(Q))**2))
print('all exact checks passed')
