"""The constants H_6 and H_7:  h_m(n) = sum over w != 0 of P_n(w)^m,  P_n(w) = P(n signs add up to w), n even.
Exact for even n <= 60; for n >= 10: h_m(n) <= (c*_n)^(m-1) <= (c*_10)^(m-1), c*_n = max_{w != 0} P_n(w) = C(n, n/2 - 1)/2^n
(decreasing from n = 4 on: first text; checked here for n <= 400)."""
from fractions import Fraction as Fr
from math import comb
def P(n, w): return Fr(comb(n, (n + w) // 2), 2**n) if (n + w) % 2 == 0 and abs(w) <= n else Fr(0)
def h(m, n): return sum(P(n, w)**m for w in range(-n, n + 1) if w != 0)
def cstar(n): return max(P(n, w) for w in range(1, n + 1))
assert all(cstar(n) == P(n, 2) for n in range(2, 401, 2))
assert all(cstar(n + 2) < cstar(n) for n in range(4, 400, 2)), "c* decreasing from 4 on (n <= 400)"
for m in (4, 6, 7):
    vals = [(h(m, n), n) for n in range(2, 61, 2)]; best = max(vals)
    print(f"m = {m}: h_m(2) = {h(m, 2)}, h_m(4) = {h(m, 4)}, h_m(6) = {float(h(m, 6)):.3e}, h_m(8) = {float(h(m, 8)):.3e}; largest for even n <= 60: {best[0]} at n = {best[1]} ({float(best[0]):.6e});"
          f" (c*_10)^(m-1) = {float(cstar(10)**(m - 1)):.6e}  {'<' if cstar(10)**(m - 1) < best[0] else 'NOT <'} the largest")
print("H_6 =", h(6, 4), " H_7 =", h(7, 4), " 4^-5 =", Fr(1, 4**5), " 4^-6 =", Fr(1, 4**6))
