"""Exact finite certificates for Round 22. See ROUND-22.md for the theorems."""
from itertools import product, permutations
import sympy as s
x,y=s.symbols('x y')
DATA={
1951:([344,3106,-1795,-780,-1,1],265683278,
[[-240655640,-37649116,-59140504,15843306,30675720],
[145511132,-7030250,5319991,-5670383,138831274],
[58758030,-5222936,26483022,-10688460,37740532],
[59940,-5328,110219,-39449,-16158],
[-75240,6688,-34277,14145,-48420]],5,-390,[]),
10267:([-45,116,-7,-25,0,1],123204,
[[43980,20196,81498,56676,89940],
[11457,-27089,-92565,10722,5361],
[-24234,-24138,6198,-29196,-14598],
[-942,-74,7272,-2172,-1086],
[1287,1409,-1107,1398,699]],3,-1676,[4899,129])}

class Ring:
    def __init__(self,p,n,rel):
        self.p=p; self.n=n; self.mod=p**n; self.rel=rel; self.d=len(rel)
    def vec(self,a):return (a%self.mod,)+(0,)*(self.d-1)
    def add(self,a,b):return tuple((u+v)%self.mod for u,v in zip(a,b))
    def neg(self,a):return tuple(-u%self.mod for u in a)
    def mul(self,a,b):
        d=self.d;c=[0]*(2*d-1)
        for i in range(d):
            for j in range(d):c[i+j]+=a[i]*b[j]
        for k in range(2*d-2,d-1,-1):
            for j in range(d):c[k-d+j]+=c[k]*self.rel[j]
        return tuple(v%self.mod for v in c[:d])
    def sm(self,vs):
        a=self.vec(0)
        for v in vs:a=self.add(a,v)
        return a
    def pr(self,vs):
        a=self.vec(1)
        for v in vs:a=self.mul(a,v)
        return a
    def pw(self,a,k):
        b=self.vec(1)
        while k:
            if k&1:b=self.mul(a,b)
            a=self.mul(a,a);k//=2
        return b
    def ev(self,cs,a):
        b=self.vec(0)
        for c in reversed(cs):b=self.add(self.mul(b,a),self.vec(c) if isinstance(c,int) else c)
        return b
    def det(self,A):
        n=len(A)
        return self.sm(self.mul(self.vec((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))),self.pr(A[i][p[i]] for i in range(n))) for p in permutations(range(n)))
    def norm(self,a):
        t=(0,1)+(0,)*(self.d-2)
        return int(s.Matrix(self.d,self.d,lambda i,j:self.mul(a,self.pw(t,j))[i]).det())%self.mod

def trace_check(q):
    F,D,N,*_=DATA[q];f=sum(c*x**i for i,c in enumerate(F))
    co=s.Poly(f,x).all_coeffs();p=[s.Integer(5)]
    for k in range(1,9):
        p.append(-sum(co[j]*p[k-j] for j in range(1,min(k,6)))-(k*co[k] if k<=5 else 0))
    G=s.Matrix(5,5,lambda i,j:p[i+j]);N=s.Matrix(N)
    assert N.T*G*N==D**2*s.eye(5)
    for j in range(5):
        b=sum(N[i,j]*x**i for i in range(5))/D
        ch=s.Poly(s.resultant(f,y-b,x),y)
        den=int(s.ilcm(*[v.q for v in ch.all_coeffs()]))
        assert set(s.factorint(den))<={2,q}
        print(q,'column',j,'coefficient denominator',s.factorint(den))

def spin_num(R,roots,D,N):
    W=[[R.sm(R.mul(R.vec(N[k][j]),R.pw(r,k)) for k in range(5)) for j in range(5)] for r in roots]
    dd=R.det(W);d5=R.vec(D**5)
    modcheck=R.p**(R.n-(3 if R.p==2 else 1))
    if all((a+b)%modcheck==0 for a,b in zip(dd,d5)):
        W[0],W[1]=W[1],W[0];roots[0],roots[1]=roots[1],roots[0];dd=R.det(W)
    assert any((a+b)%modcheck!=0 for a,b in zip(dd,d5))
    assert all((a-b)%modcheck==0 for a,b in zip(dd,d5))
    z=R.det([[R.add(W[i][j],R.vec(D*int(i==j))) for j in range(5)] for i in range(5)])
    return z

