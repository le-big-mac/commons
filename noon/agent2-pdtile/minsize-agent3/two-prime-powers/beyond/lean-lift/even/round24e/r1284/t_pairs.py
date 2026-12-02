"""R1284: test of Lemma A128 (the pairs of a class of twelve and a class of eight) and of the facts it uses, by exact
counts.  (R1084's t_pairs.py, round22/r1084/, with twelve for ten: its generator of trees and its frame; the case list
and the assertions are those of my Lemma A128.)
For multisets X (twelve elements), Y (eight elements) of Z_n the set Pi(X, Y) is counted from the definition
(r1284lib.pairs) and held against the number of its case in the proof.  ASSERTED for every (X, Y):
  |N'(X)| in {0, 4, 6, 8} (Lemma N12);
  |II(X) \\ F_0| and |III(X) \\ F_0| <= the two columns of T12's Theorem A for the 3-split of X; |O*(X)| <= their sum;
  |II(X)| <= 924 + |N'(X)| (R1264's Fact II12);
  |O(Y)| <= 8 and every signing of O(Y) is bad at divisors of ONE exponent of 3, which is >= j_Y (Lemma L8);
  |W(Y)| <= 24 (R1084's Fact W8), and R1084's Remark W (1): every (kappa, d) of the definition of W(Y) has v_3(d) a
  level of O(Y), or Y is (6,1,1) and v_3(d) = j_Y;
  in case (C3): no pair of type B has a common d with v_3(d) < j_X;
  |Pi| <= the number of the case: C1; C2 by the 3-split of Y; C3 by the 3-split of X, with the sub-cases of (8,2,2),
  (6,4,2), (7,5); C3';
  |Pi| <= 11152, and |Pi| <= 10988 if N'(X) is empty; and |Pi| <= 10896 unless N'(X) is not empty or X is (8,2,2)
  with |II(X) \\ F_0| > 112.
usage: t_pairs.py family seed seconds     family: tree | tree5 | tree7 | forced | forced5 | small | top | top5 | x75"""
import sys, random, time
import numpy as np
import r1284lib as L

# T12's Theorem A: (II \ F_0, III \ F_0) by the 3-split
T12 = {(12,): (0, 0), (11, 1): (0, 0), (10, 2): (4, 80), (9, 3): (0, 126), (8, 4): (0, 48), (7, 5): (16, 128), (6, 6): (0, 84),
       (10, 1, 1): (92, 0), (9, 2, 1): (0, 0), (8, 3, 1): (78, 0), (8, 2, 2): (114, 32), (7, 4, 1): (70, 0), (7, 3, 2): (26, 72),
       (6, 5, 1): (80, 0), (6, 4, 2): (120, 24), (6, 3, 3): (78, 48), (5, 5, 2): (32, 64), (5, 4, 3): (80, 60), (4, 4, 4): (130, 0)}
NB = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96, 10: 292, 11: 344}
ZTAB = {(4, 2, 2): 24, (6, 2): 16, (5, 3): 6, (4, 3, 1): 0, (3, 3, 2): 4}
OTAB = {(4, 2, 2): 8, (6, 2): 4, (5, 3): 8, (6, 1, 1): 8, (4, 3, 1): 6, (3, 3, 2): 6}
C2TAB = {(4, 2, 2): 10896, (6, 2): 6032, (5, 3): 8268, (6, 1, 1): 7392, (4, 3, 1): 5544, (3, 3, 2): 6128}
for k_, z_ in ZTAB.items(): assert C2TAB[k_] == OTAB[k_] * 924 + z_ * 146
assert C2TAB[(6, 1, 1)] == 8 * 924
C3TAB = {}
for sp_, (a_, b_) in T12.items():
    if len(sp_) == 1: continue
    m_ = 1
    for c_ in sp_: m_ *= NB[c_]
    C3TAB[sp_] = 8 * m_ + 70 * (a_ + b_)
