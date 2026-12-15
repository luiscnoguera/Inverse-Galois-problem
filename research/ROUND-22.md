# Round 22 — Binary obstruction stabilization and exact A5 depth profiles

Luis Noguera research project, December 14, 2026. Research branch only. Round 21 Python passed but Lean failed at depth_model_residues (recursion limit, run 49426027193); the local limit is increased in this commit. The following is a proof using classical global duality, class formations, integral involution lattices and an exact spinor norm calculation. It is not a general IGP solution, a claim of priority, or a result about arbitrary nonabelian binary towers.

## 1. Stabilization theorem for the entire abelian exponent scale

Let K/Q be Galois with group G, unramified at 2. Suppose a Sylow 2-subgroup of G is elementary abelian and all local decomposition groups of K/Q have cyclic Sylow 2-subgroups. For d_2 and R_(2,n) use precisely the abelian exponent definitions of Round 20. Then for every n>=1,
  R_(2,n)(K/Q) iff R_(2,1)(K/Q) AND all local R_(2,n)(K_w/Q_v).
Consequently d_2=0 if first-layer recovery fails, and otherwise d_2=inf_v d_2(K_w/Q_v).

Proof of the cohomological input. Let Lambda be any finite-rank integral G-lattice, V_n=Lambda/2^n Lambda tensor mu_(2^n), where this notation means the usual cyclotomic twist of the free module over Z/2^n. The canonical inclusion V_1=V_n[2] induces an isomorphism
  Sha^1(Q,V_1) -> Sha^1(Q,V_n).                                   (S)
For n=1 this is trivial. For n>=2 set C=Gal(Q(mu_(2^n))/Q). Since K is unramified at 2 and the cyclotomic field is totally ramified there, the intersection is Q. Thus the compositum group is J=G x C, which trivializes V_n. Every locally trivial cocycle of Gamma_Q descends to J: restriction to the compositum is a locally trivial homomorphism and is zero by Chebotarev, then use inflation-restriction. Its restriction to every cyclic subgroup of J is a coboundary by Chebotarev at unramified primes. Its restriction to {1} x C is also a coboundary, since the dyadic decomposition group contains this whole subgroup: the local K-field is unramified and the local cyclotomic field totally ramified, so the local group is the direct product.

Subtract one coboundary to arrange z|C=0. Commuting (g,1) and (1,c) shows z(g) lies in V_n^C=V_n[2], since C contains scalar -1 and every scalar in C is odd. Thus z defines a cocycle G->V_1. For any involution g, cyclic triviality on (g,1) and (g,-1) gives
  z(g) in (g-1)V_n cap (g+1)V_n.
The intersection equals (g-1)V_n[2]. Indeed an integral involution lattice over Z_2 decomposes into trivial, sign and two-dimensional swap blocks. For clarity: the plus and minus eigensublattices Lambda_+, Lambda_- of the Z_2-lattice are saturated; their direct sum S has quotient annihilated by 2. The map 2x mod 2S identifies Lambda/S with a subspace of S/2S whose projections to each eigensummand modulo 2 are injective. If one projection vanished, subtract its half in that eigensublattice; the remaining half is in the other saturated eigensublattice. Choose bases in the two summands putting that subspace in paired form, spanned by u_i+v_i modulo 2S. Then (u_i+v_i)/2 and (u_i-v_i)/2 form swap pairs; the unpaired basis vectors have signs + or -. On a trivial or sign block one of the two images is zero. On a swap block their intersection consists of (a,a) with 2a=0 and equals the image of g-1 on 2-torsion. This proves the intersection assertion for any Lambda.

It follows that z:G->V_1 restricts trivially to every involution and hence to every cyclic subgroup (by odd-index restriction-corestriction, since the Sylow 2-subgroups have exponent two). Each local D_v has cyclic Sylow 2 of order <=2, so the restriction to D_v is a coboundary as well. Hence it represents a class in Sha^1(Q,V_1) mapping to the original one. Conversely a class from V_1 that becomes a coboundary in V_n is represented by a cocycle zero on C, so its cobounding vector is C-invariant and belongs to V_1. This proves injectivity and (S). The use of actual dyadic decomposition, not just cyclic detection on the cyclotomic group, is essential.

