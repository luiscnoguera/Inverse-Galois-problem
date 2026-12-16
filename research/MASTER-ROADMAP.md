# Master roadmap — inverse Galois over Q under Schinzel H
Checkpoint R73. Sole conjectural premise: ordinary Schinzel H over Q. Inherited certificates are research results pending independent audit. Do not count conditional results as unconditional or finite searches as general proofs. The objective is existence of a realization of each finite group, not proper lifting over every fixed quotient field.

## Universal obligations
- [ ] F1: elementary noncentral Frattini kernels, all primes and irreducible modules.
  - [x] Cyclic Sylow local-global criterion (R66); local existence must still be checked.
  - [x] Odd kernels over the explicit selected S_n fields (R67).
  - [x] Central elementary binary kernels on regular groups with split fiber (R68, H).
  - [x] Permutation modules of ordered-tuple stabilizers in S_n with remaining degree >=4 and direct summands (R69, H via R68).
  - [x] Irreducible fully deleted module D_n for even n>=8: every realization for n divisible by 4, selected Selmer fields for every even n, and simultaneous R68 selection under H (R69).
  - [x] Odd n>=5 natural deleted module: all extensions split (R69).
  - [x] All nontrivial irreducible binary modules of A5 and S5 have H^2=0 (R70); all minimal Frattini layers of one selected S5 field covered under H.
  - [x] For S5^r, binary modules with a Steinberg factor or at least three nontrivial factors split; two active natural factors lift on selected fields under H (R70).
  - [x] DEMONSTRATED (H, R71): all simultaneous degree-six resolvent norms for the exactly-one-active S5^r cross cups. All irreducible elementary Frattini layers for every S5^r are now covered on one selected field per r.
  - [x] DEMONSTRATED (H, R71): all irreducible elementary Frattini layers of S6, including both four-dimensional modules, on one selected field.
  - [ ] PENDING: analogous cross norms for S6^r; the S5 odd-orbit test fails on even cycle type (4,2).
  - [ ] Other irreducible binary modules; cohomology generators and arithmetic norm or residue tests.
- [ ] F2: finite first-layer selection for every realized quotient G (R50 reduction). R68 assumes a regular realization with a split rational fiber; such a model has not been established for every realized G.
- [ ] F3: closure of a selectable class under iterative lifting, if using that approach. Not an independent requirement if F2 holds for every realized G, since one may reselect a field at each induction step.
- [ ] S1: A6 proper lifting for admissible outer actions or a sufficient selectable substitute. Weak criterion credited to Jaswal (R66). R65/66 quadric constants a0,c,D not yet computed. R71 closes the selectable quotient H x C2 with fixed H-field and free factor acting by S6-type or PGL2(9)-type outer involution; no claim for all other admissible maps.
- [ ] S2: remaining linear/symplectic ranges. For PGL2(p), p=+/-1 mod24, three rational branch points now rigorously excluded (R69). R71 closes (7/p)=-1 through Shih's modular construction, including 152 previously excluded primes <=10000; remaining primes and symplectic outer actions outside known ranges still open.
- [ ] S3: remaining Lie types and nonprime fields. Check original GAR/regular-realization literature, with exact hypotheses. No count from abstracts alone.
- [ ] S4: choose compatible quotient realizations for arbitrary simple-kernel extensions, not every fixed field. R64/R65/R66/R67 provide covered subfamilies.
- [ ] U1: least-order counterexample induction under H after these universal obligations, or a different sufficient universal construction.

## Previously covered nonabelian subfamilies
- [x] Alternating A_n except full A6 action (R65, classical Matzat/Brink plus reconstructed proof).
- [x] Sporadic types using Matzat/Pahlings and regular realizations of M24/M23, the latter from 2026 literature (R65, inherited results pending audit).
- [x] PSL3(4) and arbitrary powers under H (R63-64, conditional on finite Hurwitz certificate).
- [x] PSL2(p) for p>=5, p not +/-1 mod24 (R66).
- [x] G2(p), F4(p) for p>=5 and E8(p) for p>=7, published regular realizations (R66).
- [x] Reiter's PSp_(2m)(p) GAR range p>=5, m>=2, gcd(m,p)=1, p not +/-1 mod24 (R67).
- [x] Independent-variable recovery of direct powers and mixed kernels of covered types (R64-65, no blanket theorem for all types).