assert C3TAB[(4, 4, 4)] == 10828 and C3TAB[(5, 4, 3)] == 10568 and C3TAB[(10, 2)] == 10552 and C3TAB[(9, 3)] == 10356
assert C3TAB[(8, 2, 2)] == 12716 and C3TAB[(6, 4, 2)] == 12192 and C3TAB[(7, 5)] == 11872
C3TAB[(8, 2, 2)] = 10988; C3TAB[(6, 4, 2)] = 10896; C3TAB[(7, 5)] = 10752
assert max(v for k, v in C3TAB.items() if k not in ((8, 2, 2), (6, 4, 2))) == 10828
SUB822 = {(4, 2, 2): 10988, (6, 2): 10380, (5, 3): 10412, (6, 1, 1): 10220, (4, 3, 1): 9660, (3, 3, 2): 9788}
SUB642 = {(4, 2, 2): 10896, (6, 2): 10320, (5, 3): 10464, (6, 1, 1): 10320, (4, 3, 1): 9840, (3, 3, 2): 9936}
SUB75 = {(4, 2, 2): 10416, (6, 2): 10752, (5, 3): 7392, (6, 1, 1): 6384, (4, 3, 1): 6048, (3, 3, 2): 6720}
MY = {(4, 2, 2): 24, (6, 2): 40, (5, 3): 6, (4, 3, 1): 0, (3, 3, 2): 4}
for k_ in MY:
    assert SUB822[k_] == 114 * 70 + 32 * MY[k_] + OTAB[k_] * 4 * 70
    assert SUB642[k_] == 120 * 70 + 24 * MY[k_] + OTAB[k_] * 12 * 20
    assert SUB75[k_] == min(144 * 70, 72 * 70 + 168 * MY[k_]) + OTAB[k_] * 168
assert SUB822[(6, 1, 1)] == 114 * 70 + 8 * 280 and SUB642[(6, 1, 1)] == 120 * 70 + 8 * 240 and SUB75[(6, 1, 1)] == 72 * 70 + 8 * 168
PARTS = {}


def partitions(s):
    if s not in PARTS:
        out = []
        for a in range(s - 1, 0, -1):
            for b in range(min(a, s - a), 0, -1):
                c = s - a - b
                if c == 0: out.append((a, b))
                elif 0 < c <= b: out.append((a, b, c))
        PARTS[s] = out
    return PARTS[s]


def gen_tree(size, lev, K, rng, pstop=0.25, top=None, toplev=None):
    """offsets (multiples of 3^(lev-1), below 3^K) of `size` elements: a random 3-tree; top: the first split forced"""
    if size == 1 or lev > K: return [0] * size
    if top is None:
        if rng.random() < (pstop if size > 2 else 0.6): return [0] * size
        ps = partitions(size)
        w = [8 if all(x % 2 == 0 for x in p) else 1 for p in ps]
        p = rng.choices(ps, weights=w)[0]
        j = lev
        while j < K and rng.random() < 0.4: j += 1
    else:
        p = top
        if len(p) == 1: return [0] * size
        j = toplev
    res = []
    for dg, s in zip(rng.sample([0, 1, 2], len(p)), p):
        res += [dg * 3 ** (j - 1) + x for x in gen_tree(s, j + 1, K, rng, pstop)]
    return res


def crt(a, pa, b, pb):
    for x in range(a, pa * pb, pa):
        if x % pb == b: return x


YTOPS = [(8,), (7, 1), (6, 2), (5, 3), (4, 4), (6, 1, 1), (5, 2, 1), (4, 3, 1)] + [(4, 2, 2)] * 6 + [(3, 3, 2)] * 2 + [(6, 2)] * 2 + [(5, 3)]


