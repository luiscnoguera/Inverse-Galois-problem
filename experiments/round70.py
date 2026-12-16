from itertools import product
# Exact normalized bar complex for U=(F4,+), coefficients V=F4^2 over F2.
M=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
def act(b,v):return (v&3)^M[b][v>>2] | ((v>>2)<<2)
def tor(v):return M[2][v&3] | (M[3][v>>2]<<2)
def frob(v):return M[v&3][v&3] | (M[v>>2][v>>2]<<2)
T={n:list(product((1,2,3),repeat=n)) for n in range(4)}
I={n:{t:i for i,t in enumerate(T[n])} for n in T}
def val(c,t):return (c>>(4*I[len(t)][t]))&15 if all(t) else 0
def d(c,n):
 out=0
 for i,t in enumerate(T[n+1]):
  v=act(t[0],val(c,t[1:]))^val(c,t[:-1])
  for j in range(n):v^=val(c,t[:j]+(t[j]^t[j+1],)+t[j+2:])
  out|=v<<(4*i)
 return out
def op(c,n,base,coef):return sum(coef(val(c,tuple(base(x) for x in t)))<<(4*i) for i,t in enumerate(T[n]))
def torus(c,n):return op(c,n,lambda b:M[2][b],tor)
def field(c,n):return op(c,n,lambda b:M[b][b],frob)
def rankker(cols):
 piv={};ker=[]
 for i,x in enumerate(cols):
  y=1<<i
  while x:
   j=x.bit_length()-1
   if j not in piv:piv[j]=(x,y);break
   a,b=piv[j];x^=a;y^=b
  if not x:ker.append(y)
 return len(piv),ker
def rank(cols):return rankker(cols)[0]
for n in (1,2):
 B=[d(1<<i,n-1) for i in range(4*len(T[n-1]))]
 _,Z=rankker([d(1<<i,n) for i in range(4*len(T[n]))])
 assert all(d(b,n)==0 for b in B)
 for z in Z:
  assert d(torus(z,n),n)==0 and d(field(z,n),n)==0
  assert torus(torus(torus(z,n),n),n)==z
  assert field(field(z,n),n)==z
 Bdim=rank(B);h=len(Z)-Bdim
 invs=[z^torus(z,n)^torus(torus(z,n),n) for z in Z]
 hi=rank(B+invs)-Bdim
 fi=hi-(rank(B+[z^field(z,n) for z in invs])-Bdim)
 print('degree',n,'dim Z',len(Z),'dim B',Bdim,'dim H(U,V)',h,'C3 invariants',hi,'field fixed',fi)
 assert (hi,fi)==((2,1) if n==1 else (0,0))
for b in range(4):assert sorted(a^b for a in range(4))==list(range(4))
print('All normalized bar certificates passed.')
