# Round 34 — Exact recovery of the original biquadratic quotient by full 2-descent

Luis Noguera research project, December 14, 2026. Round33 CI passed (49452949134). Research branch only. We prove an exact rank-one certificate and an explicit point of the fixed-label genus-one curve from Rounds32–33. Combining it with the marked Hurwitz-cover construction and the cusp arithmetic of those rounds, Faltings proves existence of a proper Aut(A6) lift of the ORIGINAL prescribed biquadratic field Q(sqrt3,sqrt41), determinant bit 3 and field bit 41 (old Malle S6/M10 labels 3,123). It also proves existence of a cubic Frobenius witness, not a particular prime or an expanded defining polynomial. The conclusion depends on the geometric and arithmetic arguments of Rounds32–33, which require independent specialist review; the finite arithmetic is checked exactly. No claim to all six labellings, all A6 outer actions, historical priority, or general IGP.

## 1. Reduce to an integral elliptic curve

Use the marked Hurwitz family of Round32 and the constants determined in Round33:
 Q_±(s)=5s²±4s+1,
 lambda=-32s^5/((s-1)^4 Q_+),
 determinant and field-bit Kummer characters 1-t and 5Q_- t(t-lambda).
For desired squareclasses a=3,b=41, put t=1-au² and k=5Q_-/b. The genus-one curve C_s is
 v²=k(1-au²)(1-lambda-au²).
Its degree-two map to E_s is X=k a² u²,Y=k a²uv, with E_s: Y²=X(X-ka)(X-ka(1-lambda)). The map has degree two (recover u by a square root, v=Y/(ka²u)); after choosing an origin on C_s and translating E_s it is an isogeny, by the standard theory of morphisms between elliptic curves.

Choose s=3/8. Then Q_-=13/64, Q_+=205/64, lambda=-62208/128125, k=65/2624, ka=195/2624. The point (u,v)=(0,1573/8200) is rational since k(1-lambda)=(1573/8200)². This point is on the smooth completed twist (not an allowed specialization at t=1). The scaling x=8200² X,y=8200³ Y gives
 E: y²=x(x-R)(x-S), R=4996875, S=7422987.
All computations are exact.

## 2. From squareclass descent to the point

For an elliptic curve with full rational 2-torsion, the Kummer map sends a nontorsion point to the squareclasses of x,x-R,x-S, with product a square. Its kernel is 2E(Q). See Silverman, The Arithmetic of Elliptic Curves, 2nd ed., Chapter X, complete 2-descent. With a rational point x=d1(m/n)² represented in lowest terms, d1 can be taken squarefree with support dividing RS, and similarly d2 support R(R-S), d3 support S(R-S). To see this, a prime at which x has negative valuation has even valuation (since y² has valuation 3v_p(x)); and if v_p(x) is positive odd at a prime not dividing RS the valuation of the cubic is odd, contradiction. Translate the roots for the other coordinates. At real places with R,S>0, d1 positive and d2,d3 of the same sign. The Kummer classes of the roots use the product of the other two differences in the zero position.

The exact local enumeration in experiments/round34.py leaves eight possible global triples:
 (1,1,1), (1,-39,-39), (3,-3,-1), (3,13,39),
 (2665,205,13), (2665,-7995,-3), (7995,-615,-13), (7995,2665,3).
The latter list includes the four torsion images. In particular (1,-39,-39) is a possible nontorsion class. Instead of searching arbitrary rational x, solve just its two conics:
 M²+39U²=4996875,
 V²-U²=62208.
The first already has the integer point (M,U)=(1950,175). Rationally rotate it by parameter h/k0:
 D=h²+39k0²,
 M=(1950(h²-39k0²)-78*175*h*k0)/D,
 U=(175(h²-39k0²)+2*1950*h*k0)/D.
The identity M²+39U²=R holds identically. The only remaining test is that U²+62208 is square. A targeted modular sieve gave (h,k0)=(579,59), and hence
 M=-103077/628, U=224183/628, V=273481/628.
The exact integer identities are
 103077²+39*224183²=4996875*628²,
 39(273481²-224183²)=(7422987-4996875)*628².
Therefore the point
 P=(M²,39 M U V)
 = (10624867929/394384, -246465543841833069/247673152)
 belongs to E(Q). This is a certificate, not an inference from the possible Kummer class alone.

## 3. Rank exactly one, unconditionally for the displayed elliptic curve

The roots are distinct mod 7 and mod 17. Direct finite counts yield #E(F7)=8 and #E(F17)=20, so the rational torsion subgroup has order dividing gcd(8,20)=4, by prime-to-residue-characteristic injection at both primes (neither prime divides the other order). The four 2-torsion points are rational, so these are all the torsion. The point P has nonzero y and hence infinite order.

Here are details of the finite local upper-bound calculation. Only primes dividing 2RS(R-S) need be used to obtain the bound; no hypothesis of sufficient local conditions for rational solvability is made. Enumerate squarefree global triples as in Section2, requiring d1d2d3 a square and correct real signs. There are 512 initial triples. At each odd bad prime p represent a local class by the valuation parity and the Legendre character of the unit (two bits); at p=2 use valuation parity and unit residue mod8 (three bits). These encodings make multiplication bitwise XOR. The exact local Kummer image can be enumerated by subdividing integral x in p-adic residue disks. At depth h, all three classes are fixed if each difference from a root has valuation at most h-k, where k=1 for odd p and k=3 at 2. If just one root remains in the disk and the other two classes are fixed, the class of the remaining difference ranges over all local squareclasses as x approaches that root. Keep only triples with XOR zero. Otherwise subdivide into the p smaller residue disks. Distinct roots guarantee termination: once h exceeds the maximum valuation of their pairwise differences plus k, either all classes are fixed or only a unique root remains. The root itself contributes exactly the same triple dictated by the product of the other differences. For nonintegral x with v_p(x)=-j, j>=k, all three differences have the class of x (principal units are squares at this depth), so their product square forces the trivial triple. For 1<=j<k enumerate all unit residues u mod p^k and compute the classes of p^-j(u-p^j r). Include the point at infinity. This proves exhaustiveness of the algorithm, without a numerical p-adic search cutoff.

