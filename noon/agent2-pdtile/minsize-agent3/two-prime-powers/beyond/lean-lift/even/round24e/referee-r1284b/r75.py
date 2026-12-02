# r75.py seed seconds -- pairs (X, Y) with X of first split (7,5), counted from the definition (rpairs.analyse), against the clause
# of Statement 1 for (7,5) in case (C3) as revised, and against every step of its new proof:
#   the premise: every signing of III(X) minus F_0(X) has a part on X_5 with five equal signs (kind N) or with sum +-3 (kind S);
#       a_N <= 56 and a_N + a_S <= 128; |II(X) minus F_0(X)| <= 16; the signings of sum +-3 of X_5 number at most 6 and have one level v_5;
#   in case (C3): the pairs of type B without a common d with v = j_X number at most 70 a_N + M_Y a_S in sub-case (iii);
#       type A at most 168 |O(Y)|; no pair of type B1;
#       |Pi| <= 5488 in sub-case (i), 10080 in (ii), 5040 + 72 M_Y + 168 |O(Y)| in (iii) (the pair's own numbers), and the number of the
#       first split of Y there: 8592, 8112, 6816, 6384, 6336, 6048 for (6,2), (4,2,2), (5,3), (6,1,1), (3,3,2), (4,3,1).
# Failures are collected and printed.
import sys, time, random
import numpy as np
import rcount, rpairs

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
SUB = {(6, 2): 8592, (4, 2, 2): 8112, (5, 3): 6816, (6, 1, 1): 6384, (3, 3, 2): 6336, (4, 3, 1): 6048}
sx = 12 - 2 * rcount.popc(np.arange(4096))
sy = 8 - 2 * rcount.popc(np.arange(256))


def tree(size, lev, K, forced=None, flev=None, pstop=0.3):
    """residues modulo 3^K of `size` elements that agree below level lev (digits of the levels lev+1..K drawn by a random tree);
    forced: sizes of the split at the level flev"""
    out = [0] * size
    groups = [list(range(size))]
    for l in range(lev + 1, K + 1):
        ng = []
        for g in groups:
            if forced is not None and l == flev and len(g) == size:
                parts = []; pos = 0
                gg = list(g); rng.shuffle(gg)
                for s in forced:
                    parts.append(gg[pos:pos + s]); pos += s
            elif len(g) == 1 or rng.random() < pstop or (forced is not None and l < flev and len(g) == size):
                parts = [g]
            else:
                gg = list(g); rng.shuffle(gg)
                k = rng.choice([2, 3, 3])
                cuts = sorted(rng.sample(range(1, len(gg)), min(k - 1, len(gg) - 1)))
                parts = [gg[a:b] for a, b in zip([0] + cuts, cuts + [len(gg)])]
            digs = rng.sample([0, 1, 2], len(parts))
            for p, dg in zip(parts, digs):
                for u in p:
                    out[u] += dg * 3 ** (l - 1)
                ng.append(p)
        groups = ng
    return out


