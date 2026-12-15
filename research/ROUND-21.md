# Round 21 — Exact local depth, odd local-global equality and test fields

Luis Noguera research project, 14 December 2026. Research branch only. Round 20 audit passed (49424128485). We retain the abelian exponent-depth invariant d_p of Round 20; no claim about arbitrary nonabelian kernel depth or the general inverse Galois problem. Classical inputs: local Tate duality, Poitou–Tate, Shapiro, restriction-corestriction, local class field theory, Chebotarev.

## 1. A single coefficient module detects all local obstructions

Let L/k be a finite Galois extension of nonarchimedean local fields of characteristic zero, D its group, m=p^n. Use the same definition of R_(p,n) as Round 20, over k, equivalently the vanishing of every inflation H²(D,M)->H²(k,M) for finite D-modules M of exponent dividing m. The equivalence holds over a local field too: take a minimal supplement of the abelian kernel to reduce weak lifting to a Frattini problem, and weak lifts of Frattini extensions are automatically proper.

Theorem: R_(p,n) holds iff the inflation H²(D,A)->H²(k,A) is zero for the single finite D-module A=mu_m(L).

Proof. For any such M, local Tate duality gives a perfect pairing of H²(k,M) with H⁰(k,Hom(M,kbar^*)). Every equivariant character M->kbar^* has image in mu_m(L), since Gamma_L acts trivially on M. It is therefore a D-map chi:M->A. Pairing an inflated class with chi is the Brauer invariant of the pushforward to H²(k,A) and then H²(k,kbar^*). By naturality the pushforward is the inflation of chi_*(alpha). If all inflation for A is zero, every pairing vanishes, so the original inflated class is zero. Necessity is immediate by taking M=A. In fact A=mu_(p^t) for t<=n, and its H² embeds in the Brauer group by Kummer and Hilbert 90. If L contains no primitive p-th root, all local p-primary abelian problems lift for every exponent. This theorem is also applicable when the residue characteristic equals p. No finite approximation of local duality is used.

References: J. S. Milne, Arithmetic Duality Theorems, Chapter I, local duality; Serre, Local Fields, local reciprocity and the tame quotient.

## 2. Exact tame formula

For local L/k, let P be a Sylow p-subgroup of D, k'=L^P, I_P=I(L/k'), and q'=size of the residue field of k'. Shapiro and restriction-corestriction as in Round 20 imply d_p(L/k)=d_p(L/k') even locally. If the residue characteristic l differs from p, then
- if I_P=1, depth is infinity;
- if P is cyclic and I_P nontrivial, depth is v_p(q'-1)-v_p(|I_P|);
- if P is not cyclic, depth is zero.

Proof: L/k' is a p-extension and is tame. If inertia is trivial then the quotient is unramified and one can lift the free procyclic Frobenius into any finite extension of the quotient. For cyclic P=C_(p^b), every p-Frattini extension is a finite p-group of generator rank one, hence cyclic. The lift of an inertia generator with order p^a in P has order p^(a+n) in C_(p^(b+n)). The tame relation requires p^(a+n) | q'-1. Conversely choose any lifts of inertia and Frobenius into that cyclic group. The divisibility gives the tame relation, and the inertia has order prime to l so these assignments define a continuous map from the tame local Galois group, killing wild inertia. It is surjective by Frattini. Thus the bound is sharp for every allowed exponent. This uses the residue size of k', NOT that of L. The earlier upper bound of Round 20 used the latter and can be strictly weaker.

For noncyclic P, the tame generators (inertia and Frobenius) show P needs exactly two generators. Inertia is nontrivial, and q'=1 mod p because conjugation by a p-element acts on the cyclic inertia by a p-power order automorphism, hence acts trivially modulo p. Thus mu_p is contained in k'. By local class field theory H¹(k',F_p) has dimension two (uniformizer and residue units). The injective inflation H¹(P,F_p)->H¹(k',F_p) is an isomorphism. Local Tate duality, identifying F_p with mu_p, supplies classes with nonzero cup pairing. Both originate from P, so inflation of their cup in H²(P,F_p) is nonzero. Therefore even the first elementary universal layer fails. No choice of a large tame congruence can repair a noncyclic decomposition p-Sylow.

The formula applies even when the original L/k has some wild l-ramification, because its p-Sylow subextension L/k' is tame. At real places depth is zero for p=2 if the quotient is C2 (the C4->C2 problem), and infinity otherwise; complex places are trivial.

## 3. Exact cyclic Sylow formula at wild primes as well

Continue with the local Sylow reduction, but allow any residue characteristic. Suppose P=C_(p^b) is cyclic, b>=1, and let chi:k'^*->C_(p^b) be the surjective character corresponding to L/k' by local reciprocity. Write mu_(p^infinity)(k')=C_(p^t), and |chi(mu_(p^infinity)(k'))|=p^a. Then depth is infinity if a=0, and t-a if a>0.

Proof: the pro-p completion of k'^* is a product of finitely many free Z_p factors with cyclic torsion C_(p^t). (In residue characteristic different from p, the free rank is one; at residue characteristic p it is 1+[k':Q_p].) To lift chi to C_(p^(b+n)), lift its values on each free generator arbitrarily. On the torsion generator, if its original image is trivial choose the trivial lift; otherwise any lift has order p^(a+n). It therefore exists iff a+n<=t. All the resulting characters are surjective by Frattini. Conversely any cyclic Frattini lift must satisfy this torsion constraint. The noncyclic wild case is not claimed solved; section 1 still reduces it to a single finite coefficient-module inflation.

