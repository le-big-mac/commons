# Second look: the row (15,3,3) on Z_14549535 = Z_(9*5*7*11*13*17*19), the split at level 1, so that III can have signings.
# A climb on the count; asserted in each multiset: count <= 208790 (E1 with E4), |II| <= 127472 (E4), |III| <= 18616,
# |N| <= 62702 (E1), and Bad = N u II u III.
import sys, time, random
import numpy as np
from rf_cnt import *
from rf_lib2 import *
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
n = 4849845 * 3; mods = [9, 5, 7, 11, 13, 17, 19]; C = Counter(21)
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
def back(R): return [crt(r, mods) for r in R]
def measure(B):
    S = Sets(B, n, C); II = S.union(lambda d, fac: d % 3 == 0 and d % 9 != 0); III = S.union(lambda d, fac: d % 9 == 0); N = S.N()
    assert bool((S.bad() == (N | II | III)).all())
    return S.total, 2 * int(II.sum()), 2 * int(III.sum()), 2 * int(N.sum())
def move(R):
    R = [r[:] for r in R]; k = rng.randrange(7)
    if k == 0:
        if rng.random() < 0.5:
            i = rng.randrange(21); R[i][0] = R[i][0] % 3 + 3 * rng.randrange(3)          # the second digit only
        else:
            i, j = rng.sample(range(21), 2); R[i][0], R[j][0] = R[j][0], R[i][0]
    elif rng.random() < 0.4:
        i, j = rng.sample(range(21), 2); R[i][k], R[j][k] = R[j][k], R[i][k]
    else:
        i = rng.randrange(21); R[i][k] = R[rng.randrange(21)][k] if rng.random() < 0.7 else rng.randrange(mods[k])
    return R
best = (0, None); bestIII = (0, None); ncnt = 0; nstart = 0
while time.time() - t0 < secs:
    R = [[x % q for q in ([3] + mods[1:])] for x in rng.choice([PIC, X])]
    order = list(range(21)); rng.shuffle(order)
    for j, i in enumerate(order):
        d1 = 0 if j < 15 else (1 if j < 18 else 2)
        d2 = (0 if j < 13 else j - 12) if j < 15 else (j - 15 if j < 18 else j - 18)      # (13,1,1), (1,1,1), (1,1,1) at level 2
        R[i][0] = d1 + 3 * d2
    cur = None; stall = 0; nstart += 1
    while time.time() - t0 < secs and stall < 200:
        R2 = move(R) if cur is not None else R; B2 = back(R2)
        if classes(B2, 3) != (15, 3, 3): stall += 1; continue
        c, ii, iii, nn = measure(B2); ncnt += 1
        assert c <= 208790, ("row (15,3,3) with E1 and E4", c, B2); assert ii <= 127472, ("E4", ii, B2); assert iii <= 18616, ("III", iii, B2); assert nn <= 62702, ("E1", nn, B2)
        if c > best[0]: best = (c, (c, ii, iii, nn, B2))
        if iii > bestIII[0]: bestIII = (iii, (c, ii, iii, nn, B2))
        if cur is None or c >= cur: stall = 0 if (cur is None or c > cur) else stall + 1; R, cur = R2, c
        else: stall += 1
print("the row (15,3,3) on Z_%d: starts %d, multisets counted exactly: %d in %d s; asserted in each: count <= 208790, |II| <= 127472, |III| <= 18616, |N| <= 62702, Bad = N u II u III" % (n, nstart, ncnt, int(time.time() - t0)))
print("  the largest count met: %d (|II| %d, |III| %d, |N| %d): %s" % (best[1][0], best[1][1], best[1][2], best[1][3], sorted(best[1][4])))
print("  the largest |III| met: %d (count %d, |II| %d, |N| %d)" % (bestIII[1][2], bestIII[1][0], bestIII[1][1], bestIII[1][3]))