def gen():
    m = rng.choice([1, 1, 5, 5, 5, 7, 35])
    K = rng.choice([3, 4, 4, 5]) if m == 1 else rng.choice([3, 4])
    n = 3 ** K * m
    # X: first split (7,5) at level 1
    k7 = rng.random()
    f7 = (5, 1, 1) if k7 < 0.5 else ((3, 2, 2) if k7 < 0.6 else None)
    l7 = rng.randint(2, K)
    X7 = tree(7, 1, K, forced=f7, flev=l7 if f7 else None, pstop=0.5)
    k5 = rng.random()
    f5 = (3, 1, 1) if k5 < 0.7 else None
    l5 = (l7 if (f7 and rng.random() < 0.6) else rng.randint(2, K))
    X5 = [1 + x for x in tree(5, 1, K, forced=f5, flev=l5 if f5 else None, pstop=0.5)]
    X3 = X7 + X5
    # Y: a forced first split at a level
    spY = rng.choice([(6, 2), (6, 2), (4, 2, 2), (4, 2, 2), (5, 3), (3, 3, 2), (6, 1, 1), (4, 3, 1)])
    lY = rng.randint(1, K - 1) if spY == (6, 2) else rng.randint(2, K)
    # the pairs of Y: with probability 1/2 the elements come in equal pairs where the split allows
    Y3 = tree(8, 0, K, forced=spY, flev=lY, pstop=0.4)
    if rng.random() < 0.6:
        cl = {}
        for i, y in enumerate(Y3):
            cl.setdefault(y % 3 ** lY, []).append(i)
        for c in cl.values():
            if len(c) in (2, 4, 6):
                # make the class two, or pairs
                for a in range(0, len(c), 2):
                    Y3[c[a + 1]] = Y3[c[a]]
                if len(c) == 6 and rng.random() < 0.7 and lY < K:
                    # the class of six as (2,2,2) at a higher level
                    lv = rng.randint(lY + 1, K)
                    base = Y3[c[0]] % 3 ** (lv - 1)
                    for t in range(3):
                        val = base + t * 3 ** (lv - 1)
                        Y3[c[2 * t]] = val; Y3[c[2 * t + 1]] = val
                if len(c) == 4 and rng.random() < 0.5:
                    for a in c:
                        Y3[a] = Y3[c[0]]
    if m == 1:
        return n, X3, Y3

    def lift(r3, rm):
        return next(x for x in range(r3, n, 3 ** K) if x % m == rm)
    k = rng.random()
    if k < 0.5 and m % 5 == 0:
        r5 = [rng.randrange(5) for _ in range(7)] + rng.sample(range(5), 5)
    else:
        r5 = [rng.choice([0, 0, 1, 2]) for _ in range(12)]
    rmX = []
    for i in range(12):
        parts = []
        if m % 5 == 0:
            parts.append((r5[i] % 5, 5))
        if m % 7 == 0:
            parts.append((rng.choice([0, 0, 0, 1, 2, 3]), 7))
        r = 0; mod = 1
        for a, q in parts:
            r = next(x for x in range(r, mod * q, mod) if x % q == a); mod *= q
        rmX.append(r)
    cy = rng.randrange(m)
    rmY = [cy if rng.random() < 0.8 else rng.randrange(m) for _ in range(8)]
    return n, [lift(X3[i], rmX[i]) for i in range(12)], [lift(Y3[i], rmY[i]) for i in range(8)]


def levels(tab, k):
    return set(rcount.v3(d) for d, b in tab.items() if b[k])


