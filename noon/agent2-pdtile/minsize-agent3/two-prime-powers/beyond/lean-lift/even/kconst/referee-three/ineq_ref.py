"""Referee: the table of section 4 of the text, recomputed from the text's definitions in exact fractions.
Phi(n1, n2) = e + (1/6)(c1 c2 + x1 x2) + (7/6)(max(h1 x2 + x1 c2, c1 x2 + x1 h2) + x1 x2) for even n1, n2,
e = sum over w != 0 of P_n1(w) P_n2(w), c = c_n, h = min(1/4, c), x = xi(n).
usage: ineq_ref.py NMAX"""
import sys
from fractions import Fraction as F
from math import comb, sqrt, pi

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 100
def P(n, w):
    if (n + w) % 2 or abs(w) > n: return F(0)
    return F(comb(n, (n + w) // 2), 2 ** n)
def c(n): return F(comb(n, n // 2), 2 ** n)
def e(n1, n2): return sum(P(n1, w) * P(n2, w) for w in range(-min(n1, n2), min(n1, n2) + 1) if w != 0)
XI = F(309, 8192)
def xi_text(n): return F(0) if n <= 4 else (F(1, 32) if n <= 8 else XI)
def xi_8(n): return F(0) if n <= 4 else (F(1, 32) if n == 6 else XI)          # only 309/8192 from 8 on
def make_xi(t):                                                                # a uniform value t from 8 on
    return lambda n: F(0) if n <= 4 else (F(1, 32) if n == 6 else t)
def Phi(n1, n2, xi, depth=True):
    c1, c2, x1, x2 = c(n1), c(n2), xi(n1), xi(n2)
    h1 = min(F(1, 4), c1) if depth else c1; h2 = min(F(1, 4), c2) if depth else c2
    return e(n1, n2) + F(1, 6) * (c1 * c2 + x1 * x2) + F(7, 6) * (max(h1 * x2 + x1 * c2, c1 * x2 + x1 * h2) + x1 * x2)

# Vandermonde as a check of e
for n1 in range(0, 41, 2):
    for n2 in range(0, 41, 2):
        assert e(n1, n2) == c(n1 + n2) - c(n1) * c(n2)
ev = list(range(0, NMAX + 1, 2))
for name, xi in (("xi of the text (1/32 at 6 and 8, 309/8192 from 10)", xi_text), ("1/32 at 6, 309/8192 from 8", xi_8)):
    vals = sorted(((Phi(a, b, xi), a, b) for i, a in enumerate(ev) for b in ev[i:]), reverse=True)
    viol = [(a, b, str(v)) for v, a, b in vals if v > F(1, 6)]; eq = [(a, b) for v, a, b in vals if v == F(1, 6)]
    print(f"{name}: pairs {len(vals)}, above 1/6: {viol}, equal to 1/6: {eq}")
    print("   largest: " + "; ".join(f"({a},{b}) {v} = {float(v):.6f} room {float(F(1,6)-v):.6f}" for v, a, b in vals[:8]))
    # symmetry of Phi
    assert all(Phi(a, b, xi) == Phi(b, a, xi) for a in ev[:12] for b in ev[:12])
v = sorted(((Phi(a, b, xi_text, depth=False), a, b) for i, a in enumerate(ev) for b in ev[i:]), reverse=True)
print("without the depth (h = c): above 1/6:", [(a, b, str(x), float(x - F(1, 6))) for x, a, b in v if x > F(1, 6)])
# how much of Theorem B the table needs: the largest uniform bound t for all even n >= 8 that keeps Phi <= 1/6
lo, hi = F(309, 8192), F(1, 2)
for _ in range(40):
    mid = (lo + hi) / 2
    ok = all(Phi(a, b, make_xi(mid)) <= F(1, 6) for i, a in enumerate(ev) for b in ev[i:])
    if ok: lo = mid
    else: hi = mid
print(f"the table (n <= {NMAX}) holds with any uniform bound X <= {float(lo):.6f} for even n >= 8 (309/8192 = {float(XI):.6f}; c_8/2 = {float(c(8)/2):.6f})")
# the tail n2 > 100, as the text writes it, with c_102 exact
c102 = c(102); tail = c102 + F(7, 6) * XI * (1 + c102) + F(4, 3) * XI * XI
print(f"tail: c_102 = {float(c102):.6f} (sqrt(2/(102 pi)) = {sqrt(2/(102*pi)):.6f}); c_102 + (7/6) xi (1 + c_102) + (4/3) xi^2 = {float(tail):.6f} < 1/6: {tail < F(1,6)}")
# the numbers of the odd cases, and Lemma 3 by counting
print("7/54 < 1/6:", F(7, 54) < F(1, 6), " c_6 + 1/18 =", c(6) + F(1, 18), " (7/6)(1/3) =", F(7, 18))
for n in range(0, 41):
    p0 = sum(P(n, w) for w in range(-n, n + 1) if w % 3 == 0)
    assert p0 == (1 + 2 * F(-1, 2) ** n) / 3
    if n >= 1: assert p0 <= F(1, 2)
    if n % 2: assert p0 < F(1, 3)
print("Lemma 3 for n <= 40: formula, <= 1/2 for n >= 1, < 1/3 for odd n: holds")
print("Phi(6,6) =", Phi(6, 6, xi_text), " Phi(2,2) =", Phi(2, 2, xi_text), " Phi(0,0) =", Phi(0, 0, xi_text))
