# Research handoff — 2026-12-14

Author/project: Luis Noguera. Use main as source of state; preserve attribution. No claim that the general IGP is solved or that these constructions are new.

## Audit decisions
- Round 1: use normal closure of F in the disjointness argument; Gamma_F alone need not be normal.
- Round 2: for common quotient choose primes 1 modulo 2nm to ensure totally real factors; local cyclic lifts use subextensions of Q_q(zeta_q), not just any cyclic local field.
- Odd-square spin proof: no explicit quadratic radical, only a cohomological existence proof. Review residue inflation, spin tensor lift and the literature independently.
- Formal code tests the algebraic core only. Chebotarev, Hilbert irreducibility, Kummer, rigidity, Jordan, Faddeev, Poitou–Tate, geometric monodromy and spin lifting are not formalized by that code. CI success must be observed for the exact commit before claiming verification.
- Prior tool-specific claims are not evidence of CI. Python checks are reproducible; no GAP/Sage/PARI run claimed here.

## Next targets
1. Give explicit lift for n=9 and verify group and regularity.
2. Generalize one-place residue lemma to even inertia via a precise local criterion and base-change degree; verify the new geometric group by linear disjointness.
3. Seek a family with unsolved controlled realization, not just a known group.
4. Extend Lean formalization from the group lemmas to module Kummer independence, then actual field extensions. Do not use sorry, custom axioms or assumed target conclusions to report full verification.

## Round 3 checkpoint
- Initial Lean audit passed at 72dfc1a, run 49384652722. Logs show only standard Lean axioms (propext, Quot.sound) for the four printed theorems.
- Read ROUND-03.md. The simultaneous compression requires common rational zero and support <=3 rational points (or extra residues killed by residue-field squareclasses). Perfectness may be replaced by disjointness from the auxiliary V4 cover.
- Nonabelian private-branch proof only supplies permutation actions and the specified centerless stabilizer criterion. It does not solve arbitrary outer actions.
- Next: target a concrete open group by using a known almost-simple realization, checking stabilizer outer actions and actual arithmetic descent. Do not count known wreath closure as a new open-case solution.

## Round 4 checkpoint
- Round 3 CI passed (49386216240).
- ROUND-04.md treats arbitrary outer actions for A_n (n!=6) and selected PSL2(p), with the prescribed stabilizer quadratic subfield. Rational fixed points of the involution on the auxiliary quotient are required.
- Explicit order-14400 polynomial and factorization checks. No claim of a previously unknown Galois group.
- Next: identify a regular Aut(S)-cover with a cyclic outer quotient of order >2 and a rational equivariant parameter; or derive an obstruction to the needed parameter. Audit and formalize the private-fiber lemma. Do not assert general IGP closure.

## Round 5 checkpoint
- Round 4 CI passed (49387385945).
- ROUND-05.md: elliptic transfer yields arithmetic realizations, conditional on support <=4, positive rank and one common zero specialization. It is not a regular one-variable theorem. Rank certificate explicit; the example Brauer classes are not identified with a concrete H-cover.
- Counterexample: regular A5 sign-field trinomial, more generally n=5,7 mod 8, has nonzero constant spin obstruction; all rational parameter changes fail. This is a counterexample to the transformation, not IGP.
- Rational twists plus Weil restriction give independent parameters for arbitrary outer actions under a suitable rational quotient and split twist. Odd-order twists split; cyclic cubic formula explicit. No qualifying C3 almost-simple cover independently verified in this round.
- Next: find actual almost-simple cover with rational outer quotient or higher-dimensional rational twisted parameter, and an actual H-cover satisfying the elliptic transfer hypotheses. Do not merely repeat known existence statements. Formal scope still elementary algebra, not arithmetic geometry.

## Round 6 research branch
Read research/ROUND-06.md and experiments/round06.py. Actual LaMacchia spin obstruction, exact residues, elliptic twist of positive rank, explicit determinant-radical tower at b=1, two independent central obstructions on regular PSL2(7) x C2² input and simultaneous arithmetic lift with common quotient. Keep branch separate until review. The spin radical is explicitly computed only at b=1; infinite other parameters are existential. The elliptic H base change is not regular. No claim of new open-case realization. CI verifies finite arithmetic only.

## Round 7 branch
See research/ROUND-07.md. [m] annihilates normalized m-torsion Brauer classes on elliptic curves; [m²] kills normalized degree-two finite-coefficient etale classes on abelian varieties by Hochschild–Serre filtration. Perfect central lifts and weak Hilbert property yield simultaneous arithmetic specializations under explicit hypotheses. New exact LaMacchia b* computed via osculation; group PSL2(7) and independent dihedral quotient certified by arithmetic, spin lift existential at this new b. Even multiplier cannot descend through this specific quartic involution. Known universal bridge: finite Frobenius witnesses on SL_N/G, missing very weak approximation. No IGP proof. Round 6 arithmetic green, Lean recursion error; corrected with modular squaring attempt, audit pending.

