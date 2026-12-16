from math import prod
from sympy import symbols, primerange, discriminant, factorint, Poly, legendre_symbol
x=symbols('x')
def check(ds,ell,limit):
    P={3}
    for d in ds:
        P.update(p for p in factorint(abs(d)) if p!=2)
    M=8*prod(P)
    assert M%ell
    out=[]
    for r in primerange(3,limit):
        if r%M!=1 or r%(ell**2)!=1+ell: continue
        f=x**3+3*(r-1)*x+2*(r-1)
        assert (r-1)%ell==0 and (r-1)%(ell**2)!=0
        assert Poly(f,x).is_irreducible
        assert discriminant(f,x)==-108*r*(r-1)**2
        for d in ds:
            assert legendre_symbol(d,r)==1
            assert all(r%p==1 for p in factorint(abs(d)) if p!=2)
        out.append(r)
        if len(out)==5: break
    assert out
    return out
if __name__=='__main__':
    print(check([-1,2,3,5,7],11,1000000))
    print(check([-1,2,3,5,7,11],13,20000000))
