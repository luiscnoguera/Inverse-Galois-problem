from math import gcd
from sympy import Poly, symbols
x = symbols("x")
for n in range(5, 51):
    f = Poly(x**n - x - 1, x)
    d = int(f.discriminant())
    assert f.is_irreducible
    assert d % 2 != 0 and d % 3 != 0
    assert gcd(abs(d), n*(n-1)) == 1
    if n in (5, 6, 7, 8, 9, 10, 12, 15, 20):
        print(n, d)
print("46 degrees (5..50) passed irreducibility, discriminant and coprimality checks.")
# Global lifting is established in ROUND-67.md using the cited theorem,
# not by finite polynomial computations.