## Round 8
One equivalent open target: cyclic-witness fusion on attainable conjugacy-class signatures. See ROUND-08.md for both directions, commuting/inner-action cases and the S3/V4 counterexamples to naive gluing and order-only signatures. Round 7 CI green (49395994938); new Lean lemma proves finite accumulation conditional on fusion, not the arithmetic lemma. Main untouched.

## Round 9
Prime-power fusion is equivalent to IGP by Fein–Kantor–Schacher; normal nilpotent absorption is proven via a split embedding theorem. Actual cubic outer auxiliary cover for PSL2(8) located (Matzat/Mueller); identify exact cubic quotient by a constant twist and a Frobenius test. Explicit specialization t=6376/27 with prescribed Q(zeta_7)^+ and exact group 1512; general arbitrary cyclic cubic and S^r extensions over any realized quotient by independent parameters. See ROUND-09.md and experiment script. No general IGP proof or novelty claim. Round 8 CI green; Round 9 Lean pending.

## Round 10
Malle–Matzat regular Aut(A6) cover with labelled V4 quotient. Exact twisted parameter criterion (a,-5b)=0. Three explicit independent lifts over Q(sqrt(2),sqrt(5)) at t=2,50,1682, fibre product order 186624000; local mod-3 counterexample to universal descent for the labelled Q(sqrt(3),sqrt(5)). Conditional transfer to A6^r with split stabilizer conics. See ROUND-10.md and experiment script. Round 9 CI green; Round 10 CI pending. No general IGP proof. Main untouched.

## Round 11
Compatible selection for every finite abelian H via cyclotomic private primes, all stabilizer conics split, central extensions of bounded exponent and mixed A x N kernels with covered simple factors. Explicit K=Q(sqrt41,sqrt241,sqrt401), three independent A6 lifts and central D8 lift, final group order 746496000. Relabel repairs unlabelled Q(sqrt3,sqrt5); all six labelings fail for Q(sqrt3,sqrt11) in the same family. Recent Jaswal preprint gives weak lifts, not proper ones. Prescribed S3 quotient x³-17x+17 also works for A6^r. Main untouched. No general IGP proof; Lean arithmetic scope only. Round 10 CI green.

## Round 12: Frattini duality
ROUND-12.md proves a sufficient local-global criterion for noncentral elementary abelian odd-p Frattini lifts, using prime-to-p inertia and the cyclotomic scalar on the Cartier dual. Explicit totally real A5 quintic gives a prescribed quotient for SL2(Z/25)/±I of order 7500, existence proof (no upper-field polynomial). On the same field, an irreducible binary module has nonzero Sha^2 via an explicit locally trivial noncoboundary in H^1(SL2(F4),V); yields an existential counterexample to unconditional local-global Frattini lifting (finite quotient may be larger than A5). General finite dual detector in H^1(J,V) identifies remaining arithmetic selection condition. Local exact arithmetic passed; Lean scalar identity only, CI pending. Main untouched; no IGP or novelty claim.

## Round 13: soluble supplements and explicit binary quotient repair
ROUND-13.md: change A5 quotient to Spl(9X^5-27869X+111476), D_3=V4 detects all 2-torsion dual classes factoring through A5. D_2=C2 by explicit Hensel argument. Natural module H^2(A5,V)=0 (finite cochain rank certificate), so enlarge quotient to A5 x C2 with quadratic field Q(sqrt937), nonsplit cross-cup extension of order 1920 over prescribed quotient, existence proof by local vanishing and duality. For every finite simple nonabelian S, choose soluble R<=Aut(S) surjecting Out(S) via minimal supplement; every G with normal S^r has a proper supplement T with soluble coordinate actions. Thus one relative-regular split embedding lemma for S and subgroups R0<=R would eliminate all nonabelian minimal kernels. That lemma is OPEN and includes regular realization of arbitrary S. Wreath induction alone fails to quotient to S. Main untouched. Python local exact checks passed; Lean elementary arithmetic only, CI pending.

## Round 14
Audit both branches. Second Malle Aut(A6) family at (a,t)=(9,-243) realizes Q(sqrt3,sqrt11) (labels 3,33), impossible for all six labels in the original conic family. Joint conic (6,7) locally insoluble even though both separate cyclic descents work; cyclic induction does not follow. Odd Frattini specialization criterion via prime-to-p branch inertia + finitely many local points + disjointness from cyclotomic fields; applies to S_n for all odd p simultaneously. Explicit S5 quotient Spl(X^5-X-1), proper PGL2(Z/25) lift order 15000 (existence, no upper polynomial). Finite simultaneous Frattini cover compression is not a proof of its realizability. New weaker sufficient arithmetic input for arbitrary S: match finite unramified S-Frobenius classes at split places in S semidirect R0 weak lifts; private places give full independent S^r without relative regularity. That input still OPEN. Main untouched. Round 13 green, Round 14 CI pending.

