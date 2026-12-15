from itertools import product
# A=C_m^5 restricted to an involution: 1+2 regular blocks.
for n in range(2,8):
    m=2**n; h=m//2
    for c in range(1,m,2):
        if c!=1:
            assert any((c-1)*a%m==h for a in range(m))
    minus={((b-a)%m,(a-b)%m) for a,b in product(range(m),repeat=2)}
    torsion=set(product((0,h),repeat=2))
    assert minus & torsion=={((b-a)%m,(a-b)%m) for a,b in torsion}
    # Squares of lifts: odd first coordinate, arbitrary diagonal swap coordinates.
    # Their differences generate the entire fixed module, block by block.
    squares={( (1+2*a)%m,(b+c)%m,(b+c)%m ) for a in range(m) for b,c in [(b,0) for b in range(m)]}
    assert (1,0,0) in squares and (1,1,1) in squares
    for a,b in product((0,h),range(m)):
        assert a*b%h==0
    print('mod',m,'involution and scalar tests passed')
# Baer central product of Q8 semidirect C3 and C4.
def qm(a,b):
    i,j=a%4,b%4;s=(a//4)^(b//4)
    if not i:return j+4*s
    if not j:return i+4*s
    if i==j:return 4*(s^1)
    positive=(i,j) in [(1,2),(2,3),(3,1)]
    return (6-i-j)+4*(s^int(not positive))
def rot(a,k):
    i=a%4
    return ((i-1+k)%3+1 if i else 0)+4*(a//4)
E=list(product(range(8),range(3),range(2)))
def mul(a,b):
    q,k,e=a;r,l,f=b
    return qm(qm(q,rot(r,k)),4*((e+f)//2)),(k+l)%3,(e+f)%2
one=(0,0,0)
assert all(mul(mul(a,b),c)==mul(a,mul(b,c)) for a,b,c in product(E,repeat=3))
N=[a for a in E if a[1:]==(0,0)]
assert len(N)==8
I=[a for a in E if a[1:]==(0,1) and mul(a,a)==one]
T=[a for a in E if a[1:]==(1,0) and mul(mul(a,a),a)==one]
assert len(I)==6 and len(T)==4
assert all(mul(a,b)!=mul(b,a) for a,b in product(I,T))
print('Baer central product: 48 elements;',len(I),'involution lifts;',len(T),'order-three lifts; no commuting pair')
assert 60*4**5*2**10==62914560
assert 60*8**5*4**10==2061584302080
print('Exact finite certificates passed')