def gen(family, rng):
    q = {'tree': 1, 'forced': 1, 'top': 1, 'x75': 1, 'tree5': 5, 'forced5': 5, 'top5': 5, 'tree7': 7, 'small': rng.choice([1, 1, 5])}[family]
    K = rng.choice([4, 5, 6]) if q == 1 else rng.choice([3, 4, 5]) if q == 5 else rng.choice([3, 4])
    if family == 'x75': K = rng.choice([3, 4])
    n = 3 ** K * q
    if family == 'x75':
        # X of 3-split (7,5) with few levels, so that the levels of the two classes and of Y meet often
        X3 = gen_tree(12, 1, K, rng, top=(7, 5), toplev=1, pstop=0.02)
        Y3 = gen_tree(8, 1, K, rng, top=rng.choice([(4, 2, 2)] * 3 + [(6, 2), (5, 3), (3, 3, 2)]), toplev=rng.randint(1, K - 1), pstop=0.1)
        return n, sorted(X3), sorted(Y3)
    if family == 'small':
        K = rng.choice([3, 4, 5]) if q == 1 else rng.choice([2, 3, 4]); n = 3 ** K * q
        sx = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 5, 6]))]
        sy = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 5]))]
        return n, sorted(rng.choice(sx) for _ in range(12)), sorted(rng.choice(sy) for _ in range(8))
    if family.startswith('forced') or family.startswith('top'):
        tx = rng.choice(list(T12)); ty = rng.choice(YTOPS)
        if family.startswith('top'):
            tx = rng.choice([(8, 2, 2), (6, 4, 2), (7, 5), (4, 4, 4), (8, 2, 2), (6, 4, 2)]); ty = rng.choice([(4, 2, 2)] * 5 + [(6, 2), (5, 3)])
        elif rng.random() < 0.5: tx = rng.choice([(8, 2, 2), (6, 4, 2), (7, 5)])
        X3 = gen_tree(12, 1, K, rng, top=tx, toplev=rng.randint(1, K - 1), pstop=0.1 if family.startswith('top') else 0.25)
        Y3 = gen_tree(8, 1, K, rng, top=ty, toplev=rng.randint(1, K - 1))
    else:
        X3 = gen_tree(12, 1, K, rng, pstop=0.05); Y3 = gen_tree(8, 1, K, rng, pstop=0.05)
    sh = rng.randrange(3 ** K)
    Y3 = [(y + sh) % 3 ** K for y in Y3] if rng.random() < 0.7 else Y3
    if q == 1: return n, sorted(X3), sorted(Y3)
    # the part modulo q
    def modq(T, m):
        r = rng.random()
        if r < 0.3: return [0] * m
        if r < 0.65:
            # equal elements of the 3-tree get one residue; classes of the tree by pairs
            vals = sorted(set(T)); mp = {}
            pool = list(range(q)); rng.shuffle(pool)
            for i, v in enumerate(vals): mp[v] = pool[i % q]
            return [mp[t] for t in T]
        if r < 0.85:
            order = list(range(m)); rng.shuffle(order); res = [0] * m
            for i, o in enumerate(order): res[o] = (i // 2) % q
            return res
        return [rng.randrange(q) for _ in range(m)]
    T = X3[:]; rx = modq(T, 12)                       # T in the order of the tree: the first class first
    if q == 5 and rng.random() < 0.6:
        # twelve elements as (4,2,2,2,2) modulo 5: N'(X) has 8 signings; in the order of the tree (so that for (8,2,2)
        # the class of eight is four pairs and the two pairs lie in one class modulo 5) or shuffled
        idx = list(range(12))
        r = rng.random()
        if r < 0.3: rng.shuffle(idx)
        elif r < 0.6:
            a = list(range(0, 8, 2)); b = list(range(1, 8, 2)); rng.shuffle(a)
            idx = [x for t in zip(a, b) for x in t] + [8, 9, 10, 11]
        rx = [0] * 12
        for i, o in enumerate(idx): rx[o] = min(i // 2, 4)
        if rng.random() < 0.5: rx = [(4 - x) for x in rx]
    U = Y3[:]; ry = modq(U, 8)
    c = rng.randrange(q)
    X = [crt(t, 3 ** K, r, q) for t, r in zip(T, rx)]; Y = [crt(u, 3 ** K, (r + c) % q, q) for u, r in zip(U, ry)]
    return n, sorted(X), sorted(Y)


def levels_of(table, idx):
    """for a signing: the set of v_3(d) over the divisors d at which it is bad"""
    return set(L.v3(d) for d, a in table.items() if a[idx])


SX = L.sums(12); SY = L.sums(8)


def analyse(n, X, Y):
    ds = L.divisors(n)
    tx = L.bad_table(X, n, ds); ty = L.bad_table(Y, n, ds)
    sx = SX; sy = SY
    jX, cX = L.split(X, n); jY, cY = L.split(Y, n)
    spX = tuple(len(c) for c in cX); spY = tuple(len(c) for c in cY)
    INF = 99
    jXv = INF if jX is None else jX; jYv = INF if jY is None else jY
    nX = np.zeros(4096, dtype=bool); stX = np.zeros(4096, dtype=bool); iiX = np.zeros(4096, dtype=bool); iiiX = np.zeros(4096, dtype=bool)
    lowX = np.zeros(4096, dtype=bool)
    for d in ds:
        v = L.v3(d)
        if d % 3: nX |= tx[d]
        if v >= jXv: stX |= tx[d]
        if v == jXv: iiX |= tx[d]
        if v > jXv: iiiX |= tx[d]
        if v < jXv and v >= 1: lowX |= tx[d]
    nz = sx != 0
    nN = int((nX & nz).sum()); oS = int((stX & nz).sum()); nII = int((iiX & nz).sum()); nIII = int((iiiX & nz).sum())
    assert nN in (0, 4, 6, 8), ('N\'(X)', n, X, nN)
    assert nII <= T12[spX][0] and nIII <= T12[spX][1] and oS <= sum(T12[spX]), ('T12 columns', n, X, spX, nII, nIII, oS)
    assert int(iiX.sum()) <= 924 + nN, ('Fact II12', n, X)
    badY = np.zeros(256, dtype=bool); wY = np.zeros(256, dtype=bool); wlev = set()
    for d in ds:
        badY |= ty[d]
        v = L.v3(d)
        if v >= jYv:
            w = ty[d] & ~ty[d // 3 ** v] & (sy == 0)
            if w.any(): wlev.add(v)
            wY |= w
    OY = np.flatnonzero(badY & (sy != 0)); oY = len(OY)
    assert oY <= 8, ('O(Y)', n, Y)
    nW = int(wY.sum())
    assert nW <= 24, ('W(Y)', n, Y, nW)
    levY = set()
    for k in OY:
        lv = levels_of(ty, k)
        assert len(lv) == 1 and min(lv) >= jYv, ('level of O(Y)', n, Y, int(k), lv)
        levY |= lv
    assert len(levY) <= (2 if spY == (3, 3, 2) else 1), ('levels of O(Y)', n, Y, levY)
    if oY: assert oY <= OTAB[spY], ('O(Y) by 3-split', n, Y, spY, oY)
    for v in wlev:                                  # R1084's Remark W (1)
        assert v in levY or (spY == (6, 1, 1) and v == jYv), ('Remark W (1)', n, Y, v, levY)
    PM = L.pairs(X, Y, n, tx, ty)
    P = int(PM.sum())
    sub = ''
    if oY == 0:
        case = 'C1'; bound = min(70 * oS, 10220) + 24 * nN
    elif max(levY) <= jXv:
        case = 'C2 Y=%s' % (spY,); bound = C2TAB[spY] + 32 * nN
    elif min(levY) > jXv:
        case = 'C3 X=%s' % (spX,); bound = C3TAB[spX]
        # no pair of type B with a common d with v < j_X
        accB = np.zeros((4096, 256), dtype=bool)
        for d in ds:
            v = L.v3(d)
            if 1 <= v < jXv:
                e = d // 3 ** v
                accB |= np.outer(tx[d], ty[d] & (sy == 0)) & ~np.outer(tx[e], ty[e])
        accB &= nz[:, None]
        assert not accB.any(), ('B1 in C3', n, X, Y)
        if spX in ((8, 2, 2), (6, 4, 2)):
            Xc = [X[i] for i in cX[0]]; mc = len(Xc)
            tc = L.bad_table(Xc, n, ds); sc = L.sums(mc)
            bc = np.zeros(1 << mc, dtype=bool)
            for d in ds: bc |= tc[d]
            Oc = np.flatnonzero(bc & (sc != 0))
            assert len(Oc) <= (8 if mc == 8 else 2)
            if len(Oc) == 0:
                sub = ' (i) O of the large class empty'; bound = 10220 if mc == 8 else 10320
            else:
                lc = set()
                for k in Oc:
                    lk = levels_of(tc, k); assert len(lk) == 1; lc |= lk
                if mc == 6: assert len(lc) == 1, ('level of O(X_6)', n, Xc, lc)
                mlev = min(lc)
                if mlev < jYv:
                    sub = ' (ii) level < j_Y'; bound = 10988 if mc == 8 else 10848
                else:
                    sub = ' (iii) level >= j_Y, Y=%s' % (spY,); bound = (SUB822 if mc == 8 else SUB642)[spY]
            if spX == (8, 2, 2) and nII <= 112:
                bound -= 140; sub += ', II <= 112'
        elif spX == (7, 5):
            X5 = [X[i] for i in cX[1]]; assert len(X5) == 5
            t5 = L.bad_table(X5, n, ds); s5 = L.sums(5)
            b5 = np.zeros(32, dtype=bool)
            for d in ds: b5 |= t5[d]
            S5 = np.flatnonzero(b5 & (np.abs(s5) == 3))
            assert len(S5) <= 6 and not (b5 & (np.abs(s5) == 1)).any()
            if len(S5) == 0:
                sub = ' (i) no signing of sum +-3 of X_5'; bound = 5488
            else:
                l5 = set()
                for k in S5:
                    lk = levels_of(t5, k); assert len(lk) == 1; l5 |= lk
                assert len(l5) == 1, ('level of S(X_5)', n, X5, l5)
                if min(l5) < jYv:
                    sub = ' (ii) v_5 < j_Y'; bound = 10080
                else:
                    sub = ' (iii) v_5 >= j_Y, Y=%s' % (spY,); bound = SUB75[spY]
    else:
        assert spY == (3, 3, 2)
        mX = 1
        for c in cX: mX *= NB[len(c)]
        case = "C3' Y=(3,3,2), j_Y <= j_X < j_T"; bound = 2 * (924 + nN) + 4 * mX + 4 * oS + 24 * nN
        assert bound <= 4976
    assert P <= bound, ('CASE BOUND', case + sub, n, X, Y, P, bound)
    assert P <= 11152 and (nN > 0 or P <= 10988), ('LEMMA', n, X, Y, P)
    assert P <= 10896 or nN > 0 or (spX == (8, 2, 2) and nII > 112), ('LEMMA, last clause', n, X, Y, P)
    return case, sub, P, bound, nN, oS, oY, nW


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time()
    stat = {}; cnt = 0; withN = 0; maxW = 0; best = (0, None); bestN0 = (0, None)
    while time.time() - t0 < secs:
        n, X, Y = gen(family, rng)
        case, sub, P, bound, nN, oS, oY, nW = analyse(n, X, Y)
        cnt += 1; withN += nN > 0; maxW = max(maxW, nW)
        key = (case + sub, 'N\'(X) not empty' if nN else 'N\'(X) empty')
        s = stat.setdefault(key, [0, -1, 0, None])
        s[0] += 1
        if P > s[1]: s[1], s[2], s[3] = P, bound, (n, X, Y)
        if P > best[0]: best = (P, (n, X, Y))
        if nN == 0 and P > bestN0[0]: bestN0 = (P, (n, X, Y))
    print('family %s, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N\'(X) not empty; largest |W(Y)| met: %d; largest |Pi| met: %d at %s; largest with N\'(X) empty: %d at %s' % (family, seed, cnt, withN, maxW, best[0], best[1], bestN0[0], bestN0[1]))
    print('case | N\'(X) | pairs of classes | largest |Pi| met | its bound | met exactly? | where')
    for key in sorted(stat):
        s = stat[key]
        print('%s | %s | %d | %d | %d | %s | %s' % (key[0], key[1], s[0], s[1], s[2], 'MET' if s[1] == s[2] else 'below', s[3]))
    print('%d s' % (time.time() - t0))
