# Tests of Lemma F86, Lemma III1086, Fact W8 and of the numbers taken from Lemmas L10, L622, L8, L6/K6
# on triples (X, Y, Z) of ten, eight and six elements.  Exact (integer forms).
# usage: t_iii86.py MODULUS SEED COUNT [kind]
import sys, random, itertools
import numpy as np
from lib86 import *
n = int(sys.argv[1]); seed = int(sys.argv[2]); count = int(sys.argv[3]); kind = sys.argv[4] if len(sys.argv) > 4 else 'tree'
rng = random.Random(seed)
a3 = v3(n); q3 = 3 ** a3; mfree = n // q3
DIVS = exactn.divisors(n)
LEV = {d: v3(d) for d in DIVS}
EOFD = {d: d // 3 ** v3(d) for d in DIVS}
L10 = {(9,1): (0, 0, 0), (8,2): (16, 140, 156), (7,3): (36, 0, 56), (6,4): (12, 120, 132), (5,5): (32, 4, 64),
       (8,1,1): (26, 110, 0), (7,2,1): (0, 110, 0), (6,3,1): (24, 110, 0), (5,4,1): (20, 110, 0), (6,2,2): (38, 110, 88),
       (5,3,2): (28, 110, 32), (4,4,2): (32, 110, 72), (4,3,3): (36, 110, 24)}
W8 = {(6,2): 40, (4,4): 36, (6,1,1): 30, (4,2,2): 24, (5,3): 20, (3,3,2): 8, (7,1): 0, (5,2,1): 0, (4,3,1): 0}

def gen_tree(k, a):
    """k residues modulo 3^a from a random tree of classes"""
    out = []
    def rec(cnt, level, prefix):
        if cnt == 1 or level > a:
            out.extend([prefix] * cnt); return
        r = rng.random()
        stay = 0.75 if cnt == 2 else (0.35 if cnt <= 4 else 0.25)
        if r < stay:
            rec(cnt, level + 1, prefix + rng.randrange(3) * 3 ** (level - 1)); return
        # split into 2 or 3 parts
        if cnt >= 3 and rng.random() < 0.6:
            for _ in range(50):
                x = rng.randint(1, cnt - 2); y = rng.randint(1, cnt - x - 1); z = cnt - x - y
                if rng.random() < 0.5 or (x % 2 == 0 and y % 2 == 0): break
            parts = [x, y, z]
        else:
            x = rng.randint(1, cnt - 1)
            if rng.random() < 0.5 and cnt % 2 == 0: x = 2 * rng.randint(1, cnt // 2 - 1) if cnt > 2 else 1
            parts = [x, cnt - x]
        digs = rng.sample(range(3), len(parts))
        for pt, dg in zip(parts, digs):
            rec(pt, level + 1, prefix + dg * 3 ** (level - 1))
    rec(k, 1, 0)
    return out
def free_part(k, r3s):
    """residues modulo mfree for the k elements (equal residues modulo 3^a get equal free parts often)"""
    if mfree == 1: return [0] * k
    mode = rng.random()
    if mode < 0.3: return [0] * k
    if mode < 0.55 and k == 10 and mfree % 5 == 0:
        base = [0, 1, 2, 3, 4] * 2; rng.shuffle(base)
        return [ (b * (mfree // 5)) % mfree if rng.random() < 0.8 else b for b in base]
    pool = [rng.randrange(mfree) for _ in range(rng.choice([2, 3, 5]))]
    cache = {}
    res = []
    for r in r3s:
        if r not in cache or rng.random() < 0.3: cache[r] = rng.choice(pool)
        res.append(cache[r])
    return res
def gen(k):
    r3s = gen_tree(k, a3)
    fr = free_part(k, r3s)
    return [crt(r, f, q3, mfree) for r, f in zip(r3s, fr)]

def analyse(K):
    m = len(K); bt = badtable(K, n, DIVS)
    S = signs(m); sm = S.sum(axis=1)
    mask = np.zeros(1 << m, dtype=np.int64)
    for i, d in enumerate(DIVS): mask |= bt[d].astype(np.int64) << i
    return bt, sm, mask
LEVBITS = {}
for v in range(0, a3 + 1):
    LEVBITS[v] = sum(1 << i for i, d in enumerate(DIVS) if LEV[d] == v)
WIT = [(1 << i, 1 << DIVS.index(EOFD[d])) for i, d in enumerate(DIVS) if LEV[d] >= 1]
def is_wit(common):
    for bd, be in WIT:
        if common & bd and not common & be: return True
    return False
stats = {'triples': 0, 'max': 0, 'max0': 0, 'np>0': 0, 'maxA': 0, 'maxB': 0, 'maxC': 0}
def one(X, Y, Z, verbose=False):
    jX, jY, jZ = split_level(X, n), split_level(Y, n), split_level(Z, n)
    INF = 99
    jXv = jX if jX else INF; jYv = jY if jY else INF; jZv = jZ if jZ else INF
    btX, sX, mX = analyse(X); btY, sY, mY = analyse(Y); btZ, sZ, mZ = analyse(Z)
    levels = range(1, a3 + 1)
    def badlev(mask, v): return (mask & LEVBITS[v]) != 0
    # ---- X
    alpha = {v: int(badlev(mX, v).sum()) for v in levels}
    Nprime = (badlev(mX, 0)) & (sX != 0); npr = int(Nprime.sum())
    assert npr <= 2
    OX = (mX != 0) & (sX != 0)
    mu = np.full(len(mX), INF)
    for v in reversed(list(levels)):
        if v >= jXv: mu[badlev(mX, v)] = v
    Ostar = OX & (mu < INF)
    tX = three_split(X, n)
    for v in levels:
        if v < jXv: assert alpha[v] <= 252 + npr, ('alpha below', X)
    if jX:
        o, a2, m_ = L10[tX]
        assert int(Ostar.sum()) <= o, ('ostar', X, tX, int(Ostar.sum()))
        assert alpha[jX] <= a2, ('aII', X, tX)
        for v in levels:
            if v > jX: assert alpha[v] <= m_, ('mX', X, tX, v, alpha[v])
        if tX == (7, 3):
            cl3 = [c for c in classes_at(X, jX) if len(c) == 3][0]; j3 = split_level([X[i] for i in cl3], n)
            for v in levels:
                if v >= jX and v != j3: assert alpha[v] == 0, ('(7,3)', X)
        if tX == (6, 2, 2):
            cl6 = [c for c in classes_at(X, jX) if len(c) == 6][0]; X6 = [X[i] for i in cl6]
            j6 = split_level(X6, n); bt6, s6, m6 = analyse(X6); O6 = (m6 != 0) & (s6 != 0)
            lev6 = sorted(set(v for v in range(0, a3 + 1) if (badlev(m6, v) & O6).any()))
            assert len(lev6) <= 1
            assert int((Ostar & (mu == jX)).sum()) <= 30
            if lev6:
                v6 = lev6[0]; assert int((Ostar & (mu > jX)).sum()) <= 8 and ((mu[Ostar] == jX) | (mu[Ostar] == v6)).all()
            else:
                assert int((Ostar & (mu > jX)).sum()) == 0
            for v in levels:
                if v > jX:
                    if j6 is None or v < j6: assert alpha[v] <= 80
                    elif lev6: assert alpha[v] <= (40 if v == lev6[0] else 32), ('L622', X, v, alpha[v])
                    else: assert alpha[v] <= 48
    else:
        assert int(Ostar.sum()) == 0
    # ---- Y
    OY = (mY != 0) & (sY != 0)
    assert not (badlev(mY, 0) & (sY != 0)).any()            # N of eight elements lies in F_0
    assert int(OY.sum()) <= 8
    aY = np.full(len(mY), -1)
    for i in np.flatnonzero(OY):
        ls = [v for v in levels if mY[i] & LEVBITS[v]]
        assert len(ls) == 1 and ls[0] >= jYv, ('level of O(Y)', Y)
        aY[i] = ls[0]
    zY = {v: int((badlev(mY, v) & (sY == 0)).sum()) for v in levels}
    def ZBYset(w):
        r = np.zeros(len(mY), dtype=bool)
        for v in levels:
            if v >= w: r |= badlev(mY, v)
        return r & (sY == 0)
    tY = three_split(Y, n)
    if OY.any():
        mYl = int(aY[OY].min())
        assert int(ZBYset(mYl).sum()) <= 24, ('L8 24', Y)
        if tY == (6, 2): assert int(OY.sum()) <= 4
    WY = int(ZBYset(jYv).sum()) if jY else 0
    if jY:
        assert WY <= W8[tY], ('W8', Y, tY, WY)
        assert WY <= 40
        if OY.any() and tY != (6, 2): assert WY <= 24, ('W8 with O', Y, tY, WY)
        stats.setdefault(('W8', tY), 0); stats[('W8', tY)] = max(stats[('W8', tY)], WY)
    wYb = 0 if not jY else (40 if (tY == (6, 2) or not OY.any()) else 24)
    # ---- Z
    OZ = (mZ != 0) & (sZ != 0)
    assert int(OZ.sum()) <= 2
    vZ = INF
    if OZ.any():
        ls = sorted(set(v for i in np.flatnonzero(OZ) for v in range(0, a3 + 1) if mZ[i] & LEVBITS[v]))
        assert len(ls) == 1 and ls[0] >= jZv; vZ = ls[0]
    zZ = {v: int((badlev(mZ, v) & (sZ == 0)).sum()) for v in levels}
    def ZBZset(w):
        r = np.zeros(len(mZ), dtype=bool)
        for v in levels:
            if v >= w: r |= badlev(mZ, v)
        return r & (sZ == 0)
    for v in levels:
        assert zZ[v] <= (8 if (OZ.any() and v >= vZ) else 20)
        assert int(ZBZset(v).sum()) <= (8 if (OZ.any() and v >= vZ) else 20)
    # ---- the triples, by groups of signings with one set of divisors and one "sum 0 or not"
    def groups(mask, s, extra):
        g = {}
        for i in range(len(mask)):
            if mask[i] == 0: continue
            key = (int(mask[i]), bool(s[i] == 0), extra[i])
            g[key] = g.get(key, 0) + 1
        return g
    gX = groups(mX, sX, [int(mu[i]) if Ostar[i] else (-1 if Nprime[i] else -2) for i in range(len(mX))])
    gY = groups(mY, sY, [int(aY[i]) for i in range(len(mY))])
    gZ = groups(mZ, sZ, [0] * len(mZ))
    TA = TB = TC = 0
    for (mx, zx, ex), cx in gX.items():
        for (my, zy, ey), cy in gY.items():
            cxy = mx & my
            if not cxy: continue
            for (mz, zz, ez), cz in gZ.items():
                if zx and zy and zz: continue
                if is_wit(cxy & mz):
                    if not zy: TA += cx * cy * cz
                    elif not zz: TB += cx * cy * cz
                    else: TC += cx * cy * cz
    T = TA + TB + TC
    # ---- Lemma F86 with the actual numbers
    bA = sum(alpha[int(aY[i])] * (zZ[int(aY[i])] + (int(OZ.sum()) if int(aY[i]) == vZ else 0)) for i in np.flatnonzero(OY))
    bB = int(OZ.sum()) * alpha[vZ] * zY[vZ] if OZ.any() else 0
    bC = 0
    for i in np.flatnonzero(Ostar):
        w = int(mu[i]); bC += int(ZBYset(w).sum()) * int(ZBZset(w).sum())
    t2 = npr * 8 * zY[vZ] if (OZ.any() and vZ < jXv) else 0
    t3 = npr * WY * 20 if (jY and jYv < jXv) else 0
    assert TA <= bA, ('T_A', X, Y, Z, TA, bA)
    assert TB <= bB, ('T_B', X, Y, Z, TB, bB)
    assert TC <= bC + t2 + t3, ('T_C', X, Y, Z, TC, bC, t2, t3)
    # clause (once) of Lemma F86 (referee r1086a's): if O(Z) is not empty and j_Y <= v_Z < j_X the two brackets together read n'*20*w_Y
    once_case = bool(OZ.any() and jY and jYv <= vZ < jXv)
    br_once = npr * 20 * WY if once_case else t2 + t3
    assert TC <= bC + br_once, ('T_C, clause (once)', X, Y, Z, TC, bC, br_once)
    assert T <= 61376, ('61376', X, Y, Z, T)
    if once_case and npr: stats['once in play'] = stats.get('once in play', 0) + 1
    if npr and T > 60176: stats['above 60176'] = stats.get('above 60176', 0) + 1
    assert T <= 61472, ('61472', X, Y, Z, T)
    if npr == 0: assert T <= 60176, ('60176', X, Y, Z, T)
    stats['triples'] += 1; stats['max'] = max(stats['max'], T)
    if npr == 0: stats['max0'] = max(stats['max0'], T)
    else: stats['np>0'] += 1; stats['maxnp'] = max(stats.get('maxnp', 0), T)
    stats['maxA'] = max(stats['maxA'], TA); stats['maxB'] = max(stats['maxB'], TB); stats['maxC'] = max(stats['maxC'], TC)
    if verbose:
        print('X', X, tX, 'Y', Y, tY, 'Z', Z, three_split(Z, n)); print('  T = %d = %d + %d + %d (A, B, C); frame %d + %d + %d + %d + %d (the brackets counted once: %d); n\' = %d' % (T, TA, TB, TC, bA, bB, bC, t2, t3, br_once, npr))
    return T
if kind == 'built':
    # the order of the tree's number: j_X = 1 < a_Y = 2 < v_6 = 3 < v_Z = 4, on Z_81
    assert n % 81 == 0
    X = [0, 0, 9, 9, 18, 18, 1, 1, 2, 2]          # (6,2,2) at level 1, its class of six (2,2,2) at level 3
    Y = [0, 0, 0, 0, 3, 3, 6, 6]                  # (4,2,2) at level 2
    Z = [0, 0, 27, 27, 54, 54]                    # (2,2,2) at level 4
    T = one(X, Y, Z, True); assert T == 60176; print('ASSERTED: the built triple has exactly 60176')
    # the order a_Y < j_X: Y first
    X = [0, 0, 27, 27, 54, 54, 3, 3, 6, 6]; Y = [0, 0, 0, 0, 1, 1, 2, 2]; Z = [0, 0, 9, 9, 18, 18]
    one(X, Y, Z, True)
    X = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]; Y = [0, 0, 0, 0, 1, 1, 2, 2]; Z = [0, 0, 3, 3, 6, 6]
    one(X, Y, Z, True)
    if n % 405 == 0:
        # triples with N'(X) not empty (ten equal signs bad at 5), the levels of Y and of Z below j_X
        def mk(r3, r5): return [crt(a, b, q3, mfree) for a, b in zip(r3, [(x * (mfree // 5)) % mfree if False else x for x in r5])]
        assert mfree == 5
        X3 = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]; X5 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
        Y3 = [0, 0, 0, 0, 1, 1, 2, 2]; Z3 = [0, 0, 3, 3, 6, 6]
        for (Y5, Z5, name) in (([0] * 8, [0] * 6, 'Y, Z = 0 modulo 5'), ([0, 1, 2, 2, 0, 1, 0, 1], [0] * 6, 'Y with slices 1 - y at 5'),
                               ([0] * 8, [0, 1, 0, 1, 0, 1], 'Z with slices 1 - y at 5'), ([0, 1, 2, 2, 0, 1, 0, 1], [0, 1, 0, 1, 0, 1], 'both')):
            print(name)
            one(mk(X3, X5), mk(Y3, Y5), mk(Z3, Z5), True)
        assert stats['np>0'] >= 4
elif kind == 'given':
    # one triple from the command line: ... given X Y Z (residues, comma separated)
    X, Y, Z = ([int(x) for x in a.split(',')] for a in sys.argv[5:8])
    one(X, Y, Z, True)
elif kind == 'family2':
    # on Z_1215: X = (6,2,2) with its class of six (2,2,2), five pairs in the five classes of 5 (N'(X) not empty);
    # Y = (4,2,2), Z = (2,2,2); all orders of the four levels among 1..5; for Y the residues at 5 of referee r1086a's
    # triple (0,1,0,0 on the class of four, 0,1 on each pair) or all 0; for Z all 0 or 0,1 on each pair.
    assert n == 1215
    import itertools
    q = lambda l: 3 ** (l - 1)
    def mk(r3, r5): return [crt(a, b, q3, mfree) for a, b in zip(r3, r5)]
    best = {}
    for jX, v6, aY, vZ in itertools.product(range(1, 6), repeat=4):
        if not jX < v6: continue
        X = mk([0, 0, q(v6), q(v6), 2 * q(v6), 2 * q(v6), q(jX), q(jX), 2 * q(jX), 2 * q(jX)], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4])
        for yn, Y5 in (('Y of the referee', [0, 1, 0, 0, 0, 1, 0, 1]), ('Y = 0 at 5', [0] * 8)):
            for zn, Z5 in (('Z = 0 at 5', [0] * 6), ('Z with 0, 1 on each pair', [0, 1, 0, 1, 0, 1])):
                Y = mk([0, 0, 0, 0, q(aY), q(aY), 2 * q(aY), 2 * q(aY)], Y5); Z = mk([0, 0, q(vZ), q(vZ), 2 * q(vZ), 2 * q(vZ)], Z5)
                T = one(X, Y, Z)
                key = (yn, zn)
                if T > best.get(key, (0,))[0]: best[key] = (T, (jX, v6, aY, vZ))
                if T >= 60576: stats.setdefault('orders with 60576 or more (j_X, v_6, a_Y, v_Z)', []).append((jX, v6, aY, vZ))
    for key in best: print('  %s, %s: the largest |T| = %d, first at (j_X, v_6, a_Y, v_Z) = %s' % (key[0], key[1], best[key][0], best[key][1]))
else:
    for t in range(count):
        X, Y, Z = gen(10), gen(8), gen(6)
        one(X, Y, Z)
print('Z_%d seed %d kind %s:' % (n, seed, kind), {k: v for k, v in stats.items() if not isinstance(k, tuple)})
print('  largest number of signings of sum 0 of Y bad at a level >= j_Y, by the 3-split of Y:', {k[1]: v for k, v in stats.items() if isinstance(k, tuple)})
print('  every assertion held')
