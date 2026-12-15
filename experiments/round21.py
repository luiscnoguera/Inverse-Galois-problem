"""Exact finite checks for Round 21; not a certification of local/global duality."""
import sympy as s
from itertools import product
x=s.symbols('x')
def vp(n,p):
    assert n>0
    a=0
    while n%p==0:n//=p;a+=1
    return a

def cubic_model(q,r):
    assert s.isprime(q) and s.isprime(r) and q%3==r%3==1
    split_q=pow(q,(r-1)//3,r)==1
    split_r=pow(r,(q-1)//3,q)==1
    old=min(vp(q**(1 if split_q else 3)-1,3)-1,
            vp(r**(1 if split_r else 3)-1,3)-1)
    exact=min(vp(q-1,3)-1,vp(r-1,3)-1) if split_q and split_r else 0
    return split_q,split_r,old,exact
assert cubic_model(19,37)==(False,True,1,0)
assert cubic_model(19,487)==(True,True,1,1)
print('C3^2 models:',cubic_model(19,37),cubic_model(19,487))
assert pow(13,6,19)!=1
assert vp(13**3-1,3)-1==1 and vp(13-1,3)-1==0
polys=[(1951,x**5-x**4-780*x**3-1795*x*x+3106*x+344,
        1951**4*(2*7*71*137)**2,3,13,5,1),
       (10267,x**5-25*x**3-7*x*x+116*x-45,
        10267**2*24**2,7,5,3,0)]
for q,f,disc,l1,l2,p,d in polys:
    assert s.discriminant(f,x)==disc
    assert s.Poly(f,x).count_roots(-s.oo,s.oo)==5
    assert s.Poly(f,x,modulus=l1).is_irreducible
    assert sorted(g.degree() for g,e in s.Poly(f,x,modulus=l2).factor_list()[1])==[1,1,3]
    assert s.isprime(q) and vp(q-1,p)-1==d
    print('A5 published field',q,'poly discriminant',disc,'odd-prime depth',p,d)
f=x**5-23*x**3+55*x*x-33*x-1
for d,q,roots in [(0,4129,[-575,-1572,-1652,1999,1800]),
                  (1,631,[-6,267,228,94,48]),
                  (2,16633,[-198,-3613,-3849,6328,1332]),
                  (3,35317,[-4827,-14129,7975,7799,3182])]:
    assert s.isprime(q) and vp(q-1,3)==d+1
    assert len(set(r%q for r in roots))==5
    assert all(int(f.subs(x,r))%q==0 for r in roots)
    print('A5 x C3: q',q,'depth',d)
assert 1-2==-1
assert not any((a*a+b*b)%4==3 for a,b in product(range(4),repeat=2))
assert not any((a*a+b*b)%4==0 for a,b in product(range(4),repeat=2) if (a%2 or b%2))
print('All Round 21 finite arithmetic checks passed.')
