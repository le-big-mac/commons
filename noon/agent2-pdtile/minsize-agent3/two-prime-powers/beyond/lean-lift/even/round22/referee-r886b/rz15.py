# Referee: the formula on Z_15 of the text's part 3 (|S'| by the vectors k_X, k_X', k_Y of class sizes modulo 5),
# (1) held against exact counts on random multisets of the row on Z_15, (2) the census: the largest |S'| and the
# largest |S'| + |N'| over all triples of vectors (k_Y a partition of 6, k_X and k_X' every vector).
# usage: rz15.py NUMBER_OF_EXACT_TESTS SEED
import sys, random
import numpy as np
from math import comb
from itertools import product
from rrow import analyse

def p(k, s):
    if abs(s) > k or (k + s) % 2:
        return 0
    return comb(k, (k + s) // 2)

PAIRS = [(2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, -2)]
F = np.zeros((6, 9, 9, 7), dtype=np.int64)
for i, (d1, d2) in enumerate(PAIRS):
    for a in range(9):
        for b in range(9):
            for c in range(7):
                F[i, a, b, c] = sum(p(a, s) * p(b, s + d1) * p(c, s + d2) for s in range(-8, 9))

def formula(kX, kXp, kY):
    tot = 0
    for i in range(6):
        t = 1
        for c in range(5):
            t *= int(F[i, kX[c], kXp[c], kY[c]])
        tot += t
    return tot

def nprime15(k):
    return sum(int(np.prod([p(k[c], s) for c in range(5)])) for s in range(-22, 23) if s != 0)

def comps(total, cap):
    return [v for v in product(range(cap + 1), repeat=5) if sum(v) == total]

if __name__ == "__main__":
    ntest, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    # (1) exact
    worst = 0
    for _ in range(ntest):
        mode = rng.randrange(3)
        if mode == 0:
            r5 = [rng.randrange(5) for _ in range(22)]
        elif mode == 1:
            r5 = [1, 1, 2, 2, 3, 3, 4, 4] + [0] * 8 + [0] * 6
            if rng.random() < 0.5:
                r5[rng.randrange(22)] = rng.randrange(5)
        else:
            vals = rng.sample(range(5), rng.choice([3, 4, 5]))
            r5 = [rng.choice(vals) for _ in range(22)]
        r3 = [0] * 8 + [1] * 8 + [2] * 6
        B = [(10 * r3[t] + 6 * r5[t]) % 15 for t in range(22)]      # = r3 modulo 3, r5 modulo 5
        assert all(B[t] % 3 == r3[t] and B[t] % 5 == r5[t] for t in range(22))
        R = analyse(B, 15)
        kX = [sum(1 for t in range(0, 8) if r5[t] == c) for c in range(5)]
        kXp = [sum(1 for t in range(8, 16) if r5[t] == c) for c in range(5)]
        kY = [sum(1 for t in range(16, 22) if r5[t] == c) for c in range(5)]
        f = formula(kX, kXp, kY)
        assert f == R["S"], ("formula", f, "exact", R["S"], B)
        assert nprime15([kX[c] + kXp[c] + kY[c] for c in range(5)]) == R["Np"]
        worst = max(worst, f)
    print("exact counts on Z_15 equal to the formula:", ntest, "multisets; largest |S'| among them", worst)
    # (2) census
    C8 = comps(8, 8)
    A8 = np.array(C8)
    parts6 = [v for v in comps(6, 6) if all(v[i] >= v[i + 1] for i in range(4))]
    print("vectors of 8:", len(C8), " partitions of 6:", len(parts6), " triples:", len(C8) * len(C8) * len(parts6))
    bestS = (0, None)
    bestSN = (0, None)
    for kY in parts6:
        S = np.zeros((len(C8), len(C8)), dtype=np.int64)
        for i in range(6):
            T = np.ones((len(C8), len(C8)), dtype=np.int64)
            for c in range(5):
                T *= F[i][A8[:, c][:, None], A8[:, c][None, :], kY[c]]
            S += T
        # N' on Z_15 by the total vector
        tot = A8[:, None, :] + A8[None, :, :] + np.array(kY)[None, None, :]
        NP = np.zeros((len(C8), len(C8)), dtype=np.int64)
        ptab = np.array([[p(k, s) for s in range(-22, 23)] for k in range(23)], dtype=np.int64)
        for si, s in enumerate(range(-22, 23)):
            if s == 0:
                continue
            T = np.ones((len(C8), len(C8)), dtype=np.int64)
            for c in range(5):
                T *= ptab[tot[:, :, c], si]
            NP += T
        j = np.unravel_index(np.argmax(S), S.shape)
        if S[j] > bestS[0]:
            bestS = (int(S[j]), (C8[j[0]], C8[j[1]], kY), int(NP[j]))
        j = np.unravel_index(np.argmax(S + NP), S.shape)
        if (S + NP)[j] > bestSN[0]:
            bestSN = (int((S + NP)[j]), (C8[j[0]], C8[j[1]], kY), int(S[j]), int(NP[j]))
    print("census on Z_15: the largest |S'|:", bestS)
    print("census on Z_15: the largest |S'| + |N'|:", bestSN)