def dyadic(q):
    F,D,N,*_=DATA[q]
    n,rel,drop=(24,[-1,0,-1],2) if q==1951 else (26,[-1,-1],3)
    R=Ring(2,n,rel);res=list(product(range(2),repeat=R.d))
    rr=[v for v in res if all(a%2==0 for a in R.ev(F,v))]
    for k in range(1,n):
        rr=[w for v in rr for u in res for w in [tuple(v[i]+2**k*u[i] for i in range(R.d))] if all(a%2**(k+1)==0 for a in R.ev(F,w))]
    rr=sorted(set(tuple(a%2**(n-drop) for a in r) for r in rr))
    assert len(rr)==5
    z=spin_num(R,rr,D,N)
    v=min((a&-a).bit_length()-1 if a else n for a in z)
    unit=tuple(a//2**v for a in z)
    if q==1951:
        assert z==(9739136,16390592,2448064) and v==6
        nm=R.norm(unit)%4
        nm=nm*pow((D//2)%4,-15,4)%4
        assert nm==3
    else:
        assert z==(42517504,46273536) and v==10
        unit=R.mul(unit,R.vec(pow((D//4)%8,-5,8)))
        assert tuple(a%8 for a in unit)==(1,5)
        u=(1,4)
        squares={tuple(a%8 for a in R.mul(w,w)) for w in product(range(8),repeat=2) if any(a%2 for a in w)}
        choices=[]
        for sign in [1,-1]:
            for unram in [0,1]:
                base=R.mul(R.vec(sign),R.pw(u,unram))
                if tuple(a%8 for a in R.mul(unit,base)) in squares:choices.append((sign,unram))
        assert choices==[(-1,1)]
    print(q,'dyadic numerator',z,'valuation',v,'sign -1')
    return -1

def ramified(q):
    F,D,N,e,r,simple=DATA[q]
    ff=s.Poly(sum(F[i]*(x+r)**i for i in range(6)),x)
    a=[int(ff.nth(i)) for i in range(6)]
    assert all(v%q==0 for v in a[:e])
    d=(-a[0]//q*pow(a[e],-1,q))%q;assert d
    R=Ring(q,8,[q*d]+[0]*(e-1));t=(0,1)+(0,)*(e-2)
    h=[R.mul(R.vec(a[i]//q),R.pw(t,i)) for i in range(e)]+[R.mul(R.vec(a[i]*d),R.pw(t,i-e)) for i in range(e,6)]
    def newton(h,u):
        hd=[R.mul(R.vec(i),h[i]) for i in range(1,len(h))]
        for _ in range(10):
            b=R.ev(hd,u);v=R.vec(pow(b[0]%q,-1,q))
            for _ in range(8):v=R.mul(v,R.add(R.vec(2),R.neg(R.mul(b,v))))
            assert R.mul(b,v)==R.vec(1)
            u=R.add(u,R.neg(R.mul(R.ev(h,u),v)))
        assert R.ev(h,u)==R.vec(0)
        return u
    roots=[newton([R.vec(c) for c in F],R.vec(a)) for a in simple]
    for u in range(1,q):
        if u**e%q==1:roots.append(R.add(R.vec(r),R.mul(t,newton(h,R.vec(u)))))
    assert len(roots)==5
    z=spin_num(R,roots,D,N)
    if not any(z):
        for i,j,k in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]:
            roots[i],roots[j],roots[k]=roots[j],roots[k],roots[i]
            z=spin_num(R,roots,D,N)
            if any(z):break
    assert any(z)
    def vp(a):
        if not a:return R.n
        v=0
        while a%q==0:a//=q;v+=1
        return v
    v=min(e*vp(a)+i for i,a in enumerate(z))
    assert v==(19 if q==1951 else 14)
    spinval=v-5*e
    assert q%4==3
    sign=1 if spinval%2==0 else -1
    print(q,'ramified numerator valuation',v,'spin valuation',spinval,'sign',sign)
    return sign

for q,expect in [(1951,-1),(10267,1)]:
    trace_check(q)
    assert dyadic(q)*ramified(q)==expect
    print(q,'global Artin sign',expect)
# Finite test of the involution lattice swap-block identity.
for n in range(2,7):
    m=2**n;h=m//2
    minus={((b-a)%m,(a-b)%m) for a in range(m) for b in range(m)}
    plus={((a+b)%m,(a+b)%m) for a in range(m) for b in range(m)}
    rhs={((b-a)%m,(a-b)%m) for a in [0,h] for b in [0,h]}
    assert minus&plus==rhs
print('Round 22 exact certificates passed')
