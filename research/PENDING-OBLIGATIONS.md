# Pending obligations — updated after Round 18

This is a dependency register, not a percentage of a proof. Earlier 19 objectives are retained.

| ID | Status | Exact scope / remaining task |
|---|---|---|
| A1 | PROVED | Universal elementary binary A5 Frattini lift over the fixed q=13613 field; existence, exact group 1920. Round 18 sections 1–3, 5. |
| A2 | PARTIAL | Explicit c=A/B with norm -1 certified by rational intervals; relation factors a,b exist, not computed. |
| A3 | OPEN GENERAL | Norm-only criterion for locally cyclic fields with cyclic-generated H3; full first-layer selection for this A5. Arbitrary quotient selection not proved. |
| A4 | OPEN GENERAL | Odd kernels over compatible quotients, Round 16; no universal selection. |
| A5 | PARTIAL | Actual A5 universal binary obstruction zero, even though Sha² is nonzero. General binary case open. |
| A6 | PARTIAL | Odd-over-elementary-binary mixed kernels over fixed A5, all finite odd-depth lifts. Arbitrary binary depth open. |
| A7 | OPEN | Cannot exclude all abelian Frattini minimal counterexamples. |
| B1 | PARTIAL | Twisted A5^r interpolation from published retract-rationality theorem; arbitrary S open. |
| B2 | PARTIAL | Full local weak-lift interpolation for A5^r and previously covered families under their conditions. Arbitrary outer actions on arbitrary simples open. |
| B3 | PARTIAL | Independent A5 lifts preserving extra fields and earlier regular families. No general infinitude theorem. |
| B4 | PARTIAL | Br trivial for simple products (Round 16), retract rationality for A5^r by Boughattas–Neftin. No general approximation theorem. |
| B5 | PARTIAL | Arbitrary A5^r over every realized quotient; other covered families as recorded; arbitrary S not proved. |
| B6 | OPEN | Arbitrary simple minimal normal kernels not eliminated. |
| C1 | OPEN | Universal recovery theorem not established. |
| C2 | OPEN | General fusion lemma equivalent to IGP, not proved. |
| C3 | OPEN | No contradiction to every possible minimal counterexample. |
| C4 | IN PROGRESS | New arguments and finite certificates reviewed internally; external independent review still required. |
| C5 | PARTIAL | Lean algebraic identities only, not global class-field theory or full Galois proofs. |
| C6 | IN PROGRESS | Research notes maintained; no complete general proof manuscript. |

Immediate concrete next task: compute relation factors a,b for the explicit c and an explicit degree-1920 upper field; then investigate whether the chosen upper field permits the next binary Frattini layer. Keep general binary selection and arbitrary simple interpolation clearly marked open.

## Round 19 update
A3/A6: exact equivalence of all finite p-Frattini problems under a normal prime-to-p quotient kernel; the first elementary binary lift of every odd-order enlargement of the fixed A5 field is now solved, preserving the prescribed enlargement. This includes all G_n=SL2(Z/5^n)/±I, without solving arbitrary binary depth. A3/A5: norm-only criterion extended to cyclic, elementary abelian and dihedral Sylow 2-subgroups with cyclic local Sylow 2-subgroups; S5 norm -1 itself still unverified. B3/B5: conditional fusion of mutually disjoint norm-compatible A5 fields with locally cyclic compositum. A2 still lacks explicit a,b. No additional complete ID or general IGP proof. See ROUND-19.md.

## Round 20 update
A3/A6: define exact abelian exponent-depth d_p; prove Sylow compression by Shapiro and prime-to-p restriction, and general local capacity bound. For the fixed A5 field, d_2=1 EXACTLY; no choice of its first universal elementary binary upper field extends to the next universal elementary cover. Explicit obstruction model B_8 order 61440; B_4 order 1920 admits weak/proper lifts but is not asserted universal. This rules out blind higher iteration on this field; change base field according to the target depth. For S5 fixed field d_2<=2, lower bound 1 still unproved. B2/B5: centerless outer-action pullback/disjointness theorem across kernels having no common nontrivial quotient. A2 factors a,b remain uncomputed; no general selection or simple interpolation. See ROUND-20.md.

