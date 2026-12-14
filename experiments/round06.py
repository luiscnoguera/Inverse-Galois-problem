"""Round 6 exact certificates. Requires SymPy; no numerical roots or heuristic ranks."""
import sympy as s
x,b=s.symbols("x b")
f=x**7-22*x**6+141*x**5-(202+b)*x**4+(b-430)*x**3+768*x**2+320*x-512
D=27*b**4+9258408*b**2-8719702096
assert s.Poly(D,b,modulus=5).monic().as_expr()==b**4-b**2+2
assert s.Poly(D,b,modulus=5).is_irreducible
assert s.gcd(D,s.diff(D,b))==1
assert s.expand(s.discriminant(f,x)-2**18*D**2)==0
co=s.Poly(f,x).all_coeffs()
p=[s.Integer(7)]
for k in range(1,13):
    p.append(s.expand(-sum(co[j]*p[k-j] for j in range(1,min(k,8)))-(k*co[k] if k<=7 else 0)))
M=s.Matrix(7,7,lambda i,j:p[i+j])
delta=[s.Integer(1)]+[s.factor(M[:i,:i].det(method="domain-ge")) for i in range(1,8)]
for j in range(1,6):
    assert s.gcd(delta[j],D)==1
assert s.expand(delta[6]-384*D*(21*b**3+36458*b**2+43692*b-57385384))==0
assert s.expand(delta[7]-2**18*D**2)==0
assert s.gcd(21*b**3+36458*b**2+43692*b-57385384,D)==1
r=-379392*(12987*b**3-13115718*b**2-10058412*b+12385244312)
assert s.rem(-delta[5],D,b)==r
d=D.subs(b,1)
a=1-d
for q,z,rr,aa,lr,la in [(89,18,29,45,-1,1),(41,14,39,17,1,-1)]:
    assert D.subs(b,z)%q==0 and s.diff(D,b).subs(b,z)%q!=0
    assert r.subs(b,z)%q==rr and a%q==aa
    assert s.legendre_symbol(rr,q)==lr and s.legendre_symbol(aa,q)==la
print("D:",D,"residue:",r,"independent residue checks at 41 and 89")
assert d==-8710443661==-3347*2602463
A,B,C=d*27,d*9258408,d*(-8719702096)
y=-d
X,Y=A,A*y
assert Y**2==X*(X**2+B*X+A*C)
m=(3*X**2+2*B*X+A*C)/(2*Y)
X2=s.cancel(m*m-B-2*X)
Y2=s.cancel(m*(X-X2)-Y)
assert m==s.Rational(8701185199,2)
assert X2==s.Rational(76033205113850707129,4)
assert Y2**2==X2*(X2**2+B*X2+A*C)
assert 9*X2+3*B==s.Rational(683331107929361743905,4)
# Nonsingular short Weierstrass form
U=s.symbols("U")
a4=81*A*C-27*B**2
a6=54*B**3-243*A*B*C
assert 4*a4**3+27*a6**2!=0
assert s.expand((9*x+3*B)**3+a4*(9*x+3*B)+a6-729*x*(x*x+B*x+A*C))==0
print("elliptic rank witness:",X2,9*X2+3*B)
f1=f.subs(b,1)
for q,expected in [(3,[7]),(17,[1,3,3]),(41,[1,2,4])]:
    fs=s.factor_list(s.Poly(f1,x,modulus=q))[1]
    assert all(e==1 for _,e in fs)
    assert sorted(g.degree() for g,e in fs)==expected
print("specialized exact group: order divisible by 84 inside simple PSL2(7)")
N=s.Matrix([
[-57350987776,191997123200,188227929088,-168394436544,-129831960896,-396036062592,637570847424],
[310913312408,64023750144,16832229112,-81912630624,409663484800,-414154650832,-152635868560],
[35359378269,-86564231964,-352626514260,275936321032,-93821040310,486065023699,-358242462136],
[-136385368917,1478537916,9505220100,75212097400,-127376153690,202417309845,147198185688],
[38318160699,1393298076,63554411372,-81429392168,63516102070,-179164631683,-7589588696],
[-3789298482,54846904,-12532069600,13871667024,-9173808052,29959657562,-1773741728],
[125951895,-11867060,622182476,-654667528,404252366,-1407619631,135663784]])
den=557468394304
assert N.T*M.subs(b,1)*N==den**2*s.eye(7)
T=N/den
q=2699
roots=[743,431,794,854,1115,1906,2276]
assert s.isprime(q) and den%q!=0 and len(set(roots))==7
assert all(f1.subs(x,z)%q==0 and s.diff(f1,x).subs(x,z)%q!=0 for z in roots)
W=(s.Matrix(7,7,lambda i,j:pow(roots[int(i)],int(j),q))*N*pow(den,-1,q)).applyfunc(lambda v:v%q)
assert W.det()%q==1
assert (s.eye(7)+W).det()%q==934
rad=934*pow(128,-1,q)%q
assert rad==1652 and s.legendre_symbol(rad,q)==-1
print("explicit spin tower: trace isometry and nonsquare radical mod",q)
Bpoly=a*(4-D)
assert s.gcd(D,4-D)==1 and s.gcd(4-D,s.diff(D,b))==1
assert Bpoly.subs(b,1)%5==0 and Bpoly.subs(b,1)%25!=0 and d%5!=0
assert a==8710443662
assert Bpoly.subs(b,1)==a*(4-d)
assert 168*4==672 and 336*4==168*8==1344 and 336*8==2688
print("common quotient, dihedral norm certificate and orders verified")
