# Round 24 — Attempt at a global proof: invariant descent, a counterexample, and quadratic compression

Luis Noguera research project, 14 December 2026. Research branch only. Round 23 CI passed at cc1ae6f (49429007251). This round explicitly tests a different architecture rather than declaring the inverse Galois problem solved. The proposed global proof has an unresolved rational interpolation step. The descent and quadratic compression results below are unconditional, with the stated hypotheses; no claim of historical priority.

## 1. A direct geometric route encompassing both branches

For any finite target group T, embed T in SL_d over Q (a faithful permutation representation with an extra determinant coordinate suffices). Let X=SL_d/T and Y a smooth proper compactification. The standard nonabelian cohomology sequence and H^1(F,SL_d)=1 identify SL_d(F)-orbits of X(F) with T-torsors over F, i.e. homomorphisms Gamma_F->T up to T-conjugacy. The same holds locally. The torsor class is locally constant on local points.

A finite certificate of surjectivity suffices: take representatives of every conjugacy class of T/Phi(T), and choose one lift of each to T. At distinct auxiliary primes prescribe unramified local torsors whose Frobenius elements are these lifts. Any global point approximating the local prescriptions gives a Galois representation with image J<=T. Its projection meets every conjugacy class of T/Phi(T) and hence is the whole quotient. Indeed a proper subgroup misses a conjugacy class: in the transitive action on its cosets, of degree >1, the average number of fixed points is one and the identity has >1, so some element fixes no point. The Frattini property then gives J=T. One may instead use any invariably generating set of the quotient, often much smaller.

These local witnesses can always be chosen Brauer–Manin admissible. The variety Y is unirational in characteristic zero, hence rationally connected, and Br(Y)/Br(Q) is finite (standard finiteness for smooth proper rationally connected varieties). Spread a finite set of representatives and a proper model over the integers outside a finite set S0, enlarging S0 if necessary. At a finite prime outside S0, all local points extend to integral points of this proper model; every spread-out Brauer class evaluates to zero because Br(Z_q)=0. Constants have constant evaluation. At all other places choose the identity coset x0 in X(Q); replace it only at the auxiliary primes. Thus the finite Frobenius tuple extends to a Brauer–Manin orthogonal adelic point. No vanishing of the whole Brauer group, perfection, or restriction on the simple factors is needed. This is an application of the standard geometric approach to IGP/Grunwald, not a new proof of that approach. Reference: Olivier Wittenberg, Around the inverse Galois problem, sections 3.1–3.3, https://www.math.univ-paris13.fr/~wittenberg/parkcity.pdf .

If the following strictly specified approximation assertion holds, the proof above establishes IGP: for every T, X_T has rational points approximating one such finite system of unramified Frobenius witnesses outside its finite exceptional set. The stronger assertion of weak approximation off a finite set is a known sufficient condition. This is NOT proved here; merely taking the rational quotient SL_d->X or knowing the finite witnesses are Brauer–Manin admissible does not give that approximation. In fact SL_d(Q) maps only to the trivial torsor. This route bypasses separate Frattini and simple-kernel induction but leaves a major global arithmetic problem.

## 2. Exact nonabelian descent across a Galois extension of coprime degree

Let rho:Gamma_F->G be a fixed continuous quotient and E->G a finite embedding problem with kernel N. Let F'/F be finite Galois of degree coprime to |N|, Gamma'=Gamma_F', Delta=Gal(F'/F). A weak solution over F exists iff there is a weak solution over F' whose N-conjugacy class is Delta-invariant.

