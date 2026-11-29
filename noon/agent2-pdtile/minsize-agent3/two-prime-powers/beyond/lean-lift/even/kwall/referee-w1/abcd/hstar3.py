"""Sensitivity of 'h*(n) = c_(n-2)/2' to the bounds bb(r), even 10 <= r <= 30 (Theorem 6's xbar* multiplied by t)."""
from fractions import Fraction as Fr
from math import comb
exec(open('hstar2.py').read().split("for variant in")[0])
def hs(n, f): return max(min(f(n - r) * c(r) for r in (n - r1 - r2, r1, r2)) for r2 in range(0, n // 3 + 1) for r1 in range(max(r2, 1), (n - r2) // 2 + 1))
d = [n for n in range(4, 102, 2) if hs(n, lambda r: bb(r, 'texts-only')) != c(n - 2) / 2]
print("texts-only bounds: even n in 4..100 with h* != c_(n-2)/2:", d)
for t in (Fr(1), Fr(11, 10), Fr(5, 4), Fr(3, 2), Fr(7, 4), Fr(2)):
    def f(r, t=t):
        if r in small: return small[r]
        if r % 2: return Fr(1, 4)
        if r in xbar: return min(c(r) + t * xbar[r], Fr(47, 128))
        return Fr(47, 128)
    d = [n for n in range(4, 48, 2) if hs(n, f) != c(n - 2) / 2]
    print('xbar*(r) times %s for even r in 10..30: even n in 4..46 with h* != c_(n-2)/2: %s' % (t, d))