Apply (S) to the dual of the integral relation lattice of a free presentation F_d->G with kernel R (notation as in Round 20). The coefficient M_n=R/[R,R]R^(2^n) is reduction modulo 2^n of the free integral relation lattice; its Cartier dual is V_n for the dual lattice. Let alpha_n be the obstruction in H²(Q,M_n) of the associated relation extension. Its reduction to M_1 is alpha_1. If local R_(2,n) holds, alpha_n is in Sha²(Q,M_n). The reduction map Sha²(Q,M_n)->Sha²(Q,M_1) is an isomorphism by perfect Poitou–Tate duality and (S). If R_(2,1) holds, alpha_1=0, hence alpha_n=0. Round 20's finite relation-group criterion proves R_(2,n). The reverse implications are necessity of localization and reduction (local necessity uses Shapiro as in Round 21). This proves the theorem.

Classical references: Milne, Arithmetic Duality Theorems, ch. I (Poitou–Tate); Sharifi, Group and Galois Cohomology (Shapiro and restriction-corestriction); the elementary involution lattice decomposition is also explained in A. Aguadé, Integral representations, https://mat.uab.cat/~aguade/articles/Rep.pdf . The preceding proof does not assume that Sha² is zero, just that the first obstruction determines every higher relation obstruction. It does not descend by prime-to-2 cyclotomic restriction (which would be false), nor prove higher arbitrary nonabelian Frattini lifting.

## 2. An independent verification of the norm detector

Let K/Q be a locally cyclic A5 field, and L/Q a realization of its Schur double cover SL2(F5) above K. For x in Q* that is everywhere a local norm, choose a norm idele u in J_K, N(u)=x. Then x is a global norm iff Artin_(L/K)(u)=1.

Here is a direct check of the assertion of Round 18, without assuming the full Shafarevich–Weil evaluation calculation. The exact Tate sequence and local cyclicity identify the knot group (Q* cap N J_K)/N K* with Hhat^(-1)(A5,C_K), which by Tate–Nakayama is H_2(A5,Z)=C2. The Artin map C_K->C2 is invariant under A5 because the kernel of the central cover is central. Its restriction to the kernel of the norm therefore descends to this Tate group. If this restriction were trivial, the Artin character would factor through N:C_K->C_Q: the natural map C_Q->C_K is injective (a rational idele principal in K must have its principal generator fixed by Galois), so this is the same norm kernel as in Tate cohomology. By the global norm limitation theorem, the index of N C_K in C_Q equals the degree of the maximal abelian subextension of K/Q. That degree is one, since A5 is perfect. The factored character would then define a quadratic field over Q whose compositum with K is L, by norm functoriality of class field theory. This contradicts the nonsplit Schur double cover. Thus the character on the order-two knot group is nontrivial and hence detects it exactly. Locally the central extension of a cyclic group is abelian, so the norm-compatible symbol can be computed in the local field by Artin functoriality. This also gives the elementary necessary direction directly by principal-idele reciprocity.

For these locally cyclic A5 fields, Round 18 proves that the augmentation quotient Hhat^(-1)(A5,K*) vanishes using cyclic detection of H_3. Thus R_(2,1) iff -1 is a global norm. All symbols below refer to the norm preimages of -1, not to the Artin symbol of a principal idele of Q in a nonabelian extension.

## 3. Two explicit fields and exact spin constructions

Use the fields of Doud–Moore, Even Icosahedral Galois Representations of Prime Conductor, J. Number Theory 118 (2006), pp. 62–70, Table 1 and p. 69 (author manuscript p.9), https://mathdept.byu.edu/~doud/Papers/Icosahedral.pdf :
 f_1951 = X^5-X^4-780X³-1795X²+3106X+344;
 f_10267 = X^5-25X³-7X²+116X-45.
