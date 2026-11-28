"""Referee, second look: the SAME random decorations as the Corollary 2 test of the first look (propCO.py, seeds 1 and 2
with counts 300 and 1200; the random stream is replayed draw by draw, without the computations of its earlier parts),
now with Corollary 2's own count computed directly on Z_L: for each signing the number of distinct values among the
v_(3^i), i >= 1, that differ from v_1, of the parity of r.  The first look had compared (1) what K(L, D) credits to the
divisors 3^i (smallest divisor first) with (2) K_same(D mod 3^a) - 1 computed on Z_(3^a); this adds (3) the count itself."""
import random
from fractions import Fraction as F
from math import comb
from collections import Counter
import numpy as np
from kk import K, vec, factorize

def count_on_L(L, D):
    a3 = ([k for pp, k in factorize(L) if pp == 3] + [0])[0]
    cn = Counter(b % L for b in D); res = sorted(cn); mult = [cn[b] for b in res]; r = sum(mult); n = len(res)
    ns = 1
    for k in mult: ns *= k + 1
    C = np.zeros((ns, n), dtype=np.int64); W = np.ones(ns, dtype=np.int64); rep = ns
    for j in range(n):
        m = mult[j] + 1; rep //= m
        C[:, j] = np.tile(np.repeat(np.arange(-mult[j], mult[j] + 1, 2), rep), ns // (rep * m))
        W *= np.tile(np.repeat(np.array([comb(mult[j], t) for t in range(m)], dtype=np.int64), rep), ns // (rep * m))
    v1 = -C.sum(axis=1); seen = []; same = 0
    for i in range(1, a3 + 1):
        A = np.stack([vec(3 ** i, b) for b in res], axis=1)
        ok = ~np.any(C @ A[1:].T != 0, axis=1); v = -(C @ A[0])
        new = ok & (v != v1) & ((v - r) % 2 == 0)
        for ok2, v2 in seen: new &= ~(ok2 & (v2 == v))
        same += int(W[new].sum()); seen.append((ok, v))
    return F(same, 2 ** r), a3

for seed, cnt in ((1, 300), (2, 1200)):
    rng = random.Random(seed)
    for p, kmax, nmax in ((3, 5, 4), (5, 2, 4), (7, 2, 2), (3, 3, 6), (5, 3, 2)):          # replay of the draws of the Proposition C part
        for _ in range(cnt):
            k = rng.randrange(1, kmax + 1)
            sizes = [[rng.randrange(0, nmax + 1) for _ in range(p - 1)] for _ in range(k)]
            if rng.random() < 0.5: sizes = [[2 * (n // 2) for n in row] for row in sizes]
            st = 1
            for row in sizes:
                for n in row: st *= n + 1
            if st > 1_500_000: continue
            if rng.random() < 0.3: rng.randrange(1, 3)
    n2 = 0; stt = Counter(); big_t = F(0); big_c = F(0)
    for _ in range(cnt):
        L = rng.choice([15, 45, 105, 135, 315, 21, 63, 75, 225])
        r = rng.randrange(2, 13); kind = rng.randrange(3)
        if kind == 0: D = [rng.randrange(L) for _ in range(r)]
        elif kind == 1: D = [x for _ in range(r // 2) for x in [rng.randrange(L)] * 2]
        else:
            pool = [rng.randrange(L) for _ in range(4)]; D = [rng.choice(pool) for _ in range(r)]
        s, o, per = K(L, D)
        cs, a3 = count_on_L(L, D)
        t = sum(x for d, (x, y) in per.items() if d > 1 and 3 ** a3 % d == 0)
        s3, o3, _ = K(3 ** a3, [b % 3 ** a3 for b in D]); n2 += 1
        stt['count >= 1/6 (FAILURE)'] += int(not cs < F(1, 6)); stt['count differs from K_same(D mod 3^a) - 1'] += int(cs != s3 - 1)
        stt['credited sum below the count'] += int(t < cs); stt['credited sum above the count'] += int(t > cs)
        stt['with a positive count'] += int(cs > 0); stt['kind ' + ['random', 'pairs', 'few residues'][kind]] += 1
        stt['positive count, kind ' + ['random', 'pairs', 'few residues'][kind]] += int(cs > 0)
        big_t = max(big_t, t); big_c = max(big_c, cs)
    print(f"seed {seed}: {n2} decorations; largest credited sum {big_t} (the first look printed 5/32 for each seed); largest count {big_c}; "
          + "; ".join(f"{k}: {v}" for k, v in sorted(stt.items())))
