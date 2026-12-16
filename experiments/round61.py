from itertools import product
from functools import lru_cache
from math import prod,isqrt
from sympy import factorint, primerange, divisors
@lru_cache(None)
def sf(n):
    assert n
    return (-1 if n<0 else 1)*prod(int(p) for p,e in factorint(abs(n)).items() if e%2)
@lru_cache(None)
def support(n): return tuple(int(p) for p in factorint(abs(n)))
def unit(n,p):
    v=0
    while n%p==0: n//=p;v+=1
    return v,n
def hilbert(a,b,p):
    if p==0:return -1 if a<0 and b<0 else 1
    i,u=unit(a,p);j,v=unit(b,p)
    if p==2:
        e=((u-1)//2)*((v-1)//2)+i*((v*v-1)//8)+j*((u*u-1)//8)
        return -1 if e%2 else 1
    e=i*j*((p-1)//2)
    ans=-1 if e%2 else 1
    if j%2 and pow(u%p,(p-1)//2,p)==p-1:ans=-ans
    if i%2 and pow(v%p,(p-1)//2,p)==p-1:ans=-ans
    return ans
@lru_cache(None)
def bad(a,b):
    places=sorted({0,2,*support(a),*support(b)})
    out=tuple(p for p in places if hilbert(a,b,p)==-1)
    assert len(out)%2==0
    return out
D=sorted({prod(a for a,e in zip((-1,2,3,5,7),bits) if e) for bits in product((0,1),repeat=5)})
assert len(D)==32
assert [n for n in divisors(20160) if n<80 and not any(m%n==0 for m in (192,72,60,21))]==[14,28,35,40,42,45,56,63,70]
H=20; primes=list(primerange(11,98)); records=[]; cubics=0
for a in range(-H,H+1):
    for b in range(1,H+1):
        delta=-4*a**3-27*b*b
        if delta==0 or (delta>0 and isqrt(delta)**2==delta): continue
        if any(r**3+a*r+b==0 for u in divisors(b) for r in (u,-u)):continue
        cubics+=1
        q=sf(-3*delta)
        for d in primes:
            if sf(delta)==d:continue
            good=sum(not bad(sf(d*d0),q) for d0 in D)
            records.append((max(abs(a),b),d,a,b,delta,q,good))
print('cubics',cubics,'primes',len(primes),'pairs',len(records))
from collections import Counter
hist=Counter(r[-1] for r in records)
assert (cubics,len(primes),len(records))==(740,21,15529)
assert hist=={0:7877,1:272,2:1459,4:2901,8:2192,16:261,32:567}
print('histogram number of split twist candidates:',sorted(hist.items()))
neg=[r for r in records if r[-1]==0];pos=[r for r in records if r[-1]==32]
assert min(neg)==(1,13,1,1,-31,93,0)
assert min(neg,key=lambda r:(r[1],r[0],r[2],r[3]))==(2,11,-2,2,-76,57,0)
print('minimum H then d:',min(neg));print('minimum d then H:',min(neg,key=lambda r:(r[1],r[0],r[2],r[3])))
print('all-positive example:',min(pos));assert all(r[-2]==1 for r in pos)
for r in [min(neg),min(neg,key=lambda r:(r[1],r[0],r[2],r[3]))]:
    _,d,a,b,delta,q,_=r
    assert all(d in bad(sf(d*d0),q) for d0 in D)
    print('negative',r,'bad at p=d for all?',True)
assert all(bad(sf(11*d0),105) and 11 in bad(sf(11*d0),105) for d0 in D)