Their Galois closures have group A5, are totally real, ramify only at the named prime q, and have inertia C5 and C3 respectively. At q, q=1 mod the inertia order, so the Frobenius centralizes inertia and the centralizer in A5 is cyclic of the same order; decomposition equals inertia. All local groups are cyclic. We use the published field ramification (Round 21 independently verified the abstract Galois groups, polynomial discriminants and real roots but did not compute maximal orders successfully). At 2 the unramified degrees are 3 and 2 respectively: the factors of the polynomials modulo 2 include a separable irreducible cubic and quadratic respectively, and the possible element orders in A5 force these degrees even though other factors repeat.

For each field let V be the Vandermonde matrix on the five roots, with columns powers 0 through 4. We construct T=N/D with T^t V^t V T=I. The exact integer matrices (row order powers 0 to 4) are:

q=1951, D=265683278:
 N=[[-240655640,-37649116,-59140504,15843306,30675720],
    [145511132,-7030250,5319991,-5670383,138831274],
    [58758030,-5222936,26483022,-10688460,37740532],
    [59940,-5328,110219,-39449,-16158],
    [-75240,6688,-34277,14145,-48420]].
q=10267, D=123204:
 N=[[43980,20196,81498,56676,89940],
    [11457,-27089,-92565,10722,5361],
    [-24234,-24138,6198,-29196,-14598],
    [-942,-74,7272,-2172,-1086],
    [1287,1409,-1107,1398,699]].

Discovered by integral-lattice enlargement and exact Gram LLL; the certificate only needs the matrices. The script checks the trace Gram via Newton sums. It also computes resultant characteristic polynomials of each of the five column elements sum_i T_(i,j) X^i modulo f: their coefficient denominators have prime factors only in {2,q}. Thus W=VT is integral at odd primes other than q. Choose root ordering with determinant W=+1. As in Round 18, the spinor norm is represented by z=det((I+W)/2) when the determinant is nonzero (Zassenhaus formula), and is independent of the oriented ordering modulo squares. The rational lifts of even permutation matrices form the nonsplit Schur double cover, so K(sqrt z)/Q realizes SL2(F5), is totally real by the positive definite spinor norm, and is unramified outside {2,q} since Spin->SO is finite etale over those odd local integer rings. The computed nonzero local determinants certify that an ordering with det(I+W) nonzero exists. If one local ordering gives zero, an even permutation can be used without changing the spinor norm.

References for spinor norm: O'Meara, Introduction to Quadratic Forms, and Conrad, Reductive Group Schemes, Appendix C.5. This is the same construction as Round 18, with new exact matrices.

## 4. Exact local certificates

All calculations use integer polynomial arithmetic modulo powers of rational primes, not floating-point approximations. In the unramified field at 2 use the quotient ring with polynomial X³+X²+1 for q=1951, and X²+X+1 for q=10267. Enumerate all polynomial roots modulo 2 and lift all candidates to 2^24 and 2^26 respectively. Retain their classes modulo 2^22 and 2^23; there are exactly five such classes, which correspond to the five actual local roots because the published fields are unramified at 2 and the polynomial discriminant bounds the valuations of root differences. At q use the totally ramified cyclic local field described by t^e=q*d, e=5 or 3, with d chosen from the translated polynomial so the residual equation for (root-r)/t is u^e=1. Hensel applies since e is prime to q and all e-th roots of unity occur in F_q. For the two remaining simple roots at q=10267 use ordinary Hensel. All arithmetic is computed modulo q^8. For the orientation test at q use modulo q^7 (not q^5, which would fail to distinguish the signs of det(VN) = +/- D^5); at 2 use the actual lower root precision. This is checked explicitly in the code.

