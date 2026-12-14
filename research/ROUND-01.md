# Round 1 — Rigidity and private valuations
Luis Noguera research project, 2026-12-14. Mathematical reconstruction; no priority claim.

## 1. Controls and reduced rigidity witness
For classes C1,C2,C3 in G, take triples (x1,x2,x3) with product 1 and generated subgroup G, modulo simultaneous inner conjugation. One orbit, rational classes, trivial center and rational branch points give a regular G-extension of Q(t) by rational rigidity; Hilbert irreducibility then gives G over Q. These are distinct steps. Use the generating Nielsen class, not merely the orders.

Guralnick–Malle, [Rational rigidity for E8(p)](https://arxiv.org/abs/1207.1464): G2(p), p>3, classes involution (A1+A1~), unipotent A1~, regular unipotent; E8(p), p>5, involution D8, unipotent 4A1, regular unipotent. Generation, rationality, rigidity come from their theorems. Guralnick–Lübeck–Yu, [Rational rigidity for F4(p)](https://arxiv.org/abs/1511.06871): p>3, classes involution A1+C3, mixed element with semisimple centralizer B4 and long-root unipotent part, regular unipotent. For p>30 G2 and E8 share orders (2,p,p) but are not isomorphic: retain the abstract group and actual classes.

Fourth family S_n, n>=3: a=(1 ... n), b=(12), c=(ab)^(-1). Classes (n), (2,1^(n-2)), (n-1,1). The transposition splits the n-cycle into lengths equal to cyclic distance and its complement, so the required type forces adjacent entries. All pairs are conjugate. Adjacent transpositions generate S_n; classes rational, center trivial. Explicit cover t=x^n/(x-1) has branch values 0, infinity, n^n/(n-1)^(n-1). Geometric monodromy S_n; arithmetic embeds into S_n via roots and contains geometric S_n, hence constants Q. Hilbert specialization is separate.

Negative controls: in S4 the tuples (12),(12),(23),(23),(34),(34) and six copies of (12) have identical class lists and product 1, but generate S4 and C2 respectively. In A5, (12)(34),(135), inverse product generate A5 with orders 2,3,5; a 5-cycle squared is in the other A5 class, so rational rigidity with rational branch points cannot be inferred.

## 2. Elementary abelian kernel recovery
Let K/Q be H-Galois, 1 -> A -> E -> H -> 1 exact, A elementary abelian of exponent 2, with conjugation H-action. Let alpha be the quotient map from the absolute Galois group and beta0 a weak solution; W the field fixed by its kernel. Choose nonzero module generators a_i of A and B=F2[H]^r, with equivariant surjection phi(e_(i,h))=h a_i.

Given a finite set S of places and finite extension F containing K, choose distinct odd primes q_i outside S completely split in W and the normal closure F' of F (and K). Choose p_i above q_i in K. By weak approximation choose u_i in K* in the square class of q_i at p_i, square at all other primes above every q_j and at all places over S. Then the valuation of h(u_i) at g(p_j) modulo 2 equals delta_ij delta_gh. This identity matrix proves independence in K*/K*². Kummer gives M=K(sqrt(h(u_i))) with group over K equal to B. The radical monomials with exponents 0 or 1 form a basis, so lifting h by permutation of radicals and its action on K defines a section. Thus Gal(M/Q)=B semidirect H.

Quotient by phi, obtaining a cocycle z with z(st)=z(s)+alpha(s)z(t). The twist beta(s)=z(s)beta0(s) is a homomorphism by the cocycle law and still lifts alpha. At q_i, beta0 is trivial, and exactly one radical has local class q_i: the decomposition and inertia images of beta equal <a_i> (with compatible choices of places). The image projects onto H and contains all a_i and their H-orbits, so contains A and equals E. No subgroup classification is needed.

At S the B-valued cocycle descends to the local image H_v because M/K is locally trivial. B restricted to H_v is a sum of regular modules, so H^1(H_v,B)=0 by Shapiro. Its image in A is a coboundary; local solutions are A-conjugate.

For disjointness use the normal closure F': Gamma_F' is normal in Gamma_Q, lies in ker alpha, and contains chosen inertia subgroups. Its beta-image is a normal subgroup of E inside A, contains each a_i, hence contains their H-orbits and is A. This proves L intersect F'=K and linear disjointness over K (L/K Galois). Iteration gives infinitely many disjoint solutions if A nontrivial. The original round's argument using Gamma_F directly needs this normal-closure correction for nonnormal F.

## 3. Regular version
For regular K/Q(t), take a primitive element a, shifted by a rational function of t if necessary to make every conjugate nonconstant. On the smooth curve over Qbar choose rational c_i avoiding finitely many values: critical values, values at coincidences of different conjugates, poles and the finite exceptional set of points of prior ramification or previous zero fibers. Then each h(a)-c_i has simple zeros, disjoint from those of every other pair (i,h). A private zero yields identity valuations, now even over Qbar. Kummer gives the same B semidirect H, and equality of arithmetic and geometric degrees proves regularity. With a weak solution, choose private zeros away from its ramification; geometric inertia yields every generator of A after twisting. The geometric image projects onto H, so is E and constants remain Q. In split cases the section supplies beta0. Hilbert irreducibility gives specializations.

In particular every finite F2[H]-module A gives regular A semidirect H for H=G2(p), E8(p), F4(p), S_n, and this construction iterates.

## 4. Explicit polynomial operator
Let f be monic irreducible in Z[X], degree n, splitting group H<=S_n. If q odd splits f into distinct linear factors and v_q(f(r))=1, the classes alpha_i-r for roots alpha_i have private valuations at primes above q, by complete splitting and product f(r). The n-dimensional identity certificate gives degree 2^n over the splitting field. The roots of f(X²+r) are +/-sqrt(alpha_i-r), so the group embeds in C2^n semidirect H and has its full order. Thus it is C2 wr H in the given permutation action. Chebotarev supplies q; replace a simple root representative r by r+kq to avoid the unique k modulo q for which f(r+kq)=0 mod q².

Examples:
* f=X³-2, Eisenstein and discriminant -108 give S3. q=31 roots 4,7,20; f(4)=62. X^6+12X^4+48X²+62 has group C2 wr S3 of order 48.
* f=X^4-X-1: irreducible modulo 2, type (1,3) modulo 7, discriminant -283. A 4-cycle and 3-cycle force order divisible by 12; the index-two subgroup A4 has no 4-cycle. Thus S4. q=83 roots 24,69,76,80; f(24)=331751=83*3997. (X²+24)^4-(X²+24)-1 has group C2 wr S4 of order 384.

Negative arithmetic control: C4 -> C2 over Q(i) has no weak solution because complex conjugation has order two and its nontrivial quotient image can only lift to elements of order four.

## 5. Remaining obstruction
For abelian A the weak lift exists iff alpha*e=0 in H²(Gamma_Q,A), where e classifies the extension with its H-action. The theorem eliminates the separate surjectivity requirement, not the obstruction itself. Background: Ikeda's split abelian embedding theorem, François Legrand's work on embedding problems with abelian kernels and local conditions. See Round 2 for the generalization.
