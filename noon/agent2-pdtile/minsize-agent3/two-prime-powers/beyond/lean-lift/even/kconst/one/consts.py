"""The constants of Lemmas E5 and E9 from the class sizes (exact fractions).
E5: h(n) = sum over w != 0 of P_n(w)^4 for even n; and, as a check of the Hoelder step, the largest value of
    sum_(w != 0) prod_(y=1..4) P_(n_y)(w) over even n_y <= 16.
E9: the largest value of  a0 a1 a2 - b0 b1 b2  over the configurations with three cells: zero cell (a, b), side cells
    with class sizes (al, be, ga), all even, each side cell not empty, sizes <= 8."""
from fractions import Fraction as Fr
from math import comb
from itertools import combinations_with_replacement as cwr
def P(n, w):
    if (n + w) % 2 or abs(w) > n: return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2**n)
h = {n: sum(P(n, w)**4 for w in range(-n, n + 1) if w) for n in range(2, 42, 2)}
print("h(n), n = 2..12:", [str(h[n]) for n in range(2, 14, 2)], " largest:", max(h.values()), "at n =", max(h, key=h.get))
cstar12 = max(P(12, w) for w in range(1, 13)); print("c*_12 =", cstar12, " c*_12^3 =", float(cstar12**3), "< 257/32768 =", 257 / 32768)
best = max((sum(P(a, w) * P(b, w) * P(c, w) * P(d, w) for w in range(-16, 17) if w), (a, b, c, d)) for a, b, c, d in cwr(range(2, 18, 2), 4))
print("largest sum over w != 0 of the product of four, even sizes <= 16:", best[0], "at", best[1])
ev = range(0, 10, 2)
def cell(al, be, ga):
    a = sum(P(al, u) * P(be, u) * P(ga, u) for u in range(-8, 9)); b = P(al, 0) * P(be, 0) * P(ga, 0); return a, b
side = [cell(*t) for t in cwr(ev, 3) if sum(t) > 0]
zero = [(sum(P(a, w) * P(b, w) for w in range(-8, 9)), P(a, 0) * P(b, 0)) for a, b in cwr(ev, 2)]
best = max(a0 * a1 * a2 - b0 * b1 * b2 for a0, b0 in zero for a1, b1 in side for a2, b2 in side)
print("E9: largest a0 a1 a2 - b0 b1 b2, even sizes <= 8:", best, "=", float(best), " 17/512 =", 17 / 512, " configurations:", len(zero) * len(side)**2)