## Round 21 update
A3/A4/A6: exact local detector on the one module mu_(p^n)(K_w), complete tame depth formula (noncyclic Sylow p forces depth zero, cyclic uses base of Sylow subextension residue size), cyclic-Sylow wild formula via torsion reciprocity. For odd p with mu_p absent from K, global depth equals minimum local depth at every abelian exponent, by invertible central cyclotomic scalar and duality. Concrete C3² models differ despite identical old bounds; A5 x C_p admits every prescribed finite depth at odd p, four exact p=3 examples. Published q=1951 and q=10267 A5 fields remove all local binary barriers, but global binary depth at least two NOT proved. Their odd profiles computed exactly, relying on published field ramification (independent maximal-order computation failed; polynomial checks pass). A2 remains incomplete, arbitrary binary selection and arbitrary simple interpolation remain open. See ROUND-21.md.

## Round 22 update
A3/A5/A6: binary stabilization theorem for K/Q unramified at 2, elementary abelian global Sylow2 and cyclic local Sylow2: every abelian exponent obstruction is detected by the first-layer global obstruction plus exact local depth. Proof via isomorphism of Sha^1 of integral twisted dual lattices and mod-2 reduction, using dyadic decomposition and the involution block identity. Explicit trace orthogonal matrices and exact local spin symbols give norm -1 obstruction for Doud–Moore A5 q=1951 (-1,+1), cancellation for q=10267 (-1,-1). Therefore d2=0,1,infinity for q=1951,13613,10267 respectively. All finite abelian binary exponent lifts over the fixed q=10267 field now proved; arbitrary iterated nonabelian binary covers NOT solved. A2 explicit a,b and norm element for the new field not computed. Round21 Python passed, Lean failed recursion limit; local options repaired in Round22, CI pending. General selection and arbitrary simple interpolation remain open. See ROUND-22.md.

## Round 23 update
A6: universal class-two exponent-four binary cover of A5, order 62914560, reduces over the solved abelian exponent-four cover B2 to commutator kernel wedge² M0 of dimension ten. Exact finite H¹(A5,wedge² M0^D)=0, hence Sha² of the commutator layer is zero for any intermediate lift. At odd split primes local lifting iff mod-2 inertia and Frobenius dependent. Poitou–Tate finite-place approximation for all abelian exponents (only unramified corrections allowed at 2 for n>=3), and high exponent avoidance of every fixed finite set of primes. Actual negative global B2-lift with independent inertia/Frobenius at split q=3433. Remaining: one intermediate lift good at ALL places, not achieved; no class-two realization claim. A2 remains incomplete; arbitrary nonabelian depth, general selection and simple interpolation open. Round22 green; local exact Python tests passed; new CI pending. Main untouched. See ROUND-23.md.

## Round 24 update
Attempt at a direct general proof via finite Frobenius witnesses on SL_d/T: sufficient to approximate witnesses generating T/Phi(T) invariably; all such finite good-place tests BM admissible, but general rational approximation NOT proved (standard geometric route). Exact coprime Galois base descent criterion: invariant kernel-conjugacy class of a weak section iff weak section descends, by normalizer and Schur–Zassenhaus. Actual Q8-kernel embedding counterexample over Q with quotient Q(zeta7)^+ Q(sqrt3), weakly split after cubic base change, no lift at 3; 256 finite tame checks. A6 class-two obstruction on A5 B2-lifts is affine quadratic, polarization wedge cup; even corrections vanish over fixed K because square module locally splits and Sha²(C)=0, despite global module nonsplitting (ranks 48/49). Thus the obstruction depends only on the B1-lift among extendible choices. H²(Q,C) is isomorphic to direct sum of local obstructions (dual invariants zero); no scalar reciprocity cancellation can solve selection alone. No class-two field or general IGP proof. Round23 green; Round24 local finite tests passed, CI pending; main untouched. See ROUND-24.md.