Example: Q_2(sqrt2)/Q_2 and Q_2(i)/Q_2 are ramified quadratic extensions. The base has 2-primary roots of unity {1,-1}. In the first, -1 is a norm (1+sqrt2 has norm -1); the reciprocity character kills that torsion, so d_2=infinity. In the second, -1 is not a norm, as x²+y²=-1 has no Q_2 solution. If x,y are integral, reduce mod4; otherwise clear the smallest negative valuation and reduce mod4 to contradict primitivity. Therefore d_2=0. These are exact local profiles for the same abstract group and the same inertia order. This illustrates why the roots-of-unity character, not merely ramification indices, matters at a wild prime.

## 4. Odd-characteristic global depth equals the minimum local depth

Theorem. Let K/F be a Galois number field extension and p odd. If mu_p is not contained in K, then
d_p(K/F)=inf_v d_p(K_w/F_v).
Here local depths are defined by the same abelian exponent convention. If p does not divide the quotient order, both sides are infinity.

Proof of necessity: the Shapiro reduction of Round 20 applies to every subgroup J, not just Sylow. Choose J=D_w<=G. If R_(p,n) holds over F it holds over K^J for K/K^J. At the chosen place the completion of K^J equals F_v, because D_w is precisely the decomposition group, and every finite J-module extension class can be localized there. Hence all local inflation maps vanish.

