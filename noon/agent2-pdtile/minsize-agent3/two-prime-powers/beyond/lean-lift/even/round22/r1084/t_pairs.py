"""R1084: test of Lemma A (the pairs of a class of ten and a class of eight) and of the facts it uses, by exact counts.
For multisets X (ten elements), Y (eight elements) of Z_n the set Pi(X, Y) is counted from the definition (r1084lib.pairs)
and held against the number of its case in the proof.  ASSERTED for every (X, Y):
  |N'(X)| <= 2; |O*(X)| <= the number of Statement O10+ for the 3-split of X;
  |O(Y)| <= 8 and every signing of O(Y) is bad at divisors of ONE exponent of 3, which is >= j_Y (Lemma L8);
  |W(Y)| <= 24 (Fact W);
  |Pi| <= the number of the case (C1, C2 by the 3-split of Y, C3 by the 3-split of X with the sub-cases of (6,2,2), C3');
  |Pi| <= 2932 + 30*|N'(X)| ... in the form: |Pi| <= 2992, and |Pi| <= 2932 if N'(X) is empty.
usage: t_pairs.py family seed seconds     family: tree | tree5 | tree7 | forced | forced5 | small"""
import sys, random, time
import numpy as np
import r1084lib as L

O10 = {(10,): 0, (9, 1): 0, (7, 2, 1): 0, (8, 2): 16, (8, 1, 1): 26, (7, 3): 36, (6, 4): 12, (6, 3, 1): 24, (6, 2, 2): 38,
       (5, 5): 32, (5, 4, 1): 20, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}
NB = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}
C2TAB = {(4, 2, 2): 2928, (6, 2): 1616, (5, 3): 2244, (6, 1, 1): 2016, (4, 3, 1): 1512, (3, 3, 2): 1664}
C3TAB = {(8, 2): 2368, (7, 3): 2520, (6, 4): 1896, (5, 5): 2752, (8, 1, 1): 1820, (7, 2, 1): 0, (9, 1): 0, (6, 3, 1): 1680,
         (5, 4, 1): 1400, (6, 2, 2): 2932, (5, 3, 2): 2216, (4, 4, 2): 2816, (4, 3, 3): 2712}
SUB622 = {(4, 2, 2): 2932, (6, 2): 2740, (5, 3): 2788, (6, 1, 1): 2740, (4, 3, 1): 2580, (3, 3, 2): 2612}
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


def gen(family, rng):
    q = {'tree': 1, 'forced': 1, 'tree5': 5, 'forced5': 5, 'tree7': 7, 'small': rng.choice([1, 1, 5])}[family]
    K = rng.choice([4, 5, 6]) if q == 1 else rng.choice([3, 4, 5]) if q == 5 else rng.choice([3, 4])
    n = 3 ** K * q
    if family == 'small':
        K = rng.choice([3, 4, 5]) if q == 1 else rng.choice([2, 3, 4]); n = 3 ** K * q
        sx = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 5, 6]))]
        sy = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 5]))]
        return n, sorted(rng.choice(sx) for _ in range(10)), sorted(rng.choice(sy) for _ in range(8))
    if family.startswith('forced'):
        tx = rng.choice(list(O10)); ty = rng.choice([(8,), (7, 1), (6, 2), (5, 3), (4, 4), (6, 1, 1), (5, 2, 1), (4, 3, 1)] + [(4, 2, 2)] * 6 + [(3, 3, 2)] * 2 + [(6, 2)] * 2 + [(5, 3)])
        if rng.random() < 0.5: tx = (6, 2, 2)
        X3 = gen_tree(10, 1, K, rng, top=tx, toplev=rng.randint(1, K - 1))
        Y3 = gen_tree(8, 1, K, rng, top=ty, toplev=rng.randint(1, K - 1))
    else:
        X3 = gen_tree(10, 1, K, rng, pstop=0.05); Y3 = gen_tree(8, 1, K, rng, pstop=0.05)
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
    T = sorted(X3); rx = modq(T, 10)
    if q == 5 and rng.random() < 0.5:
        # ten elements as (2,2,2,2,2) modulo 5: N'(X) is not empty
        idx = list(range(10))
        if rng.random() < 0.5: rng.shuffle(idx)
        rx = [0] * 10
        for i, o in enumerate(idx): rx[o] = i // 2
    U = sorted(Y3); ry = modq(U, 8)
    c = rng.randrange(q)
    X = [crt(t, 3 ** K, r, q) for t, r in zip(T, rx)]; Y = [crt(u, 3 ** K, (r + c) % q, q) for u, r in zip(U, ry)]
    return n, sorted(X), sorted(Y)


def levels_of(table, idx):
    """for a signing: the set of v_3(d) over the divisors d at which it is bad"""
    return set(L.v3(d) for d, a in table.items() if a[idx])


