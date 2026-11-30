# A marking with many marks on one hour, counted exactly: the r marks on hour h are grouped by the sum k of their signs
# (C(r, (r+k)/2) ways each); for each k every signing of the other marks is tested at every divisor, exactly as in rn_core.
import sys, time
from math import comb
import numpy as np
from rn_core import kernel_matrix, divisors, bad_set


def count_heavy(others, h, r, n, rng):
    m = len(others)
    ar = np.arange(m, dtype=np.int64)
    total = 0
    for k in range(-r, r + 1, 2):
        bad = np.zeros(1 << m, dtype=bool)
        for d in divisors(n):
            V = kernel_matrix(list(others) + [h], d)
            R = rng.integers(1, 1 << 40, size=V.shape[1], dtype=np.int64)
            hp = V @ R
            s = np.full(1, k * hp[m], dtype=np.int64)
            for i in range(m):
                s = np.concatenate((s + hp[i], s - hp[i]))
            cand = np.flatnonzero((s == 0) & ~bad)
            del s
            ok = np.zeros(len(cand), dtype=bool)
            for start in range(0, len(cand), 200000):
                idx = cand[start:start + 200000]
                E = 1 - 2 * ((idx[:, None] >> ar) & 1)
                T = E @ V[:m] + k * V[m]
                ok[start:start + len(idx)] = ~T.any(axis=1)
            bad[cand[ok]] = True
        total += comb(r, (r + k) // 2) * int(bad.sum())
    return total


rng = np.random.default_rng(8)
a22 = [104, 752, 827, 1201, 1223, 1757, 2000, 2249, 2706, 2708, 2780]
# self-test of the grouping: four marks at 827 (24 marks) against the plain count of rn_small.py (3204444)
others = [x for x in a22 for _ in (0, 1) if x != 827]
t0 = time.time(); c = count_heavy(others, 827, 4, 2835, rng)
print("22a with four marks at hour 827 (24 marks), grouped count: %d (plain count of all 16777216 signings: 3204444); %.1f s" % (c, time.time() - t0))
others = [x for x in a22 for _ in (0, 1) if x != 2249]
for r, expect in ((6, 12316388), (8, 47471160)):
    t0 = time.time(); c = count_heavy(others, 2249, r, 2835, rng)
    print("22a with %d marks at hour 2249 (%d marks): %d of 2^%d; family_test.out has %d; %s; %.1f s" % (r, 20 + r, c, 20 + r, expect, "AGREE" if c == expect else "DIFFER", time.time() - t0))
a24 = [479, 617, 625, 625, 881, 1232, 1395, 1395, 1826, 2063, 2243, 2804]
others = [x for x in a24 for _ in (0, 1) if x != 2063]
t0 = time.time(); c = count_heavy(others, 2063, 4, 2835, rng)
print("24a with four marks at hour 2063 (26 marks): %d of 2^26; family_test.out has 12311252; %s; %.1f s" % (c, "AGREE" if c == 12311252 else "DIFFER", time.time() - t0))
print("seventh version at 26 marks, from its data file: 12321540; 12316388/12321540 = %.6f" % (12316388 / 12321540))