For sufficiency, fix any finite G-module M of exponent dividing p^n, with V=M^D. Write K'=K(mu_(p^n)), J=Gal(K'/F). It trivializes V. Since mu_p is not contained in K, the subgroup Gal(K'/K) contains an element c whose cyclotomic scalar lambda is not 1 modulo p. This subgroup is central in J, which embeds in Gal(K/F) times the abelian group Gal(F(mu_(p^n))/F). On V the endomorphism c-1=lambda-1 is invertible even for mixed exponents dividing p^n. For any crossed homomorphism z:J->V, comparison of z(cg) and z(gc) gives (c-1)z(g)=(g-1)z(c). Thus z is the coboundary of (c-1)^(-1)z(c), and H¹(J,V)=0.

Every locally trivial class in H¹(F,V) restricts to a locally trivial homomorphism Gamma_K'->V, which is zero by Chebotarev. Inflation-restriction then puts it in H¹(J,V)=0. Poitou–Tate duality therefore gives Sha²(F,M)=0. If all local depth conditions hold, every inflated class H²(G,M)->H²(F,M) has zero local restrictions and is zero globally. This proves equality for each n and hence for the depth.

This generalizes the odd elementary case of Round 12 to all finite abelian p-primary exponents, with exact necessity as well as sufficiency. It does not apply to p=2 (lambda-1 cannot be invertible). For odd p it applies in particular to totally real K. Only finitely many ramified places need checking; unramified places have infinite depth by the Frobenius lifting argument. When K is unramified at places above p, or more generally each local p-condition there is known, the tame formula gives a complete computation. This concerns abelian kernels, not an unrestricted nonabelian p-kernel local-global criterion.

## 5. Concrete test models

### A. The same group C3²: tame congruences alone are insufficient

Let C(q) be the unique cyclic cubic subfield of Q(zeta_q) for a prime q=1 mod3. For distinct q,r these cubic fields are disjoint by ramification, and K=C(q)C(r) has group C3² and is totally real. At q, the other factor is unramified, split iff q^((r-1)/3)=1 mod r. If not split, D_q=C3² and the depth there is zero by section 2. If split, D_q=I_q=C3 and depth v_3(q-1)-1. Analogous statements hold at r. No other finite primes ramify. Since K is real the global odd equality applies.

Negative example q=19,r=37: 19^12=10 mod37, whereas 37^6=1 mod19. Hence D_19=C3² and exact global d_3=0. The older upper bound (using the residue size of K) is min(v_3(19^3-1)-1,v_3(37-1)-1)=1, which does not detect the failure.
Positive example q=19,r=487: both cross-power residues are 1, and v_3(18)=2, v_3(486)=5. Exact global depth is min(1,4)=1. The old bound also gives 1. Thus identical old bounds do not imply identical recoverability.

A separate cyclic local counterexample to using the upper residue size: take the quotient C9 of C(13) x C9(19), where C9(19) denotes the degree-nine cyclotomic subfield, by (a,b)->3a+b. At 13 the inertia is C3 and the local decomposition C9, since 13 has order 9 modulo the sign subgroup of (Z/19)^*. The residue degree is three. The old local bound gives v_3(13^3-1)-1=1, whereas the exact depth is v_3(13-1)-1=0.

### B. A single non-soluble group with arbitrary finite odd recovery depth

Fix the totally real A5-field K0 of Round 18 (q0=13613, inertia C2). For every odd prime p and k>=0 there exists a field K of group A5 x C_p with d_p(K/Q)=k.

Proof: choose a rational prime q != p,q0 completely split in K0 with v_p(q-1)=k+1, by Chebotarev in K0 Q(zeta_(p^(k+2))). The specified Frobenius is compatible because A5 is perfect and K0 is disjoint from every abelian extension. Let C_p(q) be the unique degree-p subfield of Q(zeta_q) and put K=K0 C_p(q). It is totally real and its group is the direct product by disjointness. At q the local quotient is C_p with inertia C_p, so exact local depth is k. At q0 inertia has order two, so p-inertia is trivial and local depth infinity even if the unramified cubic/odd factor does not split. At every other prime the quotient is unramified; infinity is trivial. Section 4 gives d_p=k. This shows that the abstract non-soluble group cannot bound recovery depth over all its realizations.

Concrete verified primes for p=3 and depths 0,1,2,3 respectively: 4129,631,16633,35317. The experiment checks primality, exact valuations and five distinct roots modulo each q of X^5-23X³+55X²-33X-1. These are four actual non-soluble Galois fields of identical abstract group A5 x C3 with exactly distinct depths, not numerical extrapolation. No upper extension polynomials computed.

### C. Other published A5 fields remove every local binary barrier

Doud–Moore, Even Icosahedral Galois Representations of Prime Conductor, JNT 118 (2006), pp.62–70, Table 1 and text immediately following it, https://mathdept.byu.edu/~doud/Papers/Icosahedral.pdf (manuscript p.9), identify two totally real A5 fields:
q=1951, f=X^5-X^4-780X³-1795X²+3106X+344, sole finite ramification q with inertia C5;
q=10267, f=X^5-25X³-7X²+116X-45, sole finite ramification q with inertia C3.
The local decomposition group at q equals its inertia: tame Frobenius centralizes it because q=1 mod the respective inertia order, and the centralizer of the corresponding 5-cycle or 3-cycle in A5 is that cyclic subgroup. All other places are unramified or real trivial.

Hence every local binary depth is infinity for both fields, unlike the q=13613 example with exact global binary depth one. For 1951, d_5= v_5(1950)-1=1 and d_p=infinity for every other odd p. For 10267, d_3=v_3(10266)-1=0 and d_p=infinity for every other odd p. These are exact global odd profiles by section 4. The q=13613 field has all odd depths infinity and binary depth one.

Important limitation: the new fields eliminate the LOCAL binary obstruction, not the global one. The actual binary depth of either new field, including whether it reaches two, has not been established. At first level their locally cyclic groups satisfy the norm-only criterion of Rounds 18–19, but a global norm -1 has not been found in either. At higher binary levels even the relation criterion after cyclotomic base change needs descent. The original plan to construct a new A5 field of global binary depth at least two is therefore not yet fulfilled.

Independent finite arithmetic checks verify five real roots, square polynomial discriminants, and Frobenius 5- and 3-cycles. Thus the abstract group is A5 by simplicity and the index argument of Round 15. The polynomial discriminants include square index factors: (2*7*71*137)^2*1951^4 and 24²*10267², respectively. We use the published FIELD discriminants and inertia data; they cannot be inferred merely from these polynomial discriminants. An attempted independent SymPy round_two maximal-order computation returned invalid output for the first and raised ClosureFailure for the second, so it is not used as a certificate. This is explicitly a dependence on the published classification of the fields.

## 6. Scope and next step

The invariant now has a single-module local detector at all finite places, a complete tame formula including noncyclic local p-Sylows, a cyclic formula even at wild primes, and an exact global local-to-global rule for all odd abelian exponents when mu_p is absent. It is tested on distinct explicit realizations of one non-soluble group and on distinct A5 ramification profiles. These are mathematical proofs using cited classical theorems; finite tests verify arithmetic examples only.

For the binary branch the natural next problem is the actual global norm and then higher exponent obstructions on q=1951 or q=10267, not repeated lifting of the locally blocked q=13613 field. A2 still lacks explicit relation factors a,b for the original field, and general binary selection and arbitrary simple interpolation remain open. No new complete ID in the 19-obligation list and no general IGP claim. Main unchanged. Lean addition checks residue arithmetic only. Python checks executed successfully locally before this commit.

Sources for local multiplicative group: Neukirch, Algebraic Number Theory, chapter V, and Milne, Class Field Theory, chapter III. Global duality: Milne, Arithmetic Duality Theorems, chapter I, Theorem 4.10; the central scalar proof is given in full above. The exact A5 field data are credited to Doud–Moore.
