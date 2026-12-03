"""agent3, 2 December 2026.  A quick test of my lead before two authors get it: for multisets B of an even number of
elements on Z_5, Z_7, Z_25, Z_35, every signing: A_d = the number of signings bad at d and at no proper divisor of d
(d = 1 included), h_d = the largest class modulo d, ratio A_d / (c_(h_d) * 2^m), against the weights that the limit
texts have for the pattern of d (5: 257/32768; 7: 4097/8388608; 25: 1/1024; 35: 4097/16777216).  Exact integers.
usage: leadtest.py SEED COUNT"""
import sys, random, itertools
from math import comb
from fractions import Fraction as F
import numpy as np
seed, COUNT = int(sys.argv[1]), int(sys.argv[2]); rnd = random.Random(seed); DESIGN = len(sys.argv) > 3
W = {5: F(257, 32768), 7: F(4097, 8388608), 25: F(1, 1024), 35: F(4097, 16777216)}
def c(h): return F(comb(h, h // 2), 2 ** h)
def signs(m):
    k = np.arange(2 ** m, dtype=np.int64)[:, None]; return 1 - 2 * ((k >> np.arange(m)) & 1)
def coeff(B, n, S):
    C = np.zeros((S.shape[0], n), dtype=np.int64)
    for i, b in enumerate(B): C[:, b] += S[:, i]
    return C
def red(C, n, d):
    R = np.zeros((C.shape[0], d), dtype=np.int64)
    for j in range(n): R[:, j % d] += C[:, j]
    return R
def bad(C, n, d):
    R = red(C, n, d)
    if d == 1: return R[:, 0] == 0
    if d in (5, 7): return (R == R[:, :1]).all(axis=1)
    if d == 25: return (R == np.roll(R, 5, axis=1)).all(axis=1)
    if d == 35:
        A = np.zeros((R.shape[0], 5, 7), dtype=np.int64)
        for k in range(35): A[:, k % 5, k % 7] = R[:, k]
        return ((A - A[:, :, :1] - A[:, :1, :] + A[:, :1, :1]) == 0).all(axis=(1, 2))
    raise ValueError
DIV = {5: [1, 5], 7: [1, 7], 25: [1, 5, 25], 35: [1, 5, 7, 35]}
worst = {}; cases = {}; S_cache = {}
for it in range(COUNT):
    n = rnd.choice([5, 7, 25, 25, 35, 35]); m = rnd.choice([8, 10, 12, 14])
    kind = rnd.random()
    if DESIGN:
        m = rnd.choice([10, 12, 14, 16]); n = rnd.choice([5, 7, 25, 25, 35, 35, 35])
        def lst(k, m):   # k even sizes >= 2 with sum m, or None
            if m < 2 * k: return None
            s = [2] * k
            for _ in range((m - 2 * k) // 2): s[rnd.randrange(k)] += 2
            return s
        if n in (5, 7):
            s = lst(n, m)
            if s is None: continue
            B = [k for k in range(n) for _ in range(s[k])]
        elif n == 25:
            s = lst(5, m); B = []
            for k in range(5):
                if s[k] == 10 and rnd.random() < 0.8: B += [k + 5 * t for t in range(5) for _ in range(2)]
                elif rnd.random() < 0.5: B += [k + 5 * rnd.randrange(5)] * s[k]
                else: B += [k + 5 * rnd.randrange(5) for _ in range(s[k] // 2) for _ in range(2)]
        else:
            s = lst(5, m); pairs = [k for k in range(5) for _ in range(s[k] // 2)]; rnd.shuffle(pairs)
            if m >= 14 and rnd.random() < 0.7:
                s7 = lst(7, m); c7 = [k for k in range(7) for _ in range(s7[k] // 2)]
            else: c7 = [rnd.randrange(7) for _ in pairs]
            B = []
            for a, b in zip(pairs, c7):
                x = [z for z in range(35) if z % 5 == a and z % 7 == b][0]; B += [x, x]
    elif kind < 0.5:   # few residues, even multiplicities
        supp = rnd.sample(range(n), rnd.randint(3, min(n, 9))); B = []
        while len(B) < m: B += [rnd.choice(supp)] * 2
        B = B[:m]
    elif kind < 0.8: # one heavy residue and pairs
        x = rnd.randrange(n); h = rnd.choice([2, 4, 6]); B = [x] * h
        while len(B) < m: B += [rnd.randrange(n)] * rnd.choice([1, 2])
        B = B[:m]
    else: B = [rnd.randrange(n) for _ in range(m)]
    if m not in S_cache: S_cache[m] = signs(m)
    C = coeff(B, n, S_cache[m]); bd = {d: bad(C, n, d) for d in DIV[n]}
    for d in DIV[n][1:]:
        only = bd[d].copy()
        for e in DIV[n]:
            if e != d and d % e == 0: only &= ~bd[e]
        A = int(only.sum())
        if A == 0: continue
        hd = max(sum(1 for b in B if b % d == k) for k in range(d)); ratio = F(A, 2 ** m) / c(hd)
        cases[d] = cases.get(d, 0) + 1
        if ratio > worst.get(d, (F(0), None))[0]: worst[d] = (ratio, (n, sorted(B), A, hd))
for d in sorted(worst):
    r, ex = worst[d]; print('d =', d, ' cases with a signing:', cases[d], ' largest A_d/(c_h 2^m) =', float(r), ' weight', float(W[d]), ' ratio to weight %.4f' % float(r / W[d]), ' at', ex)
