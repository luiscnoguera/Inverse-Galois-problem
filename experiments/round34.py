"""Round 34: exact rank and point certificates, no Sage/PARI or analytic rank."""
from fractions import Fraction as F
from math import gcd, prod, isqrt
from itertools import product
from sympy import factorint
def sf(n):
    return (-1 if n<0 else 1)*prod(int(p) for p,e in factorint(abs(n)).items() if e%2)
def primes(n):return [int(p) for p in factorint(abs(n))]
def vp(n,p):
    assert n!=0
    k=0
    while n%p==0:n//=p;k+=1
    return k
def cl(x,p):
    v=vp(x,p);u=x//p**v
    if p==2:return (v%2)*4+{1:0,3:1,5:2,7:3}[u%8]
    return 2*(v%2)+int(pow(u%p,(p-1)//2,p)!=1)
def local(R,S,p):
    k=3 if p==2 else 1
    roots=[0,R,S];out=set()
    def record(C):
        if C[0]^C[1]^C[2]==0:out.add(tuple(C))
    def go(z,h):
        vals=[None if (z-r)%p**h==0 else vp(z-r,p) for r in roots]
        unknown=[i for i,v in enumerate(vals) if v is None or v+k>h]
        if not unknown:
            record([cl(z-r,p) for r in roots]);return
        if len(unknown)==1 and vals[unknown[0]] is None:
            i=unknown[0];C=[cl(z-r,p) if j!=i else 0 for j,r in enumerate(roots)]
            C[i]=C[0]^C[1]^C[2];record(C);return
        for j in range(p):go(z+j*p**h,h+1)
    go(0,0)
    out.add((0,0,0))
    for h in range(1,k):
        for u in range(1,p**k):
            if u%p==0:continue
            record([cl(u-p**h*r,p)^cl(p**h,p) for r in roots])
    for i,r in enumerate(roots):
        C=[cl(r-z,p) if j!=i else 0 for j,z in enumerate(roots)]
        C[i]=C[0]^C[1]^C[2];assert tuple(C) in out
    assert len(out)==(8 if p==2 else 4)
    return out
def divs(P):
    out=[1]
    for p in P:out += [d*p for d in out]
    return out
def upper(R,S):
    ps,p2,p3=primes(R*S),primes(R*(R-S)),primes(S*(R-S))
    cand=[]
    for d,e in product(divs(ps),divs(p2)):
        f=d*e//gcd(d,e)**2
        if any(f%p==0 and p not in p3 for p in set(ps+p2)):continue
        cand.extend([(d,e,f),(d,-e,-f)])
    stats=[len(cand)]
    for p in sorted(set([2]+ps+p2+p3)):
        image=local(R,S,p)
        cand=[C for C in cand if tuple(cl(d,p) for d in C) in image]
        stats.append((p,len(cand)))
    return cand,stats
def sqroot(a):
    a=F(a);z=F(isqrt(a.numerator),isqrt(a.denominator))
    assert z*z==a
    return z
def fiber(s,a=3,b=41):
    Qm=5*s*s-4*s+1;Qp=5*s*s+4*s+1
    lam=-32*s**5/((s-1)**4*Qp);k=5*Qm/b
    return Qm,Qp,lam,k
def roots(j,l,a):
    qm=5*j*j-4*j*l+l*l;qp=5*j*j+4*j*l+l*l
    D=qp*(j-l)**4;N=qm*(j+l)**4
    R=a*qm*D;S=a*qm*N
    q=prod(int(p)**(e//2) for p,e in factorint(gcd(R,S)).items())
    R//=q*q;S//=q*q
    _,Qp,lam,k=fiber(F(j,l),a)
    sqroot(5*Qp/41);sqroot(F(R)/(k*a))
    assert F(S,R)==1-lam
    return R,S
R,S=roots(3,8,3)
assert (R,S)==(4996875,7422987)
C,stats=upper(R,S)
assert stats==[512,(2,128),(3,32),(5,16),(11,16),(13,8),(41,8)]
assert set(C)=={(1,1,1),(1,-39,-39),(3,-3,-1),(3,13,39),(2665,205,13),(2665,-7995,-3),(7995,-615,-13),(7995,2665,3)}
print('Exact descent upper bound',stats)
h,j=579,59;D=h*h+39*j*j
M=F(1950*(h*h-39*j*j)-78*175*h*j,D)
U=F(175*(h*h-39*j*j)+2*1950*h*j,D)
V=sqroot(U*U+62208)
assert (M,U,V)==(F(-103077,628),F(224183,628),F(273481,628))
assert M*M+39*U*U==R and 39*(V*V-U*U)==S-R
x=M*M;y=39*M*U*V
assert y*y==x*(x-R)*(x-S) and y!=0
Ns=[]
for p in [7,17]:
    assert R*S*(R-S)%p!=0
    Ns.append(1+sum(1 if z==0 else 2 if pow(z,(p-1)//2,p)==1 else 0 for z in (i*(i-R)*(i-S)%p for i in range(p))))
assert Ns==[8,20] and gcd(*Ns)==4
print('Non-torsion certificate',x,y,Ns,'rank exactly one')
s=F(3,8);Qm,Qp,lam,k=fiber(s)
assert (Qm,Qp,lam,k)==(F(13,64),F(205,64),F(-62208,128125),F(65,2624))
assert k*(1-lam)==F(1573,8200)**2
scale=sqroot(F(R)/(3*k));assert scale==8200
X=R*S/x/scale**2;Y=-R*S*y/x**2/scale**3
u=sqroot(X/(9*k));v=Y/(9*k*u);t=1-3*u*u
assert (u,v,t)==(F(75988,7929),F(7418484713783,171842045400),F(-5753219797,20956347))
assert t not in [0,1,lam] and 1-t==3*u*u and 5*Qm*t*(t-lam)==41*v*v
print('Exact labelled quotient parameters',s,t,u,v)
for j,l,R,S in [(-14,25,171016499043,15865031523),(-34,5,9226638904275,3569383391187),(67,100,47594049245523,2974233241187283)]:
    assert roots(j,l,3)==(R,S)
    C,stats=upper(R,S);assert len(C)==4
    print('Rank zero certificate at',F(j,l),stats)
print('Round 34 exact finite checks passed.')
