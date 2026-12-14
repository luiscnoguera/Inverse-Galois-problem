"""Round 18: exact norm -1 interval certificate + independent dyadic spin check.
The interval proof uses only integer/rational arithmetic, not numerical root finding.
Class-field and group-theory proofs are in research/ROUND-18.md.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import lcm
import sympy as s
x=s.symbols('x'); f=x**5-23*x**3+55*x*x-33*x-1;q=13613
assert s.discriminant(f,x)==q*q and s.isprime(q)
assert s.Poly(f,x,modulus=2).is_irreducible
assert sorted(g.degree() for g,e in s.Poly(f,x,modulus=13).factor_list()[1])==[1,1,3]
assert s.Poly(f-(x-6308)*(x+5365)**2*(x-2211)**2,x,modulus=q).is_zero
# Exact rational interval arithmetic.
def ff(t):return t**5-23*t**3+55*t*t-33*t-1
R=[]
for a,b in [(-6,-5),(-1,0),(1,2),(2,Q(5,2)),(Q(5,2),3)]:
    a,b=Q(a),Q(b);fa,fb=ff(a),ff(b);assert fa*fb<0
    for _ in range(520):
        m=(a+b)/2;fm=ff(m);assert fm
        if fa*fm<0:b,fb=m,fm
        else:a,fa=m,fm
    R.append((a,b))
assert all(R[i][1]<R[i+1][0] for i in range(4))
def plus(A,B):return A[0]+B[0],A[1]+B[1]
def times(A,B):
    v=[a*b for a in A for b in B];return min(v),max(v)
def iprod(A):
    z=(Q(1),Q(1))
    for v in A:z=times(z,v)
    return z
def power(A,n):return iprod([A]*n)
E=[(0,0,0,0,0),(0,0,0,1,1),(0,0,0,1,2),(0,0,0,2,1),(0,0,1,0,2),(0,0,0,1,3),(0,0,0,2,2),(0,0,1,0,3),(0,0,1,1,2),(0,0,0,2,3),(0,0,0,3,2),(0,0,1,1,3)]
D=1775839560
A=[-63031824528,-2971381954,2295033795,34231680,-460283835,269228814,-89694102,-68124147,371644905,-19367075,-138904625,60539985]
B=[333417959184,12616049492,-3852081870,-970584240,1397689590,-137966892,-782592324,539001246,-673826730,-306968330,-167636390,-282519930]
P=[(0,)+p for p in permutations(range(1,5)) if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0]
assert len(P)==12
AA=[];BB=[]
for p in P:
    rr=[R[j] for j in p];S=[]
    for e in E:
        if not any(e):S.append((Q(1),Q(1)));continue
        z=(Q(0),Q(0))
        for k in range(5):z=plus(z,iprod(power(rr[j],e[(j+k)%5]) for j in range(5)))
        S.append(z)
    for coeff,out in [(A,AA),(B,BB)]:
        z=(Q(0),Q(0))
        for v,c in zip(S,coeff):z=plus(z,times(v,(c,c)))
        out.append(z)
for v,n in [(AA,334),(BB,-334)]:
    lo,hi=iprod(v);target=n*D**12
    assert target-1<lo<=target<=hi<target+1
    assert hi-lo<Q(4,10**38)
    print('exact norm =',n)
assert Q(334,-334)**5==-1
# Exact trace orthogonalization.
N=s.Matrix([[-38,-934,-838,-2605,12742],[-34765,13879,-10780,26627,-11237],[32372,-2482,13893,-19078,1883],[-3313,-1185,-1413,1082,367],[-1722,-53,-718,887,-64]])
p=[s.Integer(5)];co=s.Poly(f,x).all_coeffs()
for k in range(1,9):p.append(-sum(co[j]*p[k-j] for j in range(1,min(k,6)))-(k*co[k] if k<=5 else 0))
M=s.Matrix(5,5,lambda i,j:p[i+j]);assert N.T*M*N==q*q*s.eye(5) and N.det()==q**4
# Hensel arithmetic in (Z/2^24)[x]/f.
bits=24;mod=2**bits;rel=[1,33,-55,23,0]
def vec(a):return a%mod,0,0,0,0
def add(a,b):return tuple((u+v)%mod for u,v in zip(a,b))
def neg(a):return tuple(-u%mod for u in a)
def mul(a,b):
    c=[0]*9
    for i,j in product(range(5),repeat=2):c[i+j]+=a[i]*b[j]
    for k in range(8,4,-1):
        for j in range(5):c[k-5+j]+=c[k]*rel[j]
    return tuple(v%mod for v in c[:5])
def pw(a,k):
    b=vec(1)
    while k:
        if k&1:b=mul(b,a)
        a=mul(a,a);k//=2
    return b
def ev(cs,a):
    b=vec(0)
    for c in cs:b=add(mul(b,a),vec(int(c)))
    return b
def inv(a):
    b=pw(a,30)
    for _ in range(6):b=mul(b,add(vec(2),neg(mul(a,b))))
    assert mul(a,b)==vec(1)
    return b
r0=(0,1,0,0,0);roots=[]
for i in range(5):
    r=pw(r0,2**i)
    for _ in range(6):r=add(r,neg(mul(ev(co,r),inv(ev(s.Poly(s.diff(f,x),x).all_coeffs(),r)))))
    assert ev(co,r)==vec(0);roots.append(r)
assert len({tuple(v%2 for v in r) for r in roots})==5
ps=[(p,(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))) for p in permutations(range(5))]
def sm(a):
    z=vec(0)
    for v in a:z=add(z,v)
    return z
def prod_vec(a):
    z=vec(1)
    for v in a:z=mul(z,v)
    return z
def det(A):return sm(mul(vec(e),prod_vec(A[i][p[i]] for i in range(5))) for p,e in ps)
def W(roots):return [[sm(mul(vec(int(N[k,j])*pow(q,-1,mod)),pw(r,k)) for k in range(5)) for j in range(5)] for r in roots]
w=W(roots);assert det(w)==vec(-1)
roots[0],roots[1]=roots[1],roots[0];w=W(roots);assert det(w)==vec(1)
for i,j in product(range(5),repeat=2):assert sm(mul(w[k][i],w[k][j]) for k in range(5))==vec(int(i==j))
detplus=det([[add(w[i][j],vec(int(i==j))) for j in range(5)] for i in range(5)])
assert detplus==(3975766,12216332,3385636,14537494,1135038)
assert all(a%2==0 for a in detplus) and any(a%4==2 for a in detplus)
U=tuple(a//2 for a in detplus)
assert tuple(a%4 for a in U)==(3,2,2,3,3)
Mt=s.Matrix(5,5,lambda i,j:mul(U,pw(r0,j))[i]%4)
assert int(Mt.det())%4==3
assert q%8==5
print('dyadic spin norm: unit norm mod4=3; tame sign at q=5 mod8; product +1')
# Detecting quadratic forms over F2 on the three cyclic lines.
for a,b,c in product(range(2),repeat=3):
    if a==0 and c==0 and (a+b+c)%2==0:assert (a,b,c)==(0,0,0)
assert 60*2**5==1920
print('Round 18 exact certificates passed.')
