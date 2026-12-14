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
