# Master roadmap — inverse Galois over Q under Schinzel H
Checkpoint R71. Sole conjectural premise: ordinary Schinzel H over Q. Inherited certificates are research results pending independent audit. Do not count conditional results as unconditional or finite searches as general proofs. The objective is existence of a realization of each finite group, not proper lifting over every fixed quotient field.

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
  - [x] For S5^r, the remaining one-active-factor cross cups vanish on a single selected field under H: R71 proves simultaneous sextic norms (including global, not just local, membership). Together with the other R70 cases this covers every minimal binary layer over that selected quotient.
  - [ ] Other irreducible binary modules; cohomology generators and arithmetic norm or residue tests.
- [ ] F2: finite first-layer selection for every realized quotient G (R50 reduction). R68 assumes a regular realization with a split rational fiber; such a model has not been established for every realized G.
- [ ] F3: closure of a selectable class under iterative lifting, if using that approach. Not an independent requirement if F2 holds for every realized G, since one may reselect a field at each induction step.
- [ ] S1: universal A6 proper lifting remains open. R71 proves proper relative lifts for marked pairs passing a Jones--Roberts conic, including b=2 or 5, and powers when all orbit-stabilizer pairs pass; (41,3) is outside the three conic templates. R71 also closes all A6 powers with arbitrary action over selectable abelian quotients unconditionally, and every single A6 layer on the same selected S5^r-field under H. For r=1, vanishing of the central Pin obstruction forces cyclic decomposition and closes arbitrary permuted A6 powers on the same selected S5 field. Weak criterion credited to Jaswal (R66).
- [ ] S2: remaining linear/symplectic relative ranges. R71 gives unconditional PGL2(p) realization and a marked relative lift at the cyclotomic sign via Serre's explicit curve. General prescribed quadratic characters and regular split-fiber models are not supplied.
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
1. Extend the R71 selection to other modules and compute H^2 for other low-dimensional irreducible S_n/A_n modules, seek coefficient sequences giving norm/connecting-map obstructions like D_n. Do not conflate a permutation module with its nonsplit subquotients.
2. Investigate detection for irreducible dual modules and local lifting via selected inertia, not arbitrary-module Sha vanishing. The finite counterexample above has reducible module.
3. Extend the PGL2(p) modular bypass to other prescribed quadratic characters or use four-point families; verify arithmetic descent, not merely geometric genus.
4. Treat A6 marked pairs outside R71's conics, starting from (41,3), without equating failure of these covers with failure of the embedding problem.
5. Continue original-source GAR and Lie literature audit; retain author credits.

Every new result must identify its exact hypotheses, proof, dependencies, counterexample scope and credit. Keep main unchanged until an audited decision to integrate. No general IGP conclusion at R71.
