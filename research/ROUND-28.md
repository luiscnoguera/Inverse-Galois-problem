# Round 28 — Quadratic outer-action recovery: M22, Higman–Sims and a simultaneous one-prime certificate

Luis Noguera research project, 14 December 2026. Round 27 CI passed (49437755280). Research branch only. The regular almost-simple polynomial constructions are published results of Joachim König and Dominik Barth–Andreas Wenz, respectively. We use those regular group bounds, not a new proof of them. We prove the prescribed-quotient and independence deductions, and certify the explicit specializations. No historical novelty claim, no general IGP solution.

## 1. Affine-square transfer of arbitrary quadratic outer actions

Let S be finite nonabelian simple, Out(S)=C2. Suppose a regular Aut(S)-cover L/Q(t) has fixed field L^S=Q(t)(sqrt(at+b)), with a,b in Q and a nonzero. This is exactly the situation of Round 4's rational fixed-point sign parameter, now written in affine form. For any number field F and any quadratic character given by d in F*/F*², pull back by
 t=(d u²-b)/a.
For d nonsquare, the quadratic quotient over F(u) is F(sqrt d)(u). Over F(sqrt d), the change of variable w=sqrt d*u identifies the resulting simple cover with the base change of the regular S-cover over Q(w). Thus the full arithmetic group over F(u) is Aut(S) and the constants are exactly F(sqrt d); over those constants it is regular of group S. For d square, use the same transformation with d=1 and take the S-cover. In both cases all sufficiently large primes split in the prescribed constant field have access to the entire set of S-conjugacy classes by finite-field Chebotarev, as in Round 27.

Given ANY prescribed G-field K/Q and a finite extension E->G with kernel S^r, decompose the factor permutation action into orbits. For an orbit G/U set F=K^U, let chi:U->C2 be the factor stabilizer's outer character, and let F(sqrt d) be its corresponding subfield of K. Use the above relative regular cover over F. At rational primes split in K, the parameters in the distinct embeddings F->K can be assigned independently using the Chinese remainder theorem in F; exclude finitely many primes of bad reduction, denominators and d. At each such place the relative cover after constant base change has geometric group S, so the finite-field Chebotarev argument applies uniformly at all sufficiently large primes (the finitely many twists have the same geometric genus). Apply Round 27's private Frobenius patterns to these parameters. Transport of places across an orbit can conjugate the class by an automorphism of S; to ensure generation with arbitrary outer action, use a pair of sets of element orders or Aut(S)-invariant class unions that invariably generate S, as in the two examples below. More generally one can instead prescribe every conjugacy class at every coordinate, or use independent variable specialization and Hilbert irreducibility as in Round 4. With the private nonidentity/identity witnesses the resulting coordinate fields are distinct; simplicity and Goursat then give full product S^r. The argument works for any G, no depth or reality condition. By the centerless extension identity Aut(S^r) x_Out(S^r) G, the resulting action is precisely the prescribed outer action (identify the action at each stabilizer with chi, then transport around the orbit). The resulting upper field is Galois over Q because all conjugate parameter fields are included. This proves all such extensions realizable preserving K. If a pair of Aut-invariant invariably generating order sets is available and s is the number of factor orbits, use 1+ceil(log2(s+1)) rational split primes as in Round 27. For a single transitive orbit of size >=2 use one prime with two distinct order witnesses assigned at distinct places. The identity case r=1 requires two primes for this certificate.

For a product of different simple types satisfying this criterion the construction works simultaneously: group automorphisms preserve each isotypical product, and distinct simple types share no nontrivial quotient, so their recovered fields are jointly linearly disjoint over K. The same certificate primes may be reused across different types (take the maximum of their separate bounds), since each independent parameter is chosen separately by CRT. This also combines with permutation-only kernels of Round 27.

## 2. M22: explicit regular input and exact squareclass

König, Covering groups of M22 as regular Galois groups over Q, J. Number Theory 229 (2021), DOI 10.1016/j.jnt.2021.05.005, arXiv:2012.11302v3, Theorem 3.1(a,b), pp.5–6 of preprint, proves that
 f(t,X)=F0(X)-t F1(X),
 F0=(X²-7X+15)^5 (X²+15X+180)^5 (X²+4X+400),
 F1=X^6(X-4)^4
has regular group Aut(M22) over Q(t). Let A=3³ 5⁴ 11¹⁰=437694040141875. The exact polynomial discriminant computed independently is
 disc_X f = 2^204 3^117 5^60 t^16 (256t-55A)^7.
Its squareclass is 3(256t-55A). Since 3A=(3² 5² 11⁵)², substituting
 t=(A/256)(55+d u²)
gives squareclass d. This is König's quadratic parametrization generalized to the prescribed d. Thus every extension by M22^r above any realized G-field is covered, including arbitrary nontrivial coordinate outer actions. ATLAS of finite group representations and GAP Character Table Library (https://www.math.rwth-aachen.de/homes/Thomas.Breuer/ctbllib/ctbltoc/data/M22.html) give |M22|=443520, Out=C2, and maximal subgroup orders 20160,5760,2520,2520,1920,1344,720,660. None is divisible by both 7 and 11. So those two element orders provide automorphism-invariant generating witnesses.

## 3. Higman–Sims: a second family with the same transformation

Barth and Wenz, Explicit polynomials having the Higman-Sims group as Galois group over Q(t), arXiv:1611.04314v2, Sections 2–3, give degree-100 p(X),q(X) with regular Aut(HS) group for p-tq and discriminant squareclass 2(t-1). The factored polynomials are recorded in experiments/round28.py with attribution. They use a rational rigid triple at 0,1,infinity; the geometric and arithmetic groups are Aut(HS). Hence the prescription is
 t=1+d u²/2.
