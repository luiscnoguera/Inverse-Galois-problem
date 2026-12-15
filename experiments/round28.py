"""Round 28: exact arithmetic, with published regular group bounds.
M22: König, arXiv:2012.11302v3, Thm 3.1.
HS: Barth-Wenz, arXiv:1611.04314v2, Sections 2-3.
"""
import sympy as s
from math import lcm
x,t=s.symbols('x t')
A=3**3*5**4*11**10
f0=(x*x-7*x+15)**5*(x*x+15*x+180)**5*(x*x+4*x+400)
f1=x**6*(x-4)**4
F=f0-t*f1
assert s.Poly(s.discriminant(F,x)-2**204*3**117*5**60*t**16*(256*t-55*A)**7,t).is_zero
p=27*(x**4-8*x**3-6*x**2+8*x+1)**5*(x**5-5*x**4+50*x**3+70*x*x+25*x+3)**5*(3*x**5-5*x**4-5*x**3+35*x*x+40*x+4)*(9*x**10-30*x**9+55*x**8-200*x**7+210*x**6+924*x**5-890*x**4-360*x**3+1925*x*x-1070*x+291)**5
q=(3*x**5-35*x**4+90*x**3-50*x*x+15*x+9)**2*(9*x**10-120*x**9+10*x**8-1960*x**7-1090*x**6+3304*x**5-760*x**4-920*x**3+145*x*x+80*x+6)**3*(3*x**10-10*x**9-65*x**8+160*x**7-90*x**6-932*x**5-330*x**4+880*x**3+1255*x*x+830*x+27)**6
l=73;r=21
assert s.isprime(l) and 32**2%l==2 and r*r%l==3
f0m=s.Poly(f0,x,modulus=l);f1m=s.Poly(f1,x,modulus=l)
pm=s.Poly(p,x,modulus=l);qm=s.Poly(q,x,modulus=l)
assert pm.degree()==qm.degree()==100 and s.gcd(pm,qm).degree()==0
assert s.gcd(f0m,f1m).degree()==0
T=[A*pow(256,-1,l)*(63+sign*4*r)%l for sign in (1,-1)]
U=[(4+sign*7*r)%l for sign in (1,-1)]
assert T==[41,15] and U==[5,3]
M=[f0m-z*f1m for z in T];H=[pm-(1+z*z)*qm for z in U]
def degrees(f,d):
    assert f.degree()==d and s.gcd(f,f.diff()).degree()==0
    fs=f.factor_list()[1];assert all(e==1 for g,e in fs)
    return tuple(sorted(g.degree() for g,e in fs))
assert [degrees(f,22) for f in M]==[(11,11),(1,7,7,7)]
assert [degrees(f,100) for f in H]==[(1,)+(11,)*9,(5,5)+(15,)*6]
assert all(a%77!=0 for a in [20160,5760,2520,1920,1344,720,660])
assert [a for a in [443520,252000,40320,11520,10752,7920,7680,2880,1200] if a%11==0]==[443520,7920]
for L in (M,H):
    P=L[0]*L[1];assert P.degree()==2*L[0].degree() and s.gcd(P,P.diff()).degree()==0
print('Mod 73 parameters M22',T,'HS',[(1+u*u)%l for u in U])
print('M22 norm degree 44, HS norm degree 200, both separable by reduction mod 73')
assert 4*443520**2==786839961600
assert 4*44352000**2==7868399616000000
assert 4*443520**2*44352000**2==1547792812926723686400000000
assert 1+4**2+3*7**2==164 and 2*4*7==56
print('Round 28 all finite arithmetic checks passed.')