Proof. Form the pullback profinite extension 1->N->mathcal E->Gamma_F->1. A weak solution over F' is a continuous section on Gamma' and its image S is a closed subgroup meeting N trivially. Delta acts on classes of sections modulo N-conjugation: lift an element gamma to mathcal E, conjugate S (Gamma' is normal), and note that changing the lift conjugates by N. Elements of Gamma' act trivially on the classes because they have a lift in S. Invariance means for each gamma its lift can be corrected by an element of N to normalize S. Thus D=N_mathcal E(S) projects onto Gamma_F. Its kernel is C_N(S), since a kernel element normalizing S preserves the projection of every element of S and hence centralizes S. The finite quotient D/S is an extension of Delta by C_N(S), of coprime orders. Schur–Zassenhaus gives a complement. Its inverse image in D projects bijectively to Gamma_F: it contains S over Gamma', projects onto Delta, and meets N trivially. Compactness makes the inverse a continuous section, solving the problem over F. Conversely a global section restricts to an invariant class. If the solution over F' is proper onto the full preimage of rho(Gamma') in E, then the descended solution is proper because it contains N and surjects G. More generally a weak solution of a Frattini problem is proper. For abelian N, the classes of sections, if nonempty, are an affine torsor under H^1(F',N); averaging under Delta (its order acts invertibly on this finite-exponent group) produces an invariant class. Equivalently use restriction-corestriction in H^2. The nonabelian case has no such averaging law.

This is a concrete invariant for descent of the whole embedding problem, applicable to nonabelian p-groups and centerless simple products as well. It requires the auxiliary extension to be Galois; a general closed point of coprime degree does not suffice. It does not prove that an invariant class can be found for every target.

## 3. Actual arithmetic counterexample to coprime descent without invariance

A known group-theoretic counterexample to naive nonabelian Gaschuetz splitting uses the central product SL2(3)*C4 (see Benjamin Sambale, On the converse of Gaschuetz' complement theorem, https://arxiv.org/abs/2303.00254). We use this group to construct a prescribed arithmetic example over Q, not just an abstract nonsplitting.

Let Q8={+/-1,+/-i,+/-j,+/-k}. Let r generate C3 acting cyclically on i,j,k, and t be a central element of order four with t²=-1 in Q8. Set E=(Q8 semidirect C3)*C4. Then |E|=48 and E/Q8=C3 x C2. An element can be written uniquely as a r^u t^v with a in Q8, u in {0,1,2}, v in {0,1}. The central product relation is the only carry in v.

Take F'=Q(zeta_7)^+ (cyclic cubic) and K=F' Q(sqrt3), which is a totally real C3 x C2 field by coprime degrees. Prescribe K/Q as quotient field for E. Over F' the quotient is C2. Its preimage Q8*C4 has a section: the involution i t maps to the nontrivial element because (it)^2=i²t²=1. This gives a weak solution over F'. A proper solution over F' relative to the preimage is available by the known split nilpotent embedding theorem of Fehm–Legrand, https://arxiv.org/abs/2011.07536 ; only the elementary weak solution is needed for the counterexample.

Over Q no weak solution exists. At 3, the cubic field F' is unramified with Frobenius of order three (3 has order three in (Z/7)^*/{+/-1}), and Q(sqrt3) is ramified quadratic. The local quotient is C3 x C2, with inertia projecting onto C2. Wild inertia maps trivially to any proposed lift: its original quotient is trivial and its image would be a 3-group in Q8. Hence a lift must satisfy the tame relation y x y^-1=x^3 for x in the inertia coset Q8 t and y projecting to a nontrivial element of C3 (arbitrary C2 component).

If x=+/-t it is central of order four, so x^3!=x. If x=+/-i t,+/-j t,+/-k t, it is an involution, and the relation requires y to centralize it. But conjugation by any such y rotates its quaternion axis, up to sign, and cannot centralize it. Thus no tame lift exists, a contradiction. The Python check tests all 8 possible x and 32 possible y, all 256 fail. The six involution section lifts of C2 have exactly three Q8-conjugacy classes; r rotates those three. This is the elementary finite model of the missing descent invariance. The global section classes over F' cannot have an invariant member by section 2. No inference that every Frattini extension fails descent, or that the target abstract group E is not realizable (it is soluble).

Hence a successful global descent strategy cannot assume that solvability after coprime base change descends for nonabelian kernels. The issue persists even over Q, with a totally real quotient, and is already present for a class-two kernel Q8.

## 4. Audit of alternative geometric shortcuts

Lucchini Arteche's preprint arXiv:1806.09666 claims a general Hasse principle for nilpotent stabilizers in its abstract, but the author's arXiv search comment reports a fatal error in Proposition 3.1, concerning restriction-corestriction. It is not used as a theorem. The established Harpaz–Wittenberg result for supersolvable stabilizers requires an outer-Galois-stable cyclic series, not merely a nilpotent abstract group. The general geometric route above therefore remains conditional. Recent work of Linh and Wang (arXiv:2611.39009, November 28, 2026) establishes a zero-cycle existence theorem with the algebraic Brauer obstruction, not a rational-point theorem. A zero-cycle of degree one only supplies a formal combination of closed points and cannot replace the invariant weak lift of section 2. The separate Linh preprint arXiv:2606.09214 constructs locally soluble homogeneous spaces with nilpotency-class-two finite stabilizers for which the algebraic Brauer obstruction is insufficient for rational points. None of these sources supplies the missing general rational approximation assertion.

## 5. A concrete advance on the A5 class-two problem

Continue over the fixed K of Round 22, with the groups E->B_2->B_1 from Round 23. Let P=ker(E->A5) be the free class-two exponent-four group on five generators, A=P/[P,P]=C4^5, M=A/2A, C=[P,P]=wedge² M. Fix a global B_2-lift beta of the A5 quotient; the obstruction omega(beta) belongs to H²(Q,C), with the action through A5. The set of other B_2-lifts modulo A-conjugation is an affine torsor under H^1(Q,A).

### Quadratic formula

Let Delta(u)=omega(beta+u)-omega(beta), for u in H^1(Q,A). Then
 Delta(u+v)=Delta(u)+Delta(v)+ wedge_*(bar v cup bar u)
in H²(Q,C). Bars are reduction modulo two. Proof: choose continuous finite-valued cochain lifts x_g in E of beta(g), and p_g,q_g in P of u(g),v(g). The change in obstruction from multiplying x_g by p_g is the class of p_g (x_g p_h x_g^-1) p_(gh)^-1 in C. For u+v take p_g q_g. Reorder q_g past x_g p_h x_g^-1; their commutator is central in P and equals bar v(g) wedge g bar u(h). The remaining terms are the two individual changes. This proves the displayed identity (sign irrelevant in C of exponent two), and shows the polar form is independent of beta. The formula concerns cohomology classes; changing sections changes cocycles by coboundaries.

### Even corrections are invisible over the given K

The central subgroup P_2=preimage(2A) in P is elementary abelian of dimension 15, and
 0 -> C -> P_2 -> 2A -> 0
is an exact sequence of A5-modules. Inner automorphisms by P act trivially on P_2. In the normal form model of Round 23, a square of a lift of v in M is the canonical quadratic map
 Q(v)=(v, sum_{i<j}v_i v_j e_ij)
in P_2 = M plus C as vector spaces, with Q(v+w)=Q(v)+Q(w)+v wedge w. This formula determines the action on the square-coordinate lifts. An equivariant linear section corresponds to a correction f:M->C satisfying
 f(g e_i) = (wedge² g) f(e_i) + sum_{j<k}(g e_i)_j (g e_i)_k e_jk.
The exact binary linear system for A5 has 50 unknowns, coefficient rank 48 and augmented rank 49, so there is no equivariant section globally at the finite group level.

Nevertheless the module extension splits on every local decomposition group of K. For odd-order cyclic groups use averaging; for an involution, choose a basis of M with fixed and swapped pairs (Jordan blocks in characteristic two). The corresponding square-coordinate lifts transform by the same permutation, hence span an equivariant complement to C. Thus the connecting map H¹(Q,2A)->H²(Q,C) is zero locally at every place of this K. By Round 23, Sha²(Q,C)=0, so that connecting map is identically zero globally.

For a twist u coming from H^1(Q,2A), choose its cochain lifts in P_2. The change in omega is precisely that connecting class (because P_2 is abelian and central in P), which we just proved zero. Therefore
 omega(beta+u)=omega(beta)
for all such even corrections. By the cohomology sequence of 0->2A->A->M->0, any two B_2-lifts with identical reduced B_1-lift up to M-conjugation differ by such a twist. Consequently the obstruction of the first nonabelian class-two extension is a function of the B_1-lift alone, on the subset of B_1-lifts that extend to B_2. This does NOT prove every B_1-lift extends to B_2, nor that one of the extendible lifts has zero obstruction. It means the higher even coordinates cannot repair a bad reduced choice, and can be eliminated from this selection problem.

### Why a single global parity argument cannot finish the selection

Round 23 computed H¹(A5,C^D)=0. The new finite check also computes H^0(A5,C^D)=0 (the differences of the wedge action matrices span C, rank 10). The global Poitou–Tate exact sequence now identifies
 H²(Q,C) -> direct sum_v H²(Q_v,C)
as an isomorphism: kernel is Sha²(Q,C)=0 and the cokernel lies in the dual of H^0(Q,C^D)=0. Thus arbitrary finite tuples of local obstruction classes arise as global H² classes; global duality alone imposes no nontrivial scalar parity relation on them. This does NOT say arbitrary tuples are in the image of the quadratic map of actual lifts. That image is precisely what needs to be analyzed. In particular it is invalid to assume that moving bad primes must eventually cancel their total obstruction by reciprocity.

## 6. Exact status and next target

The direct conditional global proof in section 1 is fully specified, but its single rational approximation implication is not proved. The arithmetic counterexample rules out a proposed general coprime descent shortcut; section 2 proves the correct invariant formulation. For A5, the remaining problem is now to find an extendible B1-lift in the zero locus of the affine quadratic obstruction, not to search independently over all B2-lifts. No realization of the class-two group over the specified K is claimed. Arbitrary simple interpolation and abelian selection for arbitrary quotients remain open. Round 23 green. The finite Python tests below were executed locally; Lean addition only certifies elementary arithmetic, not the descent and global cohomology arguments. Main unchanged.