def analyse(n, X, Y):
    ds = L.divisors(n)
    tx = L.bad_table(X, n, ds); ty = L.bad_table(Y, n, ds)
    sx = L.sums(10); sy = L.sums(8)
    jX, cX = L.split(X, n); jY, cY = L.split(Y, n)
    spX = tuple(len(c) for c in cX); spY = tuple(len(c) for c in cY)
    INF = 99
    jXv = INF if jX is None else jX; jYv = INF if jY is None else jY
    badX = np.zeros(1024, dtype=bool); nX = np.zeros(1024, dtype=bool); stX = np.zeros(1024, dtype=bool)
    for d in ds:
        badX |= tx[d]
        if d % 3: nX |= tx[d]
        if L.v3(d) >= jXv: stX |= tx[d]
    nN = int((nX & (sx != 0)).sum()); oS = int((stX & (sx != 0)).sum())
    assert nN <= 2, ('N\'(X)', n, X)
    assert oS <= O10[spX], ('O10+', n, X, spX, oS)
    badY = np.zeros(256, dtype=bool); wY = np.zeros(256, dtype=bool)
    for d in ds:
        badY |= ty[d]
        v = L.v3(d)
        if v >= jYv: wY |= ty[d] & ~ty[d // 3 ** v]
    OY = np.flatnonzero(badY & (sy != 0)); oY = len(OY)
    assert oY <= 8, ('O(Y)', n, Y)
    nW = int((wY & (sy == 0)).sum())
    assert nW <= 24, ('W(Y)', n, Y, nW)
    levY = set()
    for k in OY:
        lv = levels_of(ty, k)
        assert len(lv) == 1 and min(lv) >= jYv, ('level of O(Y)', n, Y, int(k), lv)
        levY |= lv
    assert len(levY) <= (2 if spY == (3, 3, 2) else 1), ('levels of O(Y)', n, Y, levY)
    P = int(L.pairs(X, Y, n, tx, ty).sum())
    if oY == 0:
        case = 'C1'; bound = min(70 * oS, 2660) + 24 * nN
    elif max(levY) <= jXv:
        case = 'C2 Y=%s' % (spY,); bound = C2TAB[spY] + 32 * nN
    elif min(levY) > jXv:
        case = 'C3 X=%s' % (spX,); bound = C3TAB[spX] + 24 * nN
        if spX == (6, 2, 2):
            X6 = [X[i] for i in cX[0]]
            t6 = L.bad_table(X6, n, ds); s6 = L.sums(6)
            b6 = np.zeros(64, dtype=bool)
            for d in ds: b6 |= t6[d]
            O6 = np.flatnonzero(b6 & (s6 != 0))
            assert len(O6) <= 2
            if len(O6) == 0:
                case += ' (i) O(X_6) empty'; bound = 2740 + 24 * nN
            else:
                l6 = set()
                for k in O6: l6 |= levels_of(t6, k)
                assert len(l6) == 1, ('level of O(X_6)', n, X6, l6)
                v6 = min(l6)
                if v6 < jYv:
                    case += ' (ii) v_6 < j_Y'; bound = 2916 + 24 * nN
                else:
                    case += ' (iii) v_6 >= j_Y, Y=%s' % (spY,); bound = SUB622[spY] + 24 * nN
    else:
        assert spY == (3, 3, 2)
        mX = 1
        for c in cX: mX *= NB[len(c)]
        case = "C3' Y=(3,3,2), j_Y <= j_X < j_T"; bound = 2 * (252 + nN) + 4 * mX + 4 * oS + 24 * nN
        assert bound <= 1332
    assert P <= bound, ('CASE BOUND', case, n, X, Y, P, bound)
    assert P <= 2992 and (nN > 0 or P <= 2932), ('LEMMA', n, X, Y, P)
    return case, P, bound, nN, oS, oY, nW


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time()
    stat = {}; cnt = 0; withN = 0; maxW = 0; best = (0, None)
    while time.time() - t0 < secs:
        n, X, Y = gen(family, rng)
        case, P, bound, nN, oS, oY, nW = analyse(n, X, Y)
        cnt += 1; withN += nN > 0; maxW = max(maxW, nW)
        key = (case, 'N\'(X) not empty' if nN else 'N\'(X) empty')
        s = stat.setdefault(key, [0, -1, 0, None])
        s[0] += 1
        if P > s[1]: s[1], s[2], s[3] = P, bound, (n, X, Y)
        if P > best[0]: best = (P, (n, X, Y))
    print('family %s, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N\'(X) not empty; largest |W(Y)| met: %d; largest |Pi| met: %d at %s' % (family, seed, cnt, withN, maxW, best[0], best[1]))
    print('case | N\'(X) | multisets | largest |Pi| met | its bound | met exactly?')
    for key in sorted(stat):
        s = stat[key]
        print('%s | %s | %d | %d | %d | %s | %s' % (key[0], key[1], s[0], s[1], s[2], 'MET' if s[1] == s[2] else 'below', s[3]))
    print('%d s' % (time.time() - t0))
