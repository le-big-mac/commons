"""R10104: test of Lemma A1010 (two classes of ten) by exact counts.  For multisets X, Y of ten elements of Z_n the set
Pi(X, Y) is counted from the definition (r10lib.pairs) and a1010.analyse ASSERTS for every pair: the facts used
(|N'| <= 2, |O*| <= o*, |Z_>=| <= M, |III| <= m for both classes; for a class (6,2,2) that splits first: |R_30| <= 30,
|R_8| <= 8, one level of O(X_6), |Z_>=(X_6)| <= 8); every inequality of the proof with the exact sets of the pair
(type by type); |Pi| <= the number of the pair's own case; |Pi| <= 11780.
The generator of random 3-trees with residues modulo 5, 7 is that of R1084's t_pairs.py (its gen_tree and modq), with a
class of ten for its class of eight.
usage: t_pairs10.py family seed seconds     family: tree | tree5 | tree7 | tree35 | forced | forced5 | forced7 | small"""
import sys, random, time
import r10lib as L
import a1010 as A

PARTS = {}
TOPS = list(A.TAB) + [(10,)]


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


def modq(T, m, q, rng):
    r = rng.random()
    if r < 0.3: return [0] * m
    if r < 0.6:
        vals = sorted(set(T)); mp = {}
        pool = list(range(q)); rng.shuffle(pool)
        for i, v in enumerate(vals): mp[v] = pool[i % q]
        return [mp[t] for t in T]
    if r < 0.85:
        order = list(range(m))
        if rng.random() < 0.5: rng.shuffle(order)
        res = [0] * m
        for i, o in enumerate(order): res[o] = (i // 2) % q
        return res
    return [rng.randrange(q) for _ in range(m)]


def gen(family, rng):
    qs = {'tree': [], 'forced': [], 'tree5': [5], 'forced5': [5], 'tree7': [7], 'forced7': [7], 'tree35': [5, 7],
          'small': rng.choice([[], [], [5]])}[family]
    if family == 'small':
        K = rng.choice([3, 4, 5]) if not qs else rng.choice([2, 3, 4]); n = 3 ** K * (5 if qs else 1)
        sx = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 5, 6]))]
        sy = [rng.randrange(n) for _ in range(rng.choice([2, 3, 4, 5, 6]))]
        return n, sorted(rng.choice(sx) for _ in range(10)), sorted(rng.choice(sy) for _ in range(10))
    K = rng.choice([4, 5, 6]) if not qs else rng.choice([3, 4, 5]) if qs == [5] else rng.choice([3, 4]) if qs == [7] else rng.choice([2, 3])
    if family.startswith('forced'):
        tx = rng.choice(TOPS); ty = rng.choice(TOPS)
        if rng.random() < 0.5: tx = (6, 2, 2)
        if rng.random() < 0.4: ty = (6, 2, 2)
        X3 = gen_tree(10, 1, K, rng, top=tx, toplev=rng.randint(1, K - 1))
        Y3 = gen_tree(10, 1, K, rng, top=ty, toplev=rng.randint(1, K - 1))
    else:
        X3 = gen_tree(10, 1, K, rng, pstop=0.05); Y3 = gen_tree(10, 1, K, rng, pstop=0.05)
    sh = rng.randrange(3 ** K)
    Y3 = [(y + sh) % 3 ** K for y in Y3] if rng.random() < 0.7 else Y3
    T = sorted(X3); U = sorted(Y3)
    mods = [3 ** K] + qs; n = 1
    for m in mods: n *= m
    rx = [T]; ry = [U]
    for q in qs:
        a = modq(T, 10, q, rng); b = modq(U, 10, q, rng)
        if q == 5:
            # ten elements as (2,2,2,2,2) modulo 5: N' is not empty
            for which in (0, 1):
                if rng.random() < 0.45:
                    idx = list(range(10))
                    if rng.random() < 0.5: rng.shuffle(idx)
                    z = [0] * 10
                    for i, o in enumerate(idx): z[o] = i // 2
                    if which == 0: a = z
                    else: b = z
        c = rng.randrange(q)
        rx.append(a); ry.append([(r + c) % q for r in b])
    X = [L.crt([r[i] for r in rx], mods) for i in range(10)]; Y = [L.crt([r[i] for r in ry], mods) for i in range(10)]
    return n, sorted(X), sorted(Y)


if __name__ == '__main__':
    family, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed); t0 = time.time()
    stat = {}; cnt = 0; withN = 0; best = (0, None)
    while time.time() - t0 < secs:
        n, X, Y = gen(family, rng)
        case, P, bound, info = A.analyse(n, X, Y)
        cnt += 1; nn = (info['nU'] > 0) + (info['nV'] > 0); withN += nn > 0
        key = (case, "N' of the later class not empty" if info['nV'] else "N' of the later class empty")
        s = stat.setdefault(key, [0, -1, 0, None])
        s[0] += 1
        if P > s[1]: s[1], s[2], s[3] = P, bound, (n, X, Y)
        if P > best[0]: best = (P, (n, X, Y))
    print("family %s, seed %d: %d pairs (X, Y) counted exactly, no assertion failed; %d of them with N' of a class not empty; largest |Pi| met: %d at %s" % (family, seed, cnt, withN, best[0], best[1]))
    print("case | N' | pairs of multisets | largest |Pi| met | the number of its case | where")
    for key in sorted(stat):
        s = stat[key]
        print('%s | %s | %d | %d | %d | %s' % (key[0], key[1], s[0], s[1], s[2], s[3]))
    print('%d s' % (time.time() - t0))
