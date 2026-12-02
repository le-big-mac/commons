# r822.py seed seconds -- classes X of twelve elements with first split (8,2,2) (classes X_8, P, P') on Z_(3^K * 5) and Z_(3^K * 35),
# built near the structure with |II(X) minus F_0| = 114, with partners Y of first split (4,2,2); from the definition (rpairs, rcount).
# Checked for every X:   R1264's sentence: |II(X) minus F_0(X)| > 112 only if N'(X_8 u P) and N'(X_8 u P') are both not empty;
#                        |II(X) minus F_0(X)| <= 114.
# Checked for every pair: |Pi| <= 11152; |Pi| <= 10988 if N'(X) is empty;
#                        the clause added to Statement 1: |Pi| <= 10896 if N'(X) is empty and (N'(X_8 u P) or N'(X_8 u P') is empty).
import sys, time, random
import numpy as np
import rcount, rpairs

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed); t0 = time.time()
sx = 12 - 2 * rcount.popc(np.arange(4096))
s10 = 10 - 2 * rcount.popc(np.arange(1024))
fails = []
nX = 0; nP = 0; n114 = 0; nempty = 0; nclause = 0
big = {}


def np10(n, C):
    acc = np.zeros(1024, dtype=bool)
    for e in rcount.divisors(n):
        if e % 3 and e > 1:
            acc |= rcount.badset(C, e)
    return int((acc & (s10 != 0)).sum())


while time.time() - t0 < secs:
    K = rng.choice([3, 4]); m = rng.choice([5, 5, 5, 35]); n = 3 ** K * m
    # X_8 = 0 modulo 3 as (4,2,2) at a level l8 >= 2 (four pairs), P = 1, P' = 2 modulo 3 (two elements each)
    l8 = rng.randint(2, K)
    d8 = rng.sample([0, 1, 2], 3)
    x8 = [d8[0] * 3 ** (l8 - 1)] * 4 + [d8[1] * 3 ** (l8 - 1)] * 2 + [d8[2] * 3 ** (l8 - 1)] * 2
    hi = [rng.randrange(3 ** (K - 1)) for _ in range(2)]
    X3 = x8 + [1 + 3 * hi[0]] * 2 + [2 + 3 * hi[1]] * 2
    kind = rng.random()
    cl = list(range(5)); rng.shuffle(cl)
    if kind < 0.35:      # X_8 u P and X_8 u P' each (2,2,2,2,2): P and P' in the fifth class, by pairs
        r5 = [cl[0], cl[0], cl[1], cl[1], cl[2], cl[2], cl[3], cl[3], cl[4], cl[4], cl[4], cl[4]]
    elif kind < 0.6:     # the referee's kind: single elements of X_8 and of P, P' across two classes
        r5 = [cl[0], cl[0], cl[1], cl[1], cl[2], cl[2], cl[3], cl[4], cl[3], cl[4], cl[3], cl[4]]
    elif kind < 0.8:     # only one of the two unions is a full group
        r5 = [cl[0], cl[0], cl[1], cl[1], cl[2], cl[2], cl[3], cl[3], cl[4], cl[4], cl[rng.randrange(4)], cl[rng.randrange(4)]]
    else:
        r5 = [rng.randrange(5) for _ in range(12)]
    if rng.random() < 0.2:
        r5[rng.randrange(12)] = rng.randrange(5)
    perm8 = list(range(8)); rng.shuffle(perm8)
    r5 = [r5[perm8[i]] for i in range(8)] + r5[8:]
    r7 = [rng.choice([0, 0, 0, 1, 2]) for _ in range(12)]

    def el(r3, a5, a7):
        return next(x for x in range(r3, n, 3 ** K) if x % 5 == a5 and (m % 7 or x % 7 == a7))
    X = [el(X3[i], r5[i], r7[i]) for i in range(12)]
    jX = rpairs.split_level(n, X)
    cX = rpairs.classes(n, X, jX)
    if jX != 1 or [len(c) for c in cX] != [8, 2, 2]:
        continue
    tx = rpairs.tables(n, X)
    II = np.zeros(4096, dtype=bool)
    for d in rcount.divisors(n):
        if rcount.v3(d) == jX:
            II |= tx[d]
    nII = int((II & (sx != 0)).sum())
    nA = np10(n, [X[i] for i in cX[0] + cX[1]]); nB = np10(n, [X[i] for i in cX[0] + cX[2]])
    nX += 1; n114 += nII > 112
    if nII > 114:
        fails.append(("|II(X) minus F_0| > 114", n, X, nII))
    if nII > 112 and (nA == 0 or nB == 0):
        fails.append(("R1264's sentence", n, X, nII, nA, nB))
    # partners
    for _ in range(3):
        lY = rng.randint(1, K)
        dy = rng.sample([0, 1, 2], 3)
        base = rng.randrange(3 ** (lY - 1)) if lY > 1 else 0
        Y3 = [base + dy[0] * 3 ** (lY - 1)] * 4 + [base + dy[1] * 3 ** (lY - 1)] * 2 + [base + dy[2] * 3 ** (lY - 1)] * 2
        c5 = rng.randrange(5)
        y5 = [c5] * 8 if rng.random() < 0.7 else [rng.randrange(5) for _ in range(8)]
        Y = [el(Y3[i], y5[i], 0) for i in range(8)]
        R = rpairs.analyse(n, X, Y, tx=tx)
        nP += 1
        if R['Pi'] > 11152 or (R['NpX'] == 0 and R['Pi'] > 10988):
            fails.append(("LEMMA", n, X, Y, R['Pi'], R['NpX']))
        if R['NpX'] == 0:
            nempty += 1
            if nA == 0 or nB == 0:
                nclause += 1
                if R['Pi'] > 10896:
                    fails.append(("the added clause", n, X, Y, R['Pi'], nA, nB))
        key = (R['NpX'] > 0, nA > 0 and nB > 0)
        if key not in big or R['Pi'] > big[key][0]:
            big[key] = (R['Pi'], n, X, Y, nII)
print("seed %d: %d classes X of first split (8,2,2), %d of them with |II(X) minus F_0| > 112; %d pairs, %d with N'(X) empty, %d of these under the hypothesis of the added clause; failures: %d"
      % (seed, nX, n114, nP, nempty, nclause, len(fails)))
for key in sorted(big):
    v = big[key]
    print("   N'(X) %s, both unions of ten with a signing in N': %s: largest |Pi| met %d (|II(X) minus F_0| = %d) at Z_%d, X = %s, Y = %s"
          % ("not empty" if key[0] else "empty", "yes" if key[1] else "no", v[0], v[4], v[1], v[2], v[3]))
for f in fails[:10]:
    print("   FAIL", f)
print("%d s" % (time.time() - t0))
