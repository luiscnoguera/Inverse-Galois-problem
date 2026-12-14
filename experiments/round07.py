"""Exact arithmetic for Round 7. Not a formal proof of cohomology."""
import sympy as s
b,x=s.symbols("b x")
D=27*b**4+9258408*b**2-8719702096
d=D.subs(b,1)
F=d*D
y0=-d
ell=s.diff(F,b).subs(b,1)/(2*y0)
m=(s.diff(F,b,2).subs(b,1)-2*ell**2)/(4*y0)
q=s.expand(y0+ell*(b-1)+m*(b-1)**2)
q0=(-40365985742515107*b**2+86659846520832*b+75912108097351077196)/8710443661
assert s.expand(q-q0)==0
assert s.expand(q*q-F-21664961630208*(b-1)**3*(76033206054578622517*b+227776690277795746695)/75871828771455082921)==0
bb=s.Rational(-227776690277795746695,76033206054578622517)
yy=q.subs(b,bb)
assert yy==s.Rational(50141624467269029027683673621685041793419887267549,5781048422938011301041425039853179415289)
assert yy**2==F.subs(b,bb) and D.subs(b,bb)!=0
assert bb!=1
f=x**7-22*x**6+141*x**5-(202+bb)*x**4+(bb-430)*x**3+768*x**2+320*x-512
assert s.Poly(f,x).count_roots(-s.oo,s.oo)==7
for p,r,degs in [(3,0,[1,3,3]),(11,1,[7]),(23,5,[1,2,4])]:
    assert bb.p*pow(int(bb.q),-1,p)%p==r
    # Reduce rational coefficients explicitly.
    cs=[int(c.p)*pow(int(c.q),-1,p)%p for c in s.Poly(f,x).all_coeffs()]
    g=s.Poly.from_list(cs,x,modulus=p)
    factors=g.factor_list()[1]
    assert all(e==1 for _,e in factors)
    assert sorted(h.degree() for h,e in factors)==degs
    print("Frobenius",p,r,degs)
DD=D.subs(b,bb); B=(1-d)*(4-DD)
assert DD.p%2==DD.q%2==1
assert B.p%8==6 and B.q%8==1
assert DD==d*(yy/d)**2
assert all((M%7!=0 or M%13!=0) for M in [448,52,20,14])
assert [pow(1652,2**i,2699) for i in range(11)]==[1652,415,2188,2017,896,1213,414,1359,765,2241,1941]
assert pow(1652,1349,2699)==2698
print("Round 7 exact certificates passed. b* =",bb)