cnt = 0; inC3 = 0; fails = []
bycase = {}
maxAN = 0; maxAS = 0; maxsum = 0; withAN = 0
while time.time() - t0 < secs:
    n, X, Y = gen()
    jX = rpairs.split_level(n, X)
    if jX is None:
        continue
    cX = rpairs.classes(n, X, jX)
    if [len(c) for c in cX] != [7, 5]:
        continue
    R = rpairs.analyse(n, X, Y)
    cnt += 1
    tx, ty = R['tx'], R['ty']
    ds = rcount.divisors(n)
    # ---- the premise
    II = np.zeros(4096, dtype=bool); III = np.zeros(4096, dtype=bool)
    for d in ds:
        v = rcount.v3(d)
        if v == jX:
            II |= tx[d]
        elif v > jX:
            III |= tx[d]
    IIo = II & (sx != 0); IIIo = III & (sx != 0)
    i5 = cX[1]
    idx = np.nonzero(IIIo)[0]
    s5 = np.zeros(len(idx), dtype=np.int64)
    for i in i5:
        s5 += 1 - 2 * ((idx >> i) & 1)
    aN = int((np.abs(s5) == 5).sum()); aS = int((np.abs(s5) == 3).sum())
    if aN + aS != len(idx):
        fails.append(("a signing of III(X) minus F_0 whose part on X_5 is of neither kind", n, X))
    if aN > 56 or aN + aS > 128:
        fails.append(("premise a_N <= 56, a_N + a_S <= 128", n, X, aN, aS))
    if int(IIo.sum()) > 16:
        fails.append(("|II(X) minus F_0| > 16", n, X, int(IIo.sum())))
    maxAN = max(maxAN, aN); maxAS = max(maxAS, aS); maxsum = max(maxsum, aN + aS); withAN += aN > 0
    # ---- X_5: the signings of sum +-3 and their level
    X5 = [X[i] for i in i5]
    t5 = {d: rcount.badset(X5, d) for d in ds}
    s5all = 5 - 2 * rcount.popc(np.arange(32))
    b5 = np.zeros(32, dtype=bool)
    for d in ds:
        b5 |= t5[d]
    S5 = [k for k in range(32) if b5[k] and abs(s5all[k]) == 3]
    if (b5 & (np.abs(s5all) == 1)).any() or len(S5) > 6:
        fails.append(("X_5: a bad signing of sum +-1, or more than 6 of sum +-3", n, X5))
    l5 = set()
    for k in S5:
        l5 |= levels(t5, k)
    if S5 and len(l5) != 1:
        fails.append(("the signings of sum +-3 of X_5 have not one level", n, X5, l5))
    # ---- Y
    jY = R['jY']
    OY = [k for k in range(256) if sy[k] != 0 and any(ty[d][k] for d in ds)]
    if not OY:
        continue
    levY = set()
    for k in OY:
        levY |= levels(ty, k)
    if min(levY) <= jX:
        continue
    inC3 += 1
    cY = rpairs.classes(n, Y, jY); spY = tuple(len(c) for c in cY)
    MY = np.zeros(256, dtype=bool)
    for d in ds:
        if rcount.v3(d) >= jY:
            MY |= ty[d]
    MY = int((MY & (sy == 0)).sum())
    o = len(OY)
    if R['B1'] != 0:
        fails.append(("a pair of type B1 in case (C3)", n, X, Y))
    if R['A'] > 168 * o:
        fails.append(("type A > 168 |O(Y)|", n, X, Y, R['A'], o))
    # type B pairs without a common d with v = j_X
    Pi = R['PiM']
    atj = np.zeros((4096, 256), dtype=bool)
    for d in ds:
        v = rcount.v3(d)
        if v == jX:
            atj |= np.outer(tx[d], ty[d]) & ~np.outer(tx[d // 3 ** v], ty[d // 3 ** v])
    Brest = int((Pi & (sy == 0)[None, :] & ~atj).sum())
    if not S5:
        sub = '(i)'; bound = 5488
    elif min(l5) < jY:
        sub = '(ii)'; bound = 10080
    else:
        sub = '(iii) ' + str(spY)
        bound = 5040 + 72 * MY + 168 * o
        if Brest > 70 * aN + MY * aS:
            fails.append(("type B without a common d with v = j_X > 70 a_N + M_Y a_S", n, X, Y, Brest, aN, aS, MY))
        if spY not in SUB or bound > SUB[spY]:
            fails.append(("the pair's own number is above the number of the first split of Y", n, X, Y, spY, bound))
    if R['Pi'] > bound:
        fails.append(("CASE NUMBER", sub, n, X, Y, R['Pi'], bound))
    if R['Pi'] > 10080:
        fails.append(("(7,5) above 10080", n, X, Y, R['Pi']))
    r = bycase.setdefault(sub, [0, -1, None, None])
    r[0] += 1
    if R['Pi'] > r[1]:
        r[1] = R['Pi']; r[2] = bound; r[3] = (n, X, Y, aN, aS, MY, o)
print("seed %d: %d pairs (X, Y) with X of first split (7,5) counted from the definition; %d of them in case (C3); failures: %d" % (seed, cnt, inC3, len(fails)))
print("   the premise: largest a_N met %d, largest a_S met %d, largest a_N + a_S met %d; classes X with a_N > 0: %d" % (maxAN, maxAS, maxsum, withAN))
for sub in sorted(bycase):
    r = bycase[sub]
    print("   sub-case %s: %d pairs; largest |Pi| met %d, the number of that pair %d; at %s" % (sub, r[0], r[1], r[2], r[3]))
for f in fails[:10]:
    print("   FAIL", f)
print("%d s" % (time.time() - t0))