Let Z=det(D I+VN), so z=Z/(2D)^5. The exact data are:
 - 1951, at 2: Z=(9739136,16390592,2448064) modulo 2^24 in basis 1,t,t² for the chosen representatives. Its valuation is 6. The odd part of the norm of z to Q2 is 3 modulo 4, giving (-1,z)=-1 by the Hilbert-symbol projection formula. The preimage of -1 under the local norm can be -1, since the degree is odd.
 - 1951, at q: valuation of Z in the uniformizer t is 19, so v_t(z)=19-25=-6, even. As q=3 mod4, (-1,z)=+1. Again the local degree is odd.
 - 10267, at 2: Z=(42517504,46273536) modulo 2^26, valuation 10. The valuation of z is -5. After removing that power of 2 its unit is congruent to (1,5) in basis 1,t modulo 8; the code checks that its squareclass is -1 times the unramified quadratic class 1+4t. The latter is unramified since t mod2 has trace one and the associated Artin–Schreier residue polynomial is irreducible. Unit squareclasses in the unramified dyadic field can be tested modulo 8 by Hensel. Choose a unit u of norm -1 (norms on units are onto for unramified extensions). The unramified factor has trivial symbol on units, (u,2)=(-1,2)_Q2=+1, and (u,-1)=(-1,-1)_Q2=-1 by projection. Thus the dyadic sign is -1.
 - 10267, at q: v_t(Z)=14, and v_t(z)=14-15=-1 is odd. As q=3 mod4 and local degree is odd, the sign is -1.

All other signs are +1: the spin field is real and unramified at the remaining finite places. The element -1 is everywhere a local norm in K, since at the ramified prime the degree is odd, the other local extensions are unramified and K is totally real. The resulting products are -1 for 1951 and +1 for 10267. The detector of section 2 therefore proves:
  -1 is not a global norm from K_1951;
  -1 is a global norm from K_10267.
The explicit local spin matrices and certificates do not provide an explicit element of norm -1 in the positive case, nor the a_i relation factors; those exist by the argument, but have not been computed.

## 5. Exact global recovery profiles

Each of the new A5 fields has infinite local binary depth at every place by Round 21 (odd inertia or unramified, real trivial). The hypotheses of section 1 hold, and the first-layer norm criterion of Round 18 applies. Hence
  d_2(K_1951/Q)=0,
  d_2(K_10267/Q)=infinity.
Combined with Round 20's exact d_2(K_13613/Q)=1, we have three explicit fields with the same abstract simple group and three completely different global binary depths. The earlier exact odd profiles remain unchanged:
  q=1951: d_5=1, all other odd d_p=infinity;
  q=10267: d_3=0, all other odd d_p=infinity;
  q=13613: all odd d_p=infinity.
In particular K_10267 admits every abelian binary exponent Frattini extension, with no bound on the finite exponent or on the rank of the abelian kernel. This follows by the universal relation-group criterion, not merely by lifting central or irreducible kernels. We do NOT conclude that all iterated arbitrary nonabelian binary covers lift over this field, or that a single infinite nested tower has been constructed. Via the coprime pullback theorem of Round 19, the binary depth is also preserved by every actually realized odd-kernel enlargement of this K. We do not claim that all such odd-kernel enlargements are themselves realizable over this new K: its d_3=0 is a genuine local obstruction.

## 6. Verification and scope

Round 21 arithmetic job passed; Lean failed due maximum recursion depth on depth_model_residues. This commit changes local recursion and heartbeat limits, and adds small finite arithmetic certificates; the new CI must be checked separately. Local Python tests for both new spin certificates and the involution block identity passed. The latter are finite tests only; the stabilization proof is uniform in n and uses classical duality, not computational extrapolation. No formalization of the class-field, Galois or Tate duality theorems in Lean is claimed. We have improved A3/A5/A6 for the class in section 1 and obtained a positive global arbitrary abelian binary exponent example; A2 still lacks explicit relation factors; arbitrary quotient selection, arbitrary nonabelian binary kernels and simple interpolation remain open. Main unchanged.
