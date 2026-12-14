"""Round 13 exact finite arithmetic and normalized bar cochain rank certificates."""
from itertools import product
import sympy as s
x=s.symbols('x');v=s.Rational(16,3);a=3125-v*v;f=x**5-a*x+4*a
assert a==s.Rational(27869,9)
assert s.expand(s.discriminant(f,x)-(16*v*a*a)**2)==0
assert s.factorint(27869)=={29:1,31:2}
for q,expected in [(5,(5,)),(7,(5,)),(13,(1,1,3))]:
    cs=[int(c.p)*pow(int(c.q),-1,q)%q for c in s.Poly(f,x).all_coeffs()]
    fs=s.Poly.from_list(cs,x,modulus=q).factor_list()[1]
    assert all(e==1 for _,e in fs)
    assert tuple(sorted(h.degree() for h,e in fs))==expected
    print("Frobenius",q,expected)
g=x**3+10*x*x+75*x+500
assert s.expand((x-5)**2*g-(x**5-3125*x+12500))==0
assert s.discriminant(g,x)==-2*1250**2 and g.subs(x,5)==1250
assert s.isprime(937) and 937%8==1 and all(s.legendre_symbol(937,p)==1 for p in (3,29,31))
assert 60*2*16==1920

# F4 encoded as 0,1,w,w+1.
def mul(a,b):
    v=0
    for i in range(2):
        if b>>i&1:v^=a<<i
    if v&4:v^=7
    return v
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (mul(a,e)^mul(b,g),mul(a,f)^mul(b,h),mul(c,e)^mul(d,g),mul(c,f)^mul(d,h))
def inv(g):
    a,b,c,d=g
    return d,b,c,a
def act(g,v):
    a,b,c,d=inv(g);u,w=v&3,v>>2
    return (mul(u,a)^mul(w,c))|((mul(u,b)^mul(w,d))<<2)
def z(g):
    a,b,c,d=g
    return mul(mul(d,c),mul(d,c))|(mul(mul(a,b),mul(a,b))<<2)
G=[g for g in product(range(4),repeat=4) if mul(g[0],g[3])^mul(g[1],g[2])==1]
e=(1,0,0,1);P=[(1,a,0,1) for a in range(4)];A=(2,0,0,3)
assert len(G)==60
assert len({act(g,1) for g in G})==15
assert all(z(mm(g,h))==z(g)^act(g,z(h)) for g,h in product(G,repeat=2))
assert all(any(z(g)==act(g,b)^b for b in range(16)) for g in G)
assert not any(all(z(g)==act(g,b)^b for g in G) for b in range(16))

def rank(vectors):
    basis={}
    for v in vectors:
        while v:
            k=v.bit_length()-1
            if k in basis:v^=basis[k]
            else:basis[k]=v;break
    return len(basis)
def linrank(f,n):return rank(f(1<<i) for i in range(n))
def pack(vals):return sum(v<<(4*i) for i,v in enumerate(vals))
def delta1(H,u):
    non=[g for g in H if g!=e];ix={g:i for i,g in enumerate(non)}
    def co(g):return 0 if g==e else (u>>(4*ix[g]))&15
    return pack(co(g)^act(g,co(h))^co(mm(g,h)) for g,h in product(non,repeat=2))
def H1(H):
    n=4*(len(H)-1); Z=n-linrank(lambda u:delta1(H,u),n)
    B=linrank(lambda v:pack(act(g,v)^v for g in H if g!=e),4)
    return Z,B,Z-B
assert H1(G)==(6,4,2)
assert H1(P)==(4,2,2)
non=P[1:];pairs=list(product(non,repeat=2));ix={p:i for i,p in enumerate(pairs)}
triples=list(product(non,repeat=3));n=4*len(pairs);m=4*len(non)
def read(u,g,h):return 0 if e in (g,h) else (u>>(4*ix[g,h]))&15
def delta2(u):
    return pack(act(g,read(u,h,k))^read(u,mm(g,h),k)^read(u,g,mm(h,k))^read(u,g,h) for g,h,k in triples)
def change(u):
    def conjinv(g):return mm(mm(inv(A),g),A)
    return pack(read(u,g,h)^act(A,read(u,conjinv(g),conjinv(h))) for g,h in pairs)
r2=linrank(delta2,n);r1=linrank(lambda u:delta1(P,u),m)
rj=rank([delta2(1<<i)|(change(1<<i)<<(4*len(triples))) for i in range(n)]+[delta1(P,1<<i)<<(4*len(triples)) for i in range(m)])
assert (n,m,r2,r1,rj)==(36,12,26,8,36)
assert n-r2-r1==2
assert n+m-rj-(m-r1)-r1==0
print("H1(A5,V) dimension 2; H2(P,V) dimension 2, normalizer-invariant dimension 0")
print("Round 13 exact certificates passed.")
