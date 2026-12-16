from itertools import product
# R=F2[x,y]/(x^2,y^2), bit order 1,x,y,xy.
def mx(a): return ((a&1)<<1)|((a&4)<<1)
def my(a): return ((a&1)<<2)|((a&2)<<2)
def on_pair(f,a): return f(a&15)|(f(a>>4)<<4)
W={mx(a)|(my(a)<<4) for a in range(8)}
assert len(W)==8
assert all(on_pair(mx,w) in W and on_pair(my,w) in W for w in W)
def red(a):return min(a^w for w in W)
Q=sorted({red(a) for a in range(256)})
assert len(Q)==32
X=lambda a:red(on_pair(mx,a));Y=lambda a:red(on_pair(my,a))
Z=lambda a:red(X(a)^Y(a)^X(Y(a)))
assert all(X(X(a))==Y(Y(a))==0 and X(Y(a))==Y(X(a)) for a in Q)
ix,iy,iz=({f(a) for a in Q} for f in (X,Y,Z))
Z1={(a,b) for a,b in product(Q,repeat=2) if X(a)==Y(b)==0 and X(b)==Y(a)}
B1={(X(a),Y(a)) for a in Q}
Zloc={(a,b) for a,b in Z1 if a in ix and b in iy and red(a^b^X(b)) in iz}
assert B1<=Zloc<=Z1
assert (len(Z1),len(B1),len(Zloc))==(64,4,8)
assert len(Z1)//len(B1)==16 and len(Zloc)//len(B1)==2
w=min(Zloc-B1)
assert w==(0,6)
print('Module order:',len(Q),'cocycles:',len(Z1),'coboundaries:',len(B1),'locally trivial cocycles:',len(Zloc))
print('Nontrivial cyclically trivial cocycle:',w)
assert 17%13==2**2%13 and 13%17==8**2%17
assert 17%8==1 and 13%8==5
print('Biquadratic local conditions verified.')
from sympy import Poly, symbols, resultant
x=symbols('x')
for n in range(8,31,2):
    f=Poly(x**n-x-1,x)
    assert f.is_irreducible
    disc=int(f.discriminant()); norm_der=int(resultant(f.as_expr(),f.diff().as_expr(),x))
    norm_root=(-1)**n*int(f.eval(0))
    assert norm_root==-1
    assert norm_der==(-1)**(n*(n-1)//2)*disc
    assert norm_der*norm_root**(n*(n-1)//2%2)==disc
    if n in (8,10,12,14):print('n, discriminant, derivative norm:',n,disc,norm_der)
print('12 exact Selmer discriminant norm identities passed.')
