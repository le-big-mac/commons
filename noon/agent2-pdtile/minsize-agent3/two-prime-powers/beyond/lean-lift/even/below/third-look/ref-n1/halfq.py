# Side check for one sentence of Remark N10 (4): "the halved bound 2^m 2^-(k-1) Q_o(M)/2 is exceeded at none of the 305 lists".
# Referee n1b's output line has max(Q_e(M), Q_o(M)/2).  Is Q_o(M)/2 ALONE exceeded by a list whose cells are all even
# (10 to 20 elements, two to four cells)?  Values of prod a - prod b in exact fractions; Q_o in floating point;
# where the value is above, every signing is counted (Z_25 only).
import itertools, sys
from fractions import Fraction as F
from math import comb
import numpy as np

def P(n, u):
    if (n + u) % 2 or abs(u) > n:
        return F(0)
    return F(comb(n, (n + u) // 2), 2**n)
def c(r):
    return comb(r, r // 2) / 2**r

def parts(R, j, mx):
    # partitions of R into exactly j even parts, each >= 2 and <= mx, nonincreasing
    if j == 0:
        if R == 0:
            yield ()
        return
    for a in range(min(R, mx), 1, -2):
        if a % 2 == 0 and a * j >= R and R - a >= 2 * (j - 1):
            for rest in parts(R - a, j - 1, a):
                yield (a,) + rest

def Qo(M, p):
    w = p - 1
    top = M + 4
    So = {n: float(sum(P(n, u)**w for u in range(-n, n + 1))) for n in range(1, top, 2)}
    best = [dict() for _ in range(w + 1)]
    best[0][0] = 1.0
    for j in range(1, w + 1):
        for t, v in best[j - 1].items():
            for n in So:
                if t + n <= top:
                    x = v * So[n]
                    if x > best[j].get(t + n, 0.0):
                        best[j][t + n] = x
    Ho = {s: v**(1.0 / w) for s, v in best[w].items()}
    q = 0.0
    S = 2 * w
    while p * S <= w * (M + 2):
        hoo = max(Ho[s1] * Ho[S - s1] for s1 in Ho if (S - s1) in Ho)
        q = max(q, hoo * c(max(1, M - S)))
        S += 2
    return q

def brute25(cells):
    p, d, q = 5, 25, 5
    elems = []
    for i, cl in enumerate(cells):
        for y, n in enumerate(cl):
            elems += [i + y * q] * n
    m = len(elems); N = 1 << m
    idx = np.arange(N, dtype=np.int64)
    coef = np.zeros((N, d), dtype=np.int16)
    for t, b in enumerate(elems):
        coef[:, b] += (((idx >> t) & 1) * 2 - 1).astype(np.int16)
    bad25 = np.ones(N, dtype=bool)
    for r in range(5):
        for y in range(1, 5):
            bad25 &= (coef[:, r] == coef[:, r + 5 * y])
    cls = np.zeros((N, 5), dtype=np.int32)
    for r in range(25):
        cls[:, r % 5] += coef[:, r]
    bad5 = np.ones(N, dtype=bool)
    for y in range(1, 5):
        bad5 &= (cls[:, 0] == cls[:, y])
    bad1 = coef.sum(axis=1) == 0
    return int((bad25 & ~bad5 & ~bad1).sum())

for p in (5, 7):
    cellsof = {}
    for R in range(2, 21, 2):
        L = []
        for j in range(1, p + 1):
            for pt in parts(R, j, R):
                a_full = sum(np.prod([P(n, u) for n in pt]) for u in range(-R, R + 1)) if j == p else None
                b = F(1)
                for n in pt:
                    b *= P(n, 0)
                a = a_full if j == p else b
                L.append((pt, F(a), b))
        cellsof[R] = L
    for k in (2, 3, 4):
        worst = (0.0, None)
        nlists = 0; nabove = 0; counted = []
        for m in range(2 * p, 21, 2):
            M = m - 2 * (k - 1)
            if M < 2 * p - 2:
                continue
            bound = 2.0**(-(k - 1)) * Qo(M, p) / 2
            for sizes in parts(m, k, m):
                if max(sizes) < 2 * p:
                    continue
                for combo in itertools.product(*[cellsof[R] for R in sizes]):
                    # count each multiset of cells once: equal sizes in nonincreasing order of the lists
                    if any(sizes[i] == sizes[i + 1] and combo[i][0] < combo[i + 1][0] for i in range(k - 1)):
                        continue
                    if not any(len(cl[0]) == p for cl in combo):
                        continue
                    A = F(1); Bb = F(1)
                    for pt, a, b in combo:
                        A *= a; Bb *= b
                    V = float(A - Bb)
                    nlists += 1
                    if V > bound * (1 + 1e-12):
                        nabove += 1
                        if p == 5 and len(counted) < 6:
                            nd = brute25([cl[0] for cl in combo])
                            counted.append(([cl[0] for cl in combo], m, V * 2**m, nd, bound * 2**m))
                    if bound > 0 and V / bound > worst[0]:
                        worst = (V / bound, ([cl[0] for cl in combo], m))
        print('p = %d, k = %d: lists with all cells even and a full cell, 2p to 20 elements: %d; value above 2^-(k-1) Q_o(M)/2 at %d; largest value over that number %.6f at %s'
              % (p, k, nlists, nabove, worst[0], worst[1]))
        for cl, m, v, nd, bd in counted:
            print('    counted one by one: %s, m = %d: value %.3f, n_d = %d, 2^m 2^-(k-1) Q_o(M)/2 = %.3f; n_d above: %s' % (cl, m, v, nd, bd, nd > bd))
