# Inverse Galois Problem over Q

Research project by **Luis Noguera** — GCE–PMAM / reduced witness calculus.

Goal: construct finite Galois extensions of Q with prescribed group, and distinguish actual realizations, conditional lifting results and open obligations. The general inverse Galois problem remains open.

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
