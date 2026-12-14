# Formal verification scope

Recovery.lean is an initial mathlib formalization of the abstract group-surjectivity criterion, twisting identity, and the non-split order-two-kernel mechanism. It also contains finite arithmetic checks. It does not formalize existence of valuations, Kummer field extensions, cohomology, ramification, or the inverse Galois problem. Read the exact theorem statements. No sorry or new axioms are intended. Compilation is checked by GitHub Actions; until an actual green run is observed, these are proof attempts.

Run: lake update; lake exe cache get; lake env lean formal/Recovery.lean.
