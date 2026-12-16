from sympy import primerange, legendre_symbol
from collections import Counter
from itertools import product

def norm(A,p):
    z=pow(next(x for x in A if x),-1,p)
    return tuple(x*z%p for x in A)
def mul(A,B,p):
    a,b,c,d=A;e,f,g,h=B
    return norm(((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p),p)
def det(A,p):return (A[0]*A[3]-A[1]*A[2])%p
I=(1,0,0,1)
def order(A,p):
    x=A;n=1
    while x!=I:x=mul(x,A,p);n+=1
    return n
def generate(A,U,p):
    seen={I};q=[I]
    for x in q:
        for g in (A,U):
            y=mul(x,g,p)
            if y not in seen:seen.add(y);q.append(y)
    return len(seen)
hist=Counter()
for p in primerange(5,10001):
    p=int(p); choices=[m for m in (2,3) if legendre_symbol(m,p)==-1]
    assert bool(choices)==(p%24 not in (1,23))
    if not choices:hist['excluded']+=1;continue
    m=choices[0];a=-pow(m,-1,p)%p; A=norm((0,a,1,0),p);U=(1,1,0,1);B=mul(A,U,p)
    assert order(A,p)==2 and order(B,p)==(4 if m==2 else 6)
    assert legendre_symbol(det(A,p),p)==legendre_symbol(det(B,p),p)==-1
    hist['covered']+=1
    if p<=43:
        assert generate(A,U,p)==p*(p*p-1)
        candidates=[]
        for x in range(p):
            for y in range(p):
                C=(x,y,1,-x%p)
                if det(C,p) and (1-m*det(C,p))%p==0:candidates.append(C)
        assert len(candidates)==p
        print('p',p,'order',order(B,p),'group',p*(p*p-1),'rigid candidates',len(candidates))
assert hist=={'covered':932,'excluded':295}
print(dict(hist))

# Independent check of the obstruction at the real place for Aut(A6).
def add(a,b):return (a%3+b%3)%3+3*((a//3+b//3)%3)
def neg(a):return (-(a%3))%3+3*((-(a//3))%3)
def m9(a,b):
    x,y=a%3,a//3;z,w=b%3,b//3
    return (x*z-y*w)%3+3*((x*w+y*z)%3)
inv={a:next(b for b in range(1,9) if m9(a,b)==1) for a in range(1,9)}
sq={m9(a,a) for a in range(1,9)}
perms={};identity=tuple(range(10))
for a,b,c,d in product(range(9),repeat=4):
    det9=add(m9(a,d),neg(m9(b,c)))
    if not det9 or next(x for x in (a,b,c,d) if x)!=1:continue
    for e in (0,1):
        P=[]
        for x in range(10):
            if x==9:n,m=a,c
            else:
                if e:x=m9(m9(x,x),x)
                n,m=add(m9(a,x),b),add(m9(c,x),d)
            P.append(m9(n,inv[m]) if m else 9)
        perms[tuple(P)]=(int(det9 not in sq),e)
assert len(perms)==1440
counts=Counter(v for P,v in perms.items() if P!=identity and tuple(P[P[i]] for i in range(10))==identity)
assert counts=={(0,0):45,(0,1):30,(1,0):36}
print('A6 involution counts by outer coordinate:',dict(counts))