## Round 15
First-layer universal simultaneous Frattini selection proved for A5 and S5: two totally real one-ramified-prime fields, analytic binary cohomology vanishing for nontrivial simple modules, central reciprocity and odd-p cyclotomic duality. Additional semisimple elementary abelian extensions also covered; no higher-layer claim. A6: Malle a=0 gives labelled conic (A,-2B)=0, explicit (3,22) old-family obstruction bypass; a=81/8 gives relative-regular family with constant sqrt2, labels (A,2A), explicit example (3,6). Both admit finite Frobenius interpolation for covered twists; arbitrary S still open. Round 14 green, Round 15 CI pending. Main untouched.

## Round 16
Proposal-review-analysis cycles. Neukirch / Jarden–Ramiharimanana Theorem A eliminates iteration for arbitrary odd-order kernels over compatible totally real 2-power-inertia quotients, with extra finite ramification bounded by Omega(|N|). Fixed A5/S5 fields from round 15: every finite SL2(Z/5^n) (via one fixed real spin field, ramified only possibly at 2 and 13613) and PGL2(Z/5^n) (via fixed S5 field) realized; no nested infinite tower or explicit upper polynomial asserted. Q(sqrt5) admits all first-layer irreducible lifts and a real C4 lift but no C8 lift: exact local counterexample to blind iteration. For all twisted finite simple products, smooth compactifications of SL_d/S_rho have Br=Br(F) by perfection, permutation boundary Picard lattice and Bogomolov multiplier vanishing. Therefore every finite split-prime witness is Brauer–Manin admissible, but the conjectural approximation inference is NOT proved. Arbitrary binary selection and simple interpolation remain open. Round 15 green; round 16 CI pending. Main untouched.

## Round 17
Exact criterion for universal elementary p-Frattini lifting: N(c)=zeta_p and c^p=product s_i(a_i)/a_i (cyclotomic etale algebra K tensor Q(zeta_p), restriction-corestriction); proof via Cayley relation module, tori and Kummer. Explicit V4 field Q(sqrt5,sqrt229) with three elements satisfying criterion, radical upper field group order 128; Q(sqrt2,sqrt5) norm -1 but no local lift, so second relation essential. For A5 universal elementary 2-Frattini (order1920), detector dim1 iff no local V4, and ANY local V4/A4 containing V4 prevents local lifting by Hilbert pairings; hence forcing Sha²=0 cannot work. K_A one-prime field has all local lifts but actual one-bit global obstruction remains undetermined. Perfect quotient with soluble inner-action kernel reduced to fixed universal central lift plus independent solvable field; explicit extraspecial even kernel central products order30720, nonsplit but not Frattini. Minimal IGP counterexample with direct simple factor must be a pure power. General simple interpolation and universal quotient selection remain open. Round16 green; Round17 CI pending; main untouched.

## Round 18
A1 closed: fixed totally real A5 field q=13613 admits its universal first elementary binary Frattini cover (order1920). Locally cyclic + cyclic-generated H3 implies Hhat^-1(G,K*)=0 by Tate–Nakayama, eliminating the relation obstruction. Explicit c=A/B in degree12 subfield, exact rational interval norms A=334, B=-334; full norm c=-1. Independent spin/Artin calculation gives signs -1 at 2 and q, cancelling. Individual a,b and upper polynomial NOT computed. All elementary kernels over this same A5, real properization, and mixed odd-over-elementary-binary kernels covered. Apply Boughattas–Neftin Theorem 6.2 to recover all local weak lifts for arbitrary A5^r twists; private split-prime witnesses ensure properness/disjointness. See ROUND-18.md and PENDING-OBLIGATIONS.md (19 IDs retained). General IGP remains open; no novelty claim. Round17 green, exact local Python certificates passed, new CI pending. Main untouched.

## Round 19
Coprime pullback theorem: if G->H has normal p'-kernel Q, all finite p-Frattini covers of G are exactly pullbacks of those of H, by normal complements and Frattini; prescribed arithmetic solutions equivalent by disjoint degrees. Thus over every odd-order lift L of fixed A5 K, the first universal binary lift is LM with the same degree-32 M from Round18; examples SL2(Z/5^n)/±I with universal binary extension orders 1920*5^(3(n-1)). Nonabelian finite kernel UT5 control. Binary norm-only criterion extended to cyclic/elementary abelian arbitrary rank/dihedral Sylow2 when local Sylow2 cyclic, by H^4 cyclic detection; Q8 counterexample to general detection. S5 first universal norm condition not computed. Conditional fusion for compatible A5 fields with locally cyclic compositum. A2 factors a,b still not computed; arbitrary binary selection and simple interpolation open. Round18 green, exact local Python passed, Round19 CI pending. Main untouched.
