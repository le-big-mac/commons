# Referee's check of the constants of W2's Lemma 2 and of the claim of Proposition 4 (exact fractions).
from fractions import Fraction as Fr
from math import comb
from itertools import combinations_with_replacement
import numpy as np


def P(n, w):
    if n < abs(w) or (n - w) % 2:
        return Fr(0)
    return Fr(comb(n, (n + w) // 2), 2 ** n)


# c*_n
cs = {}
for n in range(1, 401):
    cs[n] = max(P(n, w) for w in range(1, n + 1))
    assert cs[n] <= Fr(1, 2)                                  # (c)
ok = all(cs[n] == P(n, 2) for n in range(2, 401, 2)) and all(cs[n + 2] <= cs[n] for n in range(2, 399, 2))
print('c*_n = P_n(2), not increasing, even n <= 400:', ok, ' c*_2, c*_4, c*_10 =', cs[2], cs[4], cs[10])
# (b)
okb = True
for n in range(2, 401, 2):
    for y in range(4, n + 2):
        if P(n, 0) + P(n, y) > Fr(1, 2):
            okb = False
print('(b) P_n(0) + P_n(y) <= 1/2 for even n <= 400, 4 <= |y|:', okb, '; for |y| = 2 it fails first at n =',
      next((n for n in range(2, 400, 2) if P(n, 0) + P(n, 2) > Fr(1, 2)), None))


# h_q
def h(q, n):
    return sum(P(n, w) ** q for w in range(-n, n + 1) if w != 0)


h5 = {n: h(5, n) for n in range(2, 202, 2)}
mx = max(h5.values())
print('max h_5(n), even n <= 200:', mx, 'at', [n for n in h5 if h5[n] == mx], ' h_5(2) =', h5[2], ' (c*_10)^4 =', float(cs[10] ** 4),
      '<', float(Fr(1025, 524288)), cs[10] ** 4 < Fr(1025, 524288))
for q in (7, 11, 13, 17):
    hq = max(h(q, n) for n in range(2, 62, 2))
    Hq = Fr(1025, 524288) / 4 ** (q - 5)
    print('q = %d: max h_q(n), n <= 60: %s  ratio to Hhat_q: %.6f' % (q, hq, float(hq / Hq)), hq <= Hq)
# (a) directly for q = 5, 7: all multisets of sizes from 2..16
for q in (5, 7):
    Hq = Fr(1025, 524288) / 4 ** (q - 5)
    best = Fr(0)
    arg = None
    cnt = 0
    for ns in combinations_with_replacement(range(2, 18, 2), q):
        s = Fr(0)
        for w in range(2, min(ns) + 1, 2):
            t = Fr(1)
            for n in ns:
                t *= P(n, w)
            s += 2 * t
        cnt += 1
        if s > best:
            best, arg = s, ns
    print('q = %d: largest sum over w != 0 of prod P_(n_x)(w) over %d multisets of even sizes 2..16: %s at %s; Hhat_q = %s; ok: %s'
          % (q, cnt, best, arg, Hq, best <= Hq))

# the claim of Proposition 4: pi(b) = sum_u P_n0(u+b) P_n1(u) P_n2(u) <= 1/8 for even b != 0, n1 + n2 >= 2 even
NN = 36
tab = np.zeros((NN + 1, 2 * NN + 1 + 4 * NN))          # tab[n, w + off]
off = 3 * NN
for n in range(NN + 1):
    for w in range(-n, n + 1, 2):
        tab[n, w + off] = float(P(n, w))
best = 0.0
arg = None
cnt = 0
for n1 in range(NN + 1):
    for n2 in range(n1, NN + 1):
        if (n1 + n2) % 2 or n1 + n2 < 2:
            continue
        lim = min(n1, n2)
        us = np.arange(-lim, lim + 1)
        wv = tab[n1, us + off] * tab[n2, us + off]
        for n0 in range(NN + 1):
            for b in range(2, n0 + lim + 1, 2):
                val = float(np.dot(wv, tab[n0, us + b + off]))
                cnt += 1
                if val > best + 1e-15:
                    best, arg = val, (n0, n1, n2, b)
print('claim of Proposition 4: largest pi over %d cases (n_0, n_1 <= n_2 <= %d, even b > 0): %.10f at (n0, n1, n2, b) = %s; <= 1/8: %s'
      % (cnt, NN, best, arg, best <= 0.125 + 1e-12))
n0, n1, n2, b = arg
print('   exact:', sum(P(n0, u + b) * P(n1, u) * P(n2, u) for u in range(-NN, NN + 1)))
# the bound for P(E_0) of Proposition 4 as a sum, for small sizes: c_(m_0) * sum_b prod_(x=1..4) pi_x(b)
