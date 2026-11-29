"""Constants of role W2, exact.  P_n(w): the probability that n signs add up to w.
c*_n = max_{w != 0} P_n(w);  h_q(n) = sum_{w != 0} P_n(w)^q for even n;  H_5 = max over even n >= 2 of h_5(n)."""
from fractions import Fraction as Fr
from math import comb
def P(n, w): return Fr(comb(n, (n + w) // 2), 2**n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
def cstar(n): return max(P(n, w) for w in range(1, n + 1))
def h(q, n): return sum(P(n, w)**q for w in range(-n, n + 1) if w != 0)
print("c*_n for even n = 2..12:", [str(cstar(n)) for n in range(2, 13, 2)])
assert all(cstar(n) == P(n, 2) for n in range(2, 301, 2)) and all(cstar(n + 2) <= cstar(n) for n in range(2, 300, 2)) and cstar(2) == cstar(4) == Fr(1, 4)
print("checked for even n <= 300: c*_n = P_n(2), not increasing, 1/4 at n = 2, 4")
assert all(cstar(n) <= Fr(1, 2) for n in range(1, 300))
print("checked for all n <= 300: P_n(w) <= 1/2 for w != 0")
vals = {n: h(5, n) for n in range(2, 62, 2)}
print("h_5(n), even n = 2..12:", [f"{n}: {vals[n]} = {float(vals[n]):.7f}" for n in range(2, 13, 2)])
H5 = max(vals.values()); best = [n for n in vals if vals[n] == H5]
print("max over even n <= 60 of h_5(n):", H5, "=", float(H5), "at n =", best)
assert H5 == Fr(1025, 524288) and best == [4]
print("tail: for even n >= 10, h_5(n) <= (c*_n)^4 <= (c*_10)^4 =", cstar(10)**4, "=", float(cstar(10)**4), "<", float(H5), ":", cstar(10)**4 < H5)
assert cstar(10)**4 < H5
for q in (7, 11, 13):
    m = max(h(q, n) for n in range(2, 42, 2)); print(f"q = {q}: max over even n <= 40 of h_q(n) = {m} = {float(m):.3e};  4^-(q-5) H_5 = {float(H5 / 4**(q - 5)):.3e};  ratio {float(m / (H5 / 4**(q - 5))):.6f}")
    assert m <= H5 / 4**(q - 5)
print("weights: 15, one cell: 257/131072 + 1025/524288 =", Fr(257, 131072) + H5, "=", float(Fr(257, 131072) + H5), ";  1/256 =", float(Fr(1, 256)), ";  2 * 257/131072 =", float(Fr(257, 65536)))
print("F 2^-(q-3) 2^-((q-2)(F-2)) for q = 5, F = 2..5:", [str(Fr(F, 2**(5 - 3)) * Fr(1, 2**((5 - 2) * (F - 2)))) for F in range(2, 6)])
