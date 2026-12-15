"""Round 46 exact finite checks. External cohomology is not formalized."""
from itertools import permutations, combinations_with_replacement
from math import gcd
import sympy as s
x=s.symbols('x')
f=x**5-10*x**3-3*x**2+34*x-51
g=x**7-10*x**6+163*x**4-333*x**3+191*x**2-12*x-1
for h,disc,tests in [(f,(3*17*3299)**2,{5:[5],19:[1,1,3]}),
                      (g,(23*254106319)**2,{5:[7],13:[1,2,4]})]:
    n=int(s.degree(h,x)); D=int(s.discriminant(h,x)); D1=int(s.discriminant(s.diff(h,x),x))
    assert D==disc and D%2==1 and gcd(D,n*(n-1)*D1)==1
    for q,expected in tests.items():
        assert D%q
        fs=s.factor_list(h,modulus=q)[1]
        assert all(e==1 for _,e in fs)
        assert sorted(int(s.degree(a,x)) for a,_ in fs)==expected
    print('degree',n,'discriminant',D,'gcd criterion=1','Frobenius',tests)
mask=63
V=[0]+[(1<<i)|(1<<j) for i in range(6) for j in range(i+1,6)]
def rep(v):return v if v.bit_count()<=2 else v^mask
def act(g,v):return rep(sum(((v>>i)&1)<<g[i] for i in range(6)))
A6=[p for p in permutations(range(6)) if sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))%2==0]
assert len(A6)==360 and len({act(p,3) for p in A6})==15
u=(1,2,0,3,4,5);v=(1,2,0,4,5,3)
assert sum(act(u,w)==w for w in V)==4
assert sum(act(v,w)==w for w in V)==1
print('A6: 15 nonzero vectors in one orbit; order-3 fixed-space sizes 4 and 1 distinguish the outer twist.')
for f in range(2,13):
    q=2**f;weights=[-2**(i+1) for i in range(1,f)]
    h1=sum((1+w)%(q-1)==0 for w in weights)
    h2=sum((1+a+b)%(q-1)==0 for a,b in combinations_with_replacement(weights,2))
    assert h1==1 and h2==(0 if f==2 else 1)
print('Natural SL2(2^f), 2<=f<=12: H1 dimension 1; H2 dimension 0 only for f=2, otherwise 1.')
assert 60*168*5616==56609280
print('All Round 46 checks passed.')
for degree,poly in [(2,0b111),(3,0b1011),(4,0b10011)]:
    q=1<<degree
    def mul(a,b):
        z=0
        while b:
            if b&1:z^=a
            b>>=1;a<<=1
            if a&q:a^=poly
        return z
    inv={0:0}
    for a in range(1,q):inv[a]=next(b for b in range(1,q) if mul(a,b)==1)
    fails=sum(inv[a^b]!=(inv[a]^inv[b]) for a in range(q) for b in range(q))
    assert (fails==0)==(degree==2)
    for a in range(1,q):
        assert [d for d in range(q) if a^mul(mul(a,a),d)==0]==[inv[a]]
    print('F_',q,'inverse nonadditivity pairs',fails)
assert 2*16**2*16*(16**2-1)==2088960
print('Witt lift certificates passed.')
