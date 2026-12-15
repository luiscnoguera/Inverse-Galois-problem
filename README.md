# Inverse Galois Problem over Q

Research project by **Luis Noguera** — GCE–PMAM / reduced witness calculus.

Goal: construct finite Galois extensions of Q with prescribed group, and distinguish actual realizations, conditional lifting results and open obligations. The general inverse Galois problem remains open.


## Consolidated results (rounds 1–39)

- [Round 39: ramified obstruction removal and independent simple coordinates](research/ROUND-39.md).

- [Round 38: arithmetic orbit recovery and finite power criterion](research/ROUND-38.md).

- [Round 37: maximal recovery law, etale normal form and fusion defect](research/ROUND-37.md).

- [Round 36: common ramification-recovery theorem and finite abelian residue](research/ROUND-36.md).

- [Full inventory of all 34 preceding rounds, families, explicit cases and limitations](research/RESULTS-INVENTORY.md).
- [Round 35: solvable-kernel properization and Frattini-radical reduction](research/ROUND-35.md).
- [Round 34 exact rank-one certificate and prescribed biquadratic recovery](research/ROUND-34.md), [CI passed](https://github.com/luiscnoguera/Inverse-Galois-problem/actions/runs/49456376746).

These are research proofs and finite certificates, not a full formalization or a claim that the general problem is solved. Recent descent and Hurwitz-geometry inputs require independent review.

## Research (December 14, 2026)

| Result | Status |
|---|---|
| Rational rigidity controls: G2(p), E8(p), F4(p), S_n | Known; reconstructed |
| Private valuations and elementary abelian kernels | Mathematical proof; classical antecedents |
| Arbitrary finite abelian kernels via cyclotomic untwisting | Mathematical proof; weak solution required |
| Regular lifting of split abelian extensions | Mathematical proof; known existence |
| Explicit degree 6 and 8 polynomials with groups C2 wr S3 and C2 wr S4 | Exact group proofs and reproducible arithmetic checks |
| Polynomial family lifting A_n to 2.A_n for odd square n >= 9 | Mathematical proof draft; independent review pending; Mestre's general existence theorem predates it |
| Common abelian quotient for central extensions | Mathematical proof draft; classical Scholz–Reichardt antecedents |
| General inverse Galois problem | Open |

Read [Round 1](research/ROUND-01.md), [Round 2](research/ROUND-02.md), [audit and next obligations](RESEARCH_HANDOFF.md), and [Lean scope](formal/README.md).

No novelty or full formal certification is claimed. The Lean files target the reusable algebraic core, not the external arithmetic geometry theorems.

## Reproduce
- Python: `python -m pip install sympy==1.14.0`, then `python experiments/verify.py`.
- Lean 4 / mathlib: `lake update`, `lake exe cache get`, `lake env lean formal/Recovery.lean`.
- CI: [Actions](../../actions).

## Round 3 — rational transformations and nonabelian kernels

[Full proofs and controls](research/ROUND-03.md): simultaneous central binary obstruction compression with a degree-four rational map; sharp three-fiber parity bound and a four-point residue-field example; explicit trinomial quotient families for spin lifts; private geometric branch sets for permutational nonabelian kernels; centerless stabilizer criterion. Classical antecedents acknowledged; no general IGP or novelty claim.

The initial four Lean lemmas and six finite examples compiled successfully at [72dfc1a, run 49384652722](https://github.com/luiscnoguera/Inverse-Galois-problem/actions/runs/49384652722). New Round 3 Lean statements check the conic identity and numerical parity bound, not the full geometric proofs.

## Round 4 — prescribed outer actions

[Full proof and explicit realization](research/ROUND-04.md): a regular Aut(S)-cover with rational index-two sign parameter and rational fixed points permits recovery of arbitrary outer actions for S^r over a prescribed regular H-extension. Applications: A_n (n>=5, n!=6), PSL2(p) for primes p>=5 with p=3,5 mod 8 or p=5,7 mod 12. Explicit degree-ten rational polynomial with Galois group of order 14400, certified by discriminants and finite-field cycle types. No novelty claim; Brink (2004) is a relevant antecedent. Round 3 CI passed at [a92c840](https://github.com/luiscnoguera/Inverse-Galois-problem/actions/runs/49386216240). Round 4 Lean additions are proof attempts until the new CI passes; they do not formalize the field extensions.

## Round 5 — elliptic arithmetic transfer and a counterexample

[Proofs and limitations](research/ROUND-05.md): simultaneous four-point central binary obstruction transfer using an elliptic curve of positive rank, local Brauer evaluations and Faltings; an explicit family of regular A_n quotients (n=5,7 mod 8) whose nonzero constant spin obstruction survives every rational base change; independent multivariable parameters via rational twists and Weil restriction, with odd-order descent and a cubic parameter certificate. No general IGP proof or counterexample to IGP is claimed. No newly open group realized. Round 4 CI passed at [f035e15](https://github.com/luiscnoguera/Inverse-Galois-problem/actions/runs/49387385945). Round 5 adds four formal lemmas; CI status must be checked.


- [Round 40: prescribed modular simple witnesses and coherent noncentral Frattini towers](research/ROUND-40.md).


- [Round 41: one-factor irreducible Frattini classification and mixed arithmetic obstruction](research/ROUND-41.md).


- [Round 42: inertia suppression and simultaneous defining-characteristic Frattini recovery](research/ROUND-42.md).


- [Round 43: arbitrary finite p-kernels and finite-depth modular reselection](research/ROUND-43.md).


- [Round 44: mixed-prime soluble kernels and alternating/Mathieu recovery](research/ROUND-44.md).


- [Round 45: binary cyclic detection and alternating cyclotomic-anchor families](research/ROUND-45.md).


- [Round 46: eliminate natural-module obstruction and recover binary Witt extensions](research/ROUND-46.md).


- [Round 47: universal binary relation recovery and compatible relative alternating witnesses](research/ROUND-47.md).


- [Round 48: primary fusion and prescribed S3 outer actions on PSL3(4)](research/ROUND-48.md).


- [Round 49: compatible binary and ternary A5 lifting, and outer conic obstruction](research/ROUND-49.md).


- [Round 50: full graph-containing rational rigidity and odd-kernel lifting](research/ROUND-50.md).
