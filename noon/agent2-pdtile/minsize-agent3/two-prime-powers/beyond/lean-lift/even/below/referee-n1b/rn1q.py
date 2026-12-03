# Referee n1b: one-cell ratio for p = 7 near 60 (a question about the author's T1), and D with Q_o kept at k = 1
from fractions import Fraction as F
from math import comb
import rn1lib as L
t = L.load(7); w = 6
def parts(total, cnt, mn):
    if cnt == 1:
        if total >= mn: yield (total,)
        return
    x = mn
    while x * cnt <= total:
        for rest in parts(total - x, cnt - 1, x): yield (x,) + rest
        x += 2
for R in range(54, 70, 2):
    best = (0, None)
    for lst in parts(R, 7, 2):
        tot = 0
        for u in range(2, lst[0] + 1, 2):
            pr = 1
            for n in lst: pr *= comb(n, (n + u) // 2)
            tot += pr
        if 2 * tot > best[0]: best = (2 * tot, lst)
    r = L.root_up(F(best[0] ** w, t["Qe"][R][0]), w, 12) / 10 ** 12
    print("p = 7, R = %d: exact largest x over Q_e(R) = %.6f at %s ; Q_e taken at s = %d" % (R, r, best[1], t["Qe"][R][1]))
t5 = L.load(5)
for m in (202, 400, 1000):
    print("p = 5, m = %d: q_e(m) = %s ; q_o(m) = %s (what D_5(1, m) would be with Q_o kept at k = 1)" % (m, L.show_root(L.qe_w(t5, m), 4, 9), L.show_root(L.qo_w(t5, m), 4, 9)))
