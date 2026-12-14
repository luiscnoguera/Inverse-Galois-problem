from itertools import permutations, product

def mm(a,b):return tuple(a[b[i]] for i in range(5))
def inv(a):return tuple(a.index(i) for i in range(5))
e=tuple(range(5))
G=[p for p in permutations(range(5)) if sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0]
def pw(a,n):
    r=e
    for _ in range(n):r=mm(r,a)
    return r
C=frozenset(pw((1,2,3,4,0),i) for i in range(5))
sy5=sorted({frozenset(pw(g,i) for i in range(5)) for g in G if g!=e and pw(g,5)==e}, key=lambda x:sorted(x))
assert len(sy5)==6
act={g:tuple(sy5.index(frozenset(mm(mm(g,h),inv(g)) for h in U)) for U in sy5) for g in G}
i0=sy5.index(C)
D=[g for g in G if act[g][i0]==i0]
assert len(D)==10
reps=[next(g for g in G if act[g][i0]==i) for i in range(6)]
def perm(g,v):
    return tuple(v[act[inv(g)][i]] for i in range(6))
def chi(g):
    assert g in D
    return int(g not in C)
assert all(chi(mm(g,h))==(chi(g)+chi(h))%2 for g,h in product(D,repeat=2))
z={g:tuple(chi(mm(mm(inv(reps[i]),g),reps[act[inv(g)][i]])) for i in range(6)) for g in G}
assert all(sum(v)%2==0 for v in z.values())
assert all(z[mm(g,h)]==tuple((a+b)%2 for a,b in zip(z[g],perm(g,z[h]))) for g,h in product(G,repeat=2))
invls=[g for g in G if g!=e and pw(g,2)==e]
assert len(invls)==15
for g in invls:
    fixed=[i for i in range(6) if act[g][i]==i]
    assert len(fixed)==2 and all(z[g][i]==1 for i in fixed)

def lifts(g,m):
    for vals in product(range(m//2),repeat=5):
        v=tuple(z[g][i]+2*vals[i] for i in range(5))
        v=v+((-sum(v))%m,)
        assert tuple(a%2 for a in v)==z[g]
        yield v

def mul(x,y,m):
    v,g=x;w,h=y
    return tuple((a+b)%m for a,b in zip(v,perm(g,w))),mm(g,h)
for m in (4,8):
    count=0
    for g in invls:
        i=next(i for i in range(6) if act[g][i]==i)
        for v in lifts(g,m):
            assert v[i]%2==1
            assert sum(v)%m==0
            p=(v,g);p2=mul(p,p,m);p4=mul(p2,p2,m)
            if m==4: assert p4==((0,)*6,e)
            else: assert p4[0][i]==4
            count+=1
    assert count==15*(m//2)**5
    print('modulus',m,'group order',60*(m//2)**5,'involution lifts checked',count)
assert (13613-1)%4==0 and (13613-1)%8==4
assert (38569-1)%8==0 and (38569-1)%16==8
assert all((13613*x-x)%8==4 for x in (1,3,5,7))
def vp(n,p):
    a=0
    while n%p==0:n//=p;a+=1
    return a
for q,p,a,wanted in [(5,2,1,1),(17,2,1,3),(97,2,2,3),(109,3,1,2),(13613,2,1,1),(38569,2,1,2)]:
    assert vp(q-1,p)-a==wanted
print('Round 20 finite model checks passed')
