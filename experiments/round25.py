from itertools import combinations, product
from math import comb
def vp(a):
    assert a>0
    return (a&-a).bit_length()-1
for n in range(1,19):
    for j in range(2,min(2**n,64)+1):
        assert vp(comb(2**n,j))>=max(0,n-(j-1))
for d in (4,5):
    c=d-1; n=c; pos=list(combinations(range(d),2)); ix={p:k for k,p in enumerate(pos)}
    def mul(a,b):
        z=a^b
        for i,k,j in combinations(range(d),3):
            if (a>>ix[i,k])&1 and (b>>ix[k,j])&1:z^=1<<ix[i,j]
        return z
    def pw(a,k):
        z=0
        while k:
            if k&1:z=mul(z,a)
            a=mul(a,a);k//=2
        return z
    def comm(a,b):return mul(mul(mul(pw(a,2**n-1),pw(b,2**n-1)),a),b)
    def e(i,j):return 1<<ix[i,j]
    z=e(0,1)
    for j in range(1,d-1):z=comm(z,e(j,j+1))
    assert z==e(0,d-1)!=0
    for i in range(1,c+1):
        A=[a for a in range(1<<len(pos)) if all(not(a>>k&1) for k,(u,v) in enumerate(pos) if v-u<i)]
        assert all(pw(a,2**(n-i+1))==0 for a in A)
        assert all(all(not(comm(a,e(k,k+1))>>j&1) for j,(u,v) in enumerate(pos) if v-u<i+1) for a in A for k in range(d-1))
    print('UT',d,'order',1<<len(pos),'class',c,'weighted laws passed')
pairs=list(combinations(range(4),2))
def wedge(a,b):return sum((((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<k for k,(i,j) in enumerate(pairs))
w=(1<<pairs.index((0,1)))|(1<<pairs.index((2,3)))
assert w not in {wedge(a,b) for a,b in product(range(16),repeat=2)}
assert 4**4*2**6==16384 and 4**4*2**5==8192
print('central quotient order 8192: nondecomposable relation')
print('Round 25 finite checks passed')
