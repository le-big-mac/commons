# The G-structure of depth 2 over {5,7} (Z_11025, 20 pairs; 3^20 states: out of reach whole).  A stratified SAMPLE of
# states of the first layer (all 9 states of the two pairs of 3, times chosen and random states of the eight pairs
# R^5, R^7) times ALL 3^10 states of D_1 (the second level): the four cases of Proposition R divisor by divisor.
import sys, random, itertools
import numpy as np
from ev import *
from members import fam_G
from testR import check
rng = random.Random(int(sys.argv[1])); nrand = int(sys.argv[2])
L, res = fam_G(2, [5, 7], rng)
groups = [(x, 2) for x in res]
first = [i for i, x in enumerate(res) if not (x % 3 == 0 and x % 5 == 0 and x % 7 == 0)]
d1idx = [i for i in range(len(res)) if i not in first]
P = [i for i in first if res[i] % 3 != 0]; assert len(P) == 2
# order so that P[0] is = 1 mod 3
P.sort(key=lambda i: res[i] % 3)
R5 = [i for i in first if res[i] % 3 == 0 and res[i] % 5 != 0]; R7 = [i for i in first if res[i] % 3 == 0 and res[i] % 7 != 0]
assert len(R5) == 3 and len(R7) == 5 and len(d1idx) == 10
# reorder groups: P1, P2, R5, R7, D1  (check() expects the two pairs first)
order = P + R5 + R7 + d1idx
groups = [groups[i] for i in order]
Ridx = {5: [2, 3, 4], 7: [5, 6, 7, 8, 9]}; d1 = list(range(10, 20))
rstates = [(0,) * 8]
for a in (2, -2):
    rstates += [(a,) * 3 + (0,) * 5, (0,) * 3 + (a,) * 5, (a,) * 8, (a,) * 3 + (-a,) * 5]
    rstates += [(a,) * 3 + tuple(rng.choice([-2, 0, 2]) for _ in range(5)) for _ in range(2)]
    rstates += [tuple(rng.choice([-2, 0, 2]) for _ in range(3)) + (a,) * 5 for _ in range(2)]
for _ in range(nrand):
    rstates.append(tuple(rng.choice([-2, 0, 0, 2]) for _ in range(8)))
    rstates.append((0, 0, 0) + tuple(rng.choice([-2, 0, 2]) for _ in range(5)))
    rstates.append(tuple(rng.choice([-2, 0, 2]) for _ in range(3)) + (0,) * 5)
rstates = sorted(set(rstates))
D1S = np.array(list(itertools.product([-2, 0, 2], repeat=10)), dtype=np.int8)
tot = 0; bad = 0; setbad = 0; nd = 0; cases = {"i": 0, "ii": 0, "iii": 0, "iv": 0}
for rs in rstates:
    for p1 in (-2, 0, 2):
        for p2 in (-2, 0, 2):
            S = np.zeros((D1S.shape[0], 20), dtype=np.int8)
            S[:, 0] = p1; S[:, 1] = p2; S[:, 2:10] = np.array(rs, dtype=np.int8)[None, :]; S[:, 10:] = D1S
            W = np.ones(S.shape[0], dtype=np.int64)
            nbad, notd, sb, lb, cnt, wcnt, npr, _ = check(L, groups, [5, 7], Ridx, d1, S, W)
            tot += npr; bad += nbad + notd; setbad += sb
            for c in cases: cases[c] += cnt[c]
print(f"G-structure of depth 2 over {{5,7}} on Z_{L} (random admissible residues {res}): {len(rstates)} states of the eight R-pairs "
      f"x 9 states of the two pairs of 3 x all {D1S.shape[0]} states of D_1: {tot} pairs (state, divisor); states by case {cases}; "
      f"mismatches {bad}; set mismatches {setbad}")
