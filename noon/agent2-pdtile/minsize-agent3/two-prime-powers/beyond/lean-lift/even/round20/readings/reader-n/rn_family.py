# The family: the ten pairs on Z_405 dealt to the residues modulo 7, two pairs to each of three residues and one pair to
# each of four.  Every dealing up to a permutation of the seven residues (a set partition of the ten pairs into blocks of
# sizes 2,2,2,1,1,1,1), each counted from the definition over all 1048576 signings and all 20 divisors of 2835.
# For each one with 219190: the overlap |A and (A twisted by P)| for every parity pattern P (Walsh-Hadamard, in integers).
import sys, time, random
import numpy as np
from rn_core import bad_set

V405 = [7, 76, 203, 250, 258, 289, 292, 325, 334, 346]
M = 20


def rgs(n, sizes_wanted):
    out = []

    def rec(prefix, mx):
        if len(prefix) == n:
            cnt = {}
            for x in prefix:
                cnt[x] = cnt.get(x, 0) + 1
            if sorted(cnt.values(), reverse=True) == sizes_wanted:
                out.append(tuple(prefix))
            return
        for x in range(mx + 2):
            if x > 6:
                break
            c = prefix.count(x)
            if c >= 2:
                continue
            rec(prefix + [x], max(mx, x))

    rec([], -1)
    return out


def lift(v, r):
    t = ((r - v) * 6) % 7          # 405 = -1 modulo 7
    x = v + 405 * t
    assert x % 405 == v and x % 7 == r and 0 <= x < 2835
    return x


def wht(a):
    a = a.astype(np.int64).copy()
    h = 1
    n = len(a)
    while h < n:
        b = a.reshape(-1, 2, h)
        x = b[:, 0, :] + b[:, 1, :]
        y = b[:, 0, :] - b[:, 1, :]
        b[:, 0, :] = x
        b[:, 1, :] = y
        h *= 2
    return a


def overlaps(bad):
    w = wht(bad)
    c = wht(w * w)
    assert not (c % len(bad)).any()
    return c // len(bad)


rng = np.random.default_rng(77)
random.seed(77)
placements = rgs(10, [2, 2, 2, 1, 1, 1, 1])
print("dealings up to a permutation of the residues (set partitions with blocks 2,2,2,1,1,1,1):", len(placements), flush=True)
t0 = time.time()
tally = {}
perm_checks = 0
for k, pl in enumerate(placements):
    xs = [lift(v, r) for v, r in zip(V405, pl)]
    B = []
    for x in xs:
        B += [x, x]
    bad, per = bad_set(B, 2835, rng)
    cnt = int(bad.sum())
    tally[cnt] = tally.get(cnt, 0) + 1
    line = "P %d %s count %d pairs %s" % (k, ",".join(map(str, pl)), cnt, sorted(xs))
    if k % 50 == 0:
        perm = list(range(7))
        random.shuffle(perm)
        xs2 = [lift(v, perm[r]) for v, r in zip(V405, pl)]
        B2 = []
        for x in xs2:
            B2 += [x, x]
        bad2, _ = bad_set(B2, 2835, rng)
        assert (bad2 == bad).all(), (pl, perm)
        perm_checks += 1
        line += " [residues permuted by %s: same bad set]" % perm
    if cnt == 219190:
        ov = overlaps(bad)
        assert int(ov[0]) == cnt
        mn = int(ov.min())
        nzero = int((ov == 0).sum())
        singles = [int(ov[1 << i]) for i in range(M)]
        zero_singles = [i for i in range(M) if singles[i] == 0]
        blocksize = [pl.count(pl[i // 2]) for i in range(M)]
        line += " | least overlap %d; patterns with overlap 0: %d; single elements with overlap 0: %s; overlaps of single elements by pair (value mod 405, pairs on its residue, overlap): %s" % (
            mn, nzero, zero_singles, [(V405[i], pl.count(pl[i]), singles[2 * i]) for i in range(10)])
        assert all(singles[2 * i] == singles[2 * i + 1] for i in range(10))
    print(line, flush=True)
print("TALLY by count:", sorted(tally.items(), reverse=True), "; residue permutations tried:", perm_checks, "; %.0f s" % (time.time() - t0))
