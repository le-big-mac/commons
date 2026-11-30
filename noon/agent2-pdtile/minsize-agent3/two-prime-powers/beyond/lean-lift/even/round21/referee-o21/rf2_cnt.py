# Second look: (1) Remark E7's multiset on Z_35; (2) the multiset with 245720 of T21's third referee as Remark F gives it;
# (3) the row (15,3,3) on Z_4849845: a climb on the count and a climb on |II|, asserted in each multiset:
#     |II(B)| <= 127472 (E4), |N(B)| <= 62702 (E1), count <= 208790.
import sys, time, random, math
import numpy as np
from rf_cnt import *
from rf_lib2 import *
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
E7 = [0, 0, 0, 21, 21, 7, 7, 28, 28, 14, 14, 15, 15, 15, 15, 15, 30, 10, 25, 5, 20]
S = Sets(E7, 35, Counter(21))
n5 = 2 * int(S.sets[5].sum()) if 5 in S.sets else 0; n7 = 2 * int(S.sets[7].sum()); n35 = 2 * int(S.sets[35].sum()) if 35 in S.sets else 0
both = 2 * int((S.sets[7] & S.sets[35]).sum()) if 35 in S.sets else 0
print("Remark E7's multiset on Z_35: classes modulo 5", classes(E7, 5), "modulo 7", classes(E7, 7), "; bad at 5:", n5, "; bad at 7:", n7, "; bad at 35:", n35, "; bad at 7 and at 35:", both, "; N_7(B) (bad at 7 or at 35):", 2 * int(S.Nq(7).sum()), "; heavy at 5:", single_structure(E7, 5, 35) is not None, flush=True)
T = [1742424, 4680359, 3528208, 3125806, 4423102, 1528210, 3889624, 3508804, 2121649, 3262369, 731089, 3433099, 3166084, 662554, 1161514, 1929604, 650119, 2477509, 2229934, 263674, 726379]
n = 4849845; c, least, _ = count(T, n)
print("T21's third referee's multiset (as Remark F gives it):", c, "; case", classify(T, n)[0], "; by least divisor:", least, "; classes:", [classes(T, p) for p in (3, 5, 7, 11, 13, 17, 19)], flush=True)
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
# the same multiset up to x -> u*x + t ?  compare the multisets of pairwise differences up to units: a cheap necessary test by classes of differences
def sig(B): return sorted(tuple(sorted(math.gcd((a - b) % n, n) for b in B)) for a in B)
print("  the same gcd pattern of differences as Proposition X's multiset (necessary for 'translated and multiplied by a unit'):", sig(T) == sig(X), flush=True)
PIC = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
mods = [3, 5, 7, 11, 13, 17, 19]; C = Counter(21)
def back(R): return [crt(r, mods) for r in R]
def measure(B):
    S = Sets(B, n, C); II = S.union(lambda d, fac: d % 3 == 0); N = S.N()
    return S.total, 2 * int(II.sum()), 2 * int(N.sum())
def move(R):
    R = [r[:] for r in R]
    k = rng.randrange(7)
    if k == 0 or rng.random() < 0.4:
        i, j = rng.sample(range(21), 2); R[i][k], R[j][k] = R[j][k], R[i][k]
    else:
        i = rng.randrange(21); R[i][k] = R[rng.randrange(21)][k] if rng.random() < 0.7 else rng.randrange(mods[k])
    return R
best = {'count': (0, None), 'II': (0, None)}; ncnt = 0
for goal in ('count', 'II'):
    tend = t0 + secs * (0.5 if goal == 'count' else 1.0)
    while time.time() < tend:
        R = [[x % q for q in mods] for x in rng.choice([PIC, X])]
        order = list(range(21)); rng.shuffle(order)
        for j, i in enumerate(order): R[i][0] = 0 if j < 15 else (1 if j < 18 else 2)
        cur = None; stall = 0
        while time.time() < tend and stall < 150:
            R2 = move(R) if cur is not None else R; B2 = back(R2)
            if classes(B2, 3) != (15, 3, 3): stall += 1; continue
            c, ii, nn = measure(B2); ncnt += 1
            assert ii <= 127472, ("E4", ii, B2); assert nn <= 62702, ("E1", nn, B2); assert c <= 208790, ("row (15,3,3) with E1 and E4", c, B2)
            if c > best['count'][0]: best['count'] = (c, (c, ii, nn, B2))
            if ii > best['II'][0]: best['II'] = (ii, (c, ii, nn, B2))
            val = c if goal == 'count' else ii
            if cur is None or val >= cur: stall = 0 if (cur is None or val > cur) else stall + 1; R, cur = R2, val
            else: stall += 1
print("the row (15,3,3) on Z_4849845: multisets counted exactly:", ncnt, "in %d s; asserted in each: |II| <= 127472, |N| <= 62702, count <= 208790" % int(time.time() - t0))
print("  the largest count met: %d (with |II| %d, |N| %d): %s" % (best['count'][1][0], best['count'][1][1], best['count'][1][2], sorted(best['count'][1][3])))
print("  the largest |II| met: %d (with count %d, |N| %d): %s" % (best['II'][1][1], best['II'][1][0], best['II'][1][2], sorted(best['II'][1][3])))
