# Theorem 2's list: the ten sets by divisor, their sizes, their sums, and ALL pairwise intersections, for systems of
# the kind with every (j, h) (referee's own).  usage: rb_pairs.py SEED REPS
import sys, time, random
from itertools import combinations
import numpy as np
import rb_cnt as C
import rb_build as Bd

seed = int(sys.argv[1])
reps = int(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
M = 21
PR = (3, 5, 7, 11, 13, 17, 19)
SIZE = {3: 184756, 5: 48620, 7: 12870, 105: 924, 11: 924, 165: 70, 13: 252, 195: 20, 17: 20, 19: 6}
SUMS = {3: {3}, 5: {5}, 7: {7}, 105: {15, 1, 5, 9}, 11: {11}, 165: {19, 9, 13, 3}, 13: {13}, 195: {21, 11, 15, 5}, 17: {17}, 19: {19}}


def big_blocks(T):
    return [sorted(T)] + [[i] for i in range(M) if i not in T]


E = C.signings(M)
tot = E.sum(axis=1).astype(np.int64)
n_sys = 0
for rep in range(reps):
    for j in range(4):
        for h in range(4):
            S3 = [0, 1]
            S5 = [2, 3, 4, 5]
            Y = [6, 7, 8, 9, 10]
            R = list(range(11, 21))
            Z = rng.sample(Y, j) + rng.sample(R, 3 - j)
            T19 = rng.sample(Y, h) + rng.sample(S3 + S5 + R, 3 - h)
            T17 = rng.sample(range(M), 5)
            S7 = rng.sample(Y + R, 6)
            blocks = {3: Bd.single_blocks(S3), 5: Bd.single_blocks(S5), 7: Bd.single_blocks(S7), 11: big_blocks(S3 + S5 + Y),
                      13: big_blocks(S3 + S5 + Z), 17: big_blocks(T17), 19: big_blocks(T19)}
            B, n = Bd.crt([Bd.level1(blocks[p], p, rng) for p in PR], list(PR))
            cnt, least, masks = C.count(B, n, want_masks=True)
            assert set(masks) == set(SIZE), sorted(masks)   # no other divisor has a bad signing
            for d, mk in masks.items():
                assert 2 * int(mk.sum()) == SIZE[d], (d, int(mk.sum()))
                assert set(np.abs(tot[mk]).tolist()) == SUMS[d], (d, set(np.abs(tot[mk]).tolist()))
            want = {(11, 195): 2 * j, (13, 165): j * (j - 1), (19, 165): 2 * h}
            for d1, d2 in combinations(sorted(masks), 2):
                x = 2 * int((masks[d1] & masks[d2]).sum())
                assert x == want.get((d1, d2), 0), ("intersection", d1, d2, x, j, h)
            assert cnt == 248462 - j * (j + 1) - 2 * h
            n_sys += 1
print("seed %d: %d systems of the kind on Z_4849845 (%d of each (j, h)): the divisors with bad signings are exactly 3, 5, 7, 105, 11, 165, 13, 195, 17, 19; the ten sets have the sizes 184756, 48620, 12870, 924, 924, 70, 252, 20, 20, 6 and the sums of Theorem 2's list; of the 45 pairs of sets exactly three can meet: (11, 195) in 2j, (13, 165) in j(j-1), (19, 165) in 2h signings, every other pair in none (all asserted); seconds %.0f"
      % (seed, n_sys, reps, time.time() - t0))