It gives exactly d as the sign squareclass, and Section 1 applies. The ATLAS/GAP tables (https://www.math.rwth-aachen.de/~Thomas.Breuer/ctbllib/ctbltoc/data/HS.html) give |HS|=44352000, Out=C2. The only maximal subgroup types with order divisible by 11 are M22 and M11. Neither contains elements of order 15, since in both groups the only order-five class has centralizer order 5 (ATLAS M22 and M11 conjugacy class tables). Thus 11 and 15 invariably generate by order alone, invariant under all outer automorphisms. Every extension with kernel HS^r is covered over arbitrary G-field.

## 4. An explicit simultaneous four-factor model with one rational certificate prime

Fix K=Q(sqrt2,sqrt3), G=C2², and F=Q(sqrt3). Prescribe the action in which sigma flips sqrt2 and fixes sqrt3 (nontrivial coordinate outer character on each factor), and tau flips sqrt3 and fixes sqrt2 (interchanges the two factors of each type). For M22 choose u=1+sqrt3, d=2. The conjugate parameters are
 t_M,+ = A/256*(63+4 sqrt3), t_M,- = A/256*(63-4 sqrt3).
For HS choose u=4+7 sqrt3, d=2, giving
 t_H,+ = 164+56 sqrt3, t_H,- = 164-56 sqrt3.
Both quadratic quotient fields over F equal K. None of these parameters is a branch point. In both families the published regular upper bound therefore forces the specialized groups over K to be contained in M22 or HS respectively.

At rational prime 73, completely split in K (32²=2 and 21²=3 mod73), take the place where sqrt3=21. Then the M22 parameters reduce to 41,15 and the HS parameters to 26,10. The exact squarefree modular factor degrees are:
 M22 plus: (11,11)
 M22 minus: (1,7,7,7)
 HS plus: (1,11,11,11,11,11,11,11,11,11)
 HS minus: (5,5,15,15,15,15,15,15)
At the conjugate place above 73 with sqrt3=-21, the plus and minus data switch. Thus each M22 field over K contains elements of orders 7 and 11 and each HS field contains orders 11 and 15. By the maximal-subgroup criteria both pairs have full simple groups. The unequal orders at the same place distinguish the two fields of each type; joint disjointness holds by simplicity, and across types by nonisomorphism of the simple groups. Their compositum over K has exact group M22² x HS². It is Galois over Q with the specified action of sigma and tau. The centerless recovery theorem identifies the exact extension over G; in particular its order is
 4*443520²*44352000² = 1547792812926723686400000000.
This is a single rational prime certificate involving different places above 73, not a single local decomposition group that is nonsolvable.

The two explicit norm polynomials can be written without expanding huge coefficients:
 P_M(X)=(256 F0-63 A F1)²-48 A² F1²,
 P_H(X)=(p-164q)²-3*56² q².
Degrees 44 and 200. Modulo 73 their leading coefficients are nonzero, both factors are separable, and the two factors of each polynomial have no common root (the numerator/denominator are coprime and parameters distinct). Thus each norm polynomial is separable over Q. The splitting field of P_M contains F, because a root of a specialized factor recovers its parameter as F0/F1 (denominator cannot vanish, by coprimality). That parameter generates F. The discriminant square root of the corresponding degree-22 polynomial over F then recovers K since the squareclass is 2. Similarly P_H recovers F from p/q and K from its discriminant. Hence the splitting field of P_M P_H is exactly the above compositum. Their roots cannot overlap: the M22 and HS factor fields intersect over K trivially, and neither simple group fixes a root in its transitive faithful permutation action, so none of their roots is in K. Degree 244 and separable. The group order for P_M alone is 786839961600, for P_H alone 7868399616000000. For the degree-200 polynomial we avoid expensive full rational polynomial gcd computations: reduction modulo 73 proves characteristic-zero separability. No complete generic degree-100 discriminant recomputation, use published formula.

## 5. Exact limitation of the quadratic parameter method

The genus-zero condition on the outer quotient alone is not sufficient. If its C2 action on P1 is conjugate to w -> a/w with a nonsquare in F, the twist for a quadratic T=F(sqrt d) asks for a w=x+y sqrt d in T* with sigma(w)=a/w. This is exactly the norm conic x²-d y²=a. Conversely a rational point on the conic gives an F-rational parametrization (a smooth conic with a point is rational) of the twisted outer quotient, and produces the needed relative regular family away from a finite branch set. If a is square, the involution has rational fixed points and can be transformed to w->-w; every quadratic twist works. If a is nonsquare, over a number field choose a finite odd place where a is a nonsquare unit by Chebotarev, and d with valuation one there. In the ramified quadratic extension the norm of a unit has square residue; hence a is not a local norm, so this twist has no point. Example F=Q, a=d=-1 gives x²+y²=-1 with no real solution. This refutes universal descent from rationality alone, not existence of an alternative cover for that group. The affine-square forms for M22 and HS have rational fixed points, and avoid the obstruction entirely.

## 6. Status and verification

The simple branch is now proved for all M22^r and HS^r minimal normal subgroups over prescribed realized quotients, with all outer actions. Together with Round27, also mixtures with M23 (whose outer group is trivial, using the regular input of that round). These are explicit extensions of the earlier Round4 quadratic-outer criterion, not a claim that the criterion itself is new. The two regular group theorems and ATLAS subgroup tables are external inputs. The script verifies the M22 discriminant, finite prime factorization and separability checks and exact orders. Lean verifies arithmetic only. Arbitrary simple relative-regular realization (including higher nontrivial outer groups) and general selection for arbitrary Frattini quotients remain open. The general IGP is not resolved. Main unchanged.