## R71 additional demonstrated families
- [x] Full prescribed PSL2(p)^r lifting when (7/p)=-1, over all number fields, Shih/Serre modular cover (no H).
- [x] Full prescribed Sp_n(2^f)^r lifting for f>=2, n even >=max(10,2(2^f+1)), a conservative GAL range of Magaard–Strambach–Voelklein and Matzat (no H).
- [x] Zywina's regular orthogonal groups and listed exceptional isomorphisms: all kernels S^r with trivial factor-stabilizer outer action, arbitrary factor permutations (no H). See ROUND-71 section 4.3 for exact ranges. Arbitrary outer actions are NOT included.
- [x] R71 explicitly proves the independent-variable factor induction with its regularity hypothesis; one number-field lift alone is not the hypothesis.

## Parked or disproved routes (reopen only with a new ingredient)
- R56: multiply independent weak lifts. Product kernel does not recover the target simple group.
- R58-59: coprime-degree descent, without additional coincidence. Both independent and coincident conjugate cases occur.
- R60: degree-one zero-cycle automatically gives a rational point in the required torsor neighborhood. Invalid.
- R61-62: higher search heights in three-point A=Aut(PSL3(4)) models for the fixed minimal outer counterexample. Local obstruction at 13 at every height. R63 uses genuinely new four-point models instead.
- R58-59: direct polynomial transformation to Beal counterexample. Mason-Stothers excludes the proposed primitive polynomial identity. No demonstrated arithmetic implication from Beal.
- R66: all prescribed outer maps for A6. Counterexample at real conjugation in the M10 coset. Select admissible quotient realizations instead.
- R67: explicit Selmer fields for every binary kernel. Real obstruction to some elementary extensions.
- R68: apply the constant-coefficient Faddeev proof verbatim to nonconstant modules. No justification. R69 uses coefficient maps and a norm boundary instead.
- R69: assume Sha^2=0 for arbitrary finite binary modules. Explicit order-32 dual module and biquadratic field counterexample. Does not settle the special inflated irreducible-class case.
- R69: PGL2(p), p=+/-1 mod24, three rational branch points. All rational outside classes are involutions; a generating triple would be dihedral.

- R70: universal cyclic detection even for irreducible binary modules fails: H^1(A5,F4^2) has dimension two and restricts trivially to every cyclic subgroup. This does not imply a nonzero inflated Frattini obstruction.

## Next independent tasks
1. Compute H^2 for other low-dimensional irreducible S_n/A_n modules and address S6^r cross cups (R71 parity criterion is insufficient); generalize local-global module-specific tests, seek coefficient sequences giving norm/connecting-map obstructions like D_n. Do not conflate a permutation module with its nonsplit subquotients.
2. Investigate detection for irreducible dual modules and local lifting via selected inertia, not arbitrary-module Sha vanishing. The finite counterexample above has reducible module.
3. Search four-point Nielsen classes for PGL2(p) in excluded range; verify arithmetic descent, not merely geometric genus.
4. Compute R65 quadric constants for A6 or find a different admissible-action family.
5. Continue original-source GAR and Lie literature audit; retain author credits. In particular remaining primes with all of 2,3,7 square, nonprime-field low ranks, and nontrivial stabilizer outer actions not covered by R71.

Every new result must identify its exact hypotheses, proof, dependencies, counterexample scope and credit. Keep main unchanged until an audited decision to integrate. No general IGP conclusion at R71.

## R71 status record (three states)
- DEMONSTRATED: ROUND-71 sections 1–5; written mathematical proofs, with finite exact Python certificates executed for R70 cohomology audit, S5 six-point action, S6 stable-elements H^2, Malle discriminant identities, modular range. Conditional selections use H and R68, not new conjectures. No Lean certificate.
- REFUTED: extending the S5 even-permutation odd-orbit test to all degree-six actions: cycle type (4,2). This refutes that test only, not the S6^r norm assertion. Previously refuted routes remain parked.
- PENDING: universal F1/F2, F3 if restricted-class iteration, S1 beyond the new selected-factor class, uncovered S2/S3/S4, and U1. Exact U1 lemma is in ROUND-71 section 0. No complete conditional proof of IGP.

## R72–R73 status
- DEMONSTRATED: R72 prescribed A6^r lifts with S6-type stabilizer outer actions (classical alternating construction); perfect-product Kunneth elimination.
- DEMONSTRATED: R73 all nontrivial irreducible binary kernels over one selected A5^r field for each r, unconditionally, including the two-active cups. Written proof via regular sign cover, unramified 2-adic fiber, local cup vanishing and Poitou–Tate.
- PENDING: central and odd A5^r kernels on a compatible selected field; S6^r cross norms; all universal obligations. No new Lean or executed finite computation in R72–73. No universal IGP conclusion.