Filter the initial triples at p=2,3,5,11,13,41 in that order; the numbers remaining are 128,32,16,16,8,8. Because every actual rational point belongs to these eight classes, the Kummer injection E(Q)/2E(Q) has cardinality at most 8. Mordell-Weil and the rational 2-torsion give 2^(rank+2)<=8. Together with P infinite, rank=1. No BSD conjecture, parity conjecture, Sha finiteness, PARI, Sage or numerical analytic rank is used.

Three other rational-origin fibers with a=3,b=41 are rigorously excluded from this positive-rank approach by the same algorithm:
 s=-14/25: roots R=171016499043,S=15865031523;
 s=-34/5: roots R=9226638904275,S=3569383391187;
 s=67/100: roots R=47594049245523,S=2974233241187283.
In each case only four Kummer classes survive, so rank zero. They are integral scalings of the corresponding E_s (the script recomputes the roots and verifies the rational square scaling). This is a rank-zero proof for these fibers, not for the whole surface.

## 4. Recover a nonbranch point of the actual twisted curve

Translate P by T0=(0,0) on the integral elliptic model. The addition formulas give x'=RS/x and y'=-RS*y/x². After undoing the scale 8200, solve u²=X'/(k a²), v=Y'/(k a²u). The resulting rational point is
 u=75988/7929,
 v=7418484713783/171842045400,
 t=1-3u²=-5753219797/20956347.
Direct substitution proves
 1-t=3u²,
 5 Q_-(3/8) t(t-lambda)=41v².
The parameter is not 0,1,lambda,infinity. Thus the true global squareclasses are precisely 3 and 41, not merely locally equivalent. The point has infinite order on the genus-one curve with the chosen origin, since its image after a torsion translation is P up to torsion. The displayed t is an explicit specialization with the exact prescribed outer field. We have not certified that THIS particular t has full H-group, because we do not have the upper cover equation or its Frobenius data. The following theorem proves full-group specializations exist nonetheless.

## 5. Full Aut(A6) existence over the original prescribed T

Let T=Q(sqrt3,sqrt41). Over T the twist C is isomorphic to the outer intermediate curve of the fixed-s regular marked H-cover. The remaining geometric Galois group is A6. At the moving branch lambda the original inertia has order four with quotient order two, so its residual inertia in A6 has order two. For any proper subgroup U<A6, the transitive coset action on A6/U is faithful by simplicity. This inertia therefore acts nontrivially, so the intermediate quotient cover is ramified. Its smooth completion has genus at least two by Riemann-Hurwitz over the genus-one base. Faltings' theorem over T then gives only finitely many T-points on each of these curves. There are finitely many proper subgroups. Every rational base point for which the specialized group over T is proper lies in the image of T-points on one of these intermediate covers (exclude the finite branch locus). Therefore only finitely many rational base points have a proper group over T. Because C has rank one, it has infinitely many rational points. Almost every one yields full A6 over T, hence full Aut(A6) over Q since the outer quotient is exactly T.

Stronger disjunction: for any fixed finite Galois extension M/Q containing T, the same geometrically ramified intermediate curves still have genus >=2 after base change to M. Faltings over M gives only finitely many rational base points whose group over M is proper. Thus almost every rational point gives an H-field L with L∩M=T. Inductively this produces arbitrarily many mutually linearly disjoint H-fields over the same T, with the same prescribed labels. In particular for any such M we can recover H×_O Gal(M/Q) over the SAME M. This extends the existential result to shared outer actions across independent A6 factors, not to arbitrary outer characters over arbitrary number fields.

By Chebotarev in any full H-extension just proved, an element of order three in A6 occurs as Frobenius at infinitely many unramified rational primes splitting T. Thus the original existence assertion of Rounds30–31 for the cubic witness is proved, conditional only on the established earlier marked Hurwitz family and its arithmetic constants (not BSD or any new conjecture). We have not identified a particular one of those primes or computed a full-group defining polynomial. The explicit t in Section4 need not itself have full group; Faltings is not effective here. The conclusion applies to the labelled determinant=3, field=41 lift (old labels A=3,B=123). It is not a proof for all labellings or for arbitrary prescribed quotient fields.

## 6. Verification and scope

Round33 CI green. The Python certificate checks the exact point, rational parameter, scale, reduction counts, complete finite local squareclass bounds and three rank-zero controls. Lean additions verify integer identities and point-count gcd arithmetic only. No independent formal proof of the geometric Hurwitz/cusp reconstruction or Faltings; these dependencies are stated, and the group-realization conclusion should be independently audited before a priority announcement. Main untouched. Next target: reconstruct the upper cover, identify an explicit full-group parameter and cubic prime, or find analogous rational-origin positive-rank twists for other labelled fields. General inverse Galois remains open.
