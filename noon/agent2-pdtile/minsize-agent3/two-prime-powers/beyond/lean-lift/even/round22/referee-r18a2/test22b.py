# Referee's test of Lemma NH (and of what it takes from N22's Lemma C22 and Lemma N22 (a)) on multisets of twenty-two
# elements on moduli prime to 3.  usage: test22.py MODE SECONDS SEED
import sys, time, random
import numpy as np
from rc_lib import *

HEAVY = {(6, 4, 4, 4, 4): 8206, (6, 6, 4, 4, 2): 7714, (8, 4, 4, 4, 2): 7682, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234,
         (10, 4, 4, 2, 2): 7522, (12, 4, 2, 2, 2): 7242, (10, 6, 2, 2, 2): 7134, (8, 8, 2, 2, 2): 6786, (14, 2, 2, 2, 2): 7144}
CQ = {7: 3466, 11: 330, 13: 92, 17: 8, 19: 2}
viol = []
st = {'n': 0, 'heavy': 0, 'notheavy': 0, 'maxN_notheavy': 0, 'maxN5_notheavy': 0, 'maxA': 0, 'above3600': 0,
      'maxN_above3600': 0, 'twolevels_notheavy': 0, 'maxN5_twolevels': 0, 'maxNq': {}, 'maxN_heavy': 0, 'best': None,
      'above3552': 0}

def group_structure(B, i):
    """the groups at level i of 5: list of (elements count, sorted sizes of occupied subclasses)"""
    g = {}
    for b in B:
        g.setdefault(b % 5 ** (i - 1), {}).setdefault(b % 5 ** i, 0)
        g[b % 5 ** (i - 1)][b % 5 ** i] += 1
    return [tuple(sorted(d.values(), reverse=True)) for d in g.values()]

def check22(B, n, rng, tag):
    m = len(B)
    assert m == 22 and n % 3 != 0
    fac = factorize(n)
    divs = divisors(n)
    mask = bad_masks(B, divs, rng)
    sel = np.flatnonzero(((mask & np.uint64(1)) == 0) & (mask != 0))
    vals, counts = np.unique(mask[sel], return_counts=True)
    Np = 2 * len(sel)
    tl = [toplive(B, d, fac) for d in divs]
    mp = [maxprime(d) for d in divs]
    a5 = fac.get(5, 0)
    fs = first_split(B, 5, a5) if a5 else None
    heavy = fs is not None and fs[1] in HEAVY
    def V(msg):
        viol.append((tag, n, list(B), msg))
        print('VIOLATION', tag, n, list(B), msg, flush=True)
    Nq = {}
    N5 = 0
    A = 0
    lev = {}
    for v, c in zip(vals, counts):
        v = int(v)
        ks = [k for k in range(1, len(divs)) if (v >> k) & 1]
        D = [divs[k] for k in ks]
        qs = set(mp[k] for k in ks if tl[k])
        if not qs:
            V('F2: a signing of N\' with no divisor with live top levels: %s' % D)
        for q in qs:
            Nq[q] = Nq.get(q, 0) + 2 * c
        p5 = [i for i in range(1, a5 + 1) if 5 ** i in D]
        if p5:
            N5 += 2 * c
            for i in p5:
                lev[i] = lev.get(i, 0) + 2 * c
        isA = any(d % 5 for d in D)
        if isA:
            A += 2 * c
    if N5 != Nq.get(5, 0):
        V('N_5 minus F_0 by powers of 5 (%d) differs from the definition with live top levels (%d)' % (N5, Nq.get(5, 0)))
    for q, bound in CQ.items():
        if Nq.get(q, 0) > bound:
            V('C22 (%d): %d > %d' % (q, Nq[q], bound))
        st['maxNq'][q] = max(st['maxNq'].get(q, 0), Nq.get(q, 0))
    if A > 514:
        V('N22 (a): |A| = %d' % A)
    if Np > 8206:
        V('N22: |N\'| = %d' % Np)
    st['n'] += 1
    st['maxA'] = max(st['maxA'], A)
    if heavy:
        st['heavy'] += 1
        st['maxN_heavy'] = max(st['maxN_heavy'], Np)
        if Np > HEAVY[fs[1]]:
            V('N22 (b): |N\'| = %d under %s' % (Np, fs[1]))
        return Np, N5, A, heavy
    st['notheavy'] += 1
    if Np > st['maxN_notheavy']:
        st['maxN_notheavy'] = Np
        st['best'] = (n, list(B), Np, N5, A)
    st['maxN5_notheavy'] = max(st['maxN5_notheavy'], N5)
    if Np > 7450:
        V('NH (b): |N\'| = %d, not heavy' % Np)
    if N5 > 4100:
        V('C22 (5): |N_5 - F_0| = %d, not heavy' % N5)
    if len(lev) >= 2:
        st['twolevels_notheavy'] += 1
        st['maxN5_twolevels'] = max(st['maxN5_twolevels'], N5)
        if N5 > 3552:
            V('C22 (5), two levels: |N_5 - F_0| = %d, levels %s' % (N5, lev))
    if N5 > 3552:
        st['above3552'] += 1
    if N5 > 3552:
        st['above3600'] += 1
        st['maxN_above3600'] = max(st['maxN_above3600'], Np)
        if len(lev) != 1:
            V('NH (a): levels %s' % lev)
        else:
            i = list(lev)[0]
            gs = group_structure(B, i)
            big = [g for g in gs if sum(g) == 20]
            if not (len(big) == 1 and big[0] in [(4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (6, 6, 4, 2, 2), (8, 4, 4, 2, 2)]):
                V('NH (a): structure of level %d: %s' % (i, gs))
            for v, c in zip(vals, counts):
                v = int(v)
                D = [divs[k] for k in range(1, len(divs)) if (v >> k) & 1]
                if 5 ** i not in D and not any(d % 5 for d in D):
                    V('NH (a): a signing of N\' neither bad at 5^i nor at a divisor prime to 15: %s' % D)
        if Np > 4614:
            V('NH (a): |N\'| = %d' % Np)
    return Np, N5, A, heavy

def crt(res, qs):
    n = 1
    for q in qs:
        n *= q
    x = 0
    for r, q in zip(res, qs):
        N = n // q
        x += r * N * pow(N, -1, q)
    return x % n

def coords(n):
    return [p ** a for p, a in sorted(factorize(n).items())]

NAMED = [
    ('U20 Z1925 (4614)', 1925, [0, 0, 461, 461, 845, 845, 1690, 1690, 1710, 1710, 1730, 1730, 1750, 1750, 1845, 1845, 1865, 1865, 1885, 1885, 1905, 1905]),
    ('U20 Z385 (3754)', 385, [0, 0, 35, 55, 70, 77, 105, 110, 140, 154, 165, 175, 210, 220, 231, 245, 275, 280, 308, 315, 330, 350]),
    ('U20 Z35 a (3432)', 35, [0] * 13 + [4, 7, 9, 19, 21, 24, 28, 29, 34]),
    ('U20 Z35 b (3432)', 35, [0] * 13 + [1, 5, 8, 10, 20, 22, 25, 29, 30]),
    ('U20 Z175 (3854)', 175, [0, 0, 6, 20, 25, 25, 41, 50, 50, 55, 75, 75, 76, 90, 100, 100, 111, 125, 146, 150, 150, 160]),
    ('U20 Z875 (4064)', 875, [0, 0, 10, 10, 50, 50, 100, 100, 145, 145, 251, 251, 255, 255, 380, 380, 515, 515, 525, 525, 575, 575]),
]

def perturb(A, n, rnd, k):
    qs = coords(n)
    A = list(A)
    for _ in range(k):
        j = rnd.randrange(len(A))
        res = [A[j] % q for q in qs]
        t = rnd.randrange(len(qs))
        if rnd.random() < 0.5:
            res[t] = rnd.randrange(qs[t])
        else:
            res[t] = A[rnd.randrange(len(A))] % qs[t]
        A[j] = crt(res, qs)
        if rnd.random() < 0.4:  # move a pair together
            j2 = j ^ 1
            if j2 < len(A):
                r2 = [A[j2] % q for q in qs]
                r2[t] = res[t]
                A[j2] = crt(r2, qs)
    return A

# trees for the prime 5: an int is a class that never splits; a list is a class that splits into its members at the
# next level (a list of one member: no split at that level)
TREES5 = [
    [[4, 4, 4, 4, 4], 2], [[4, 4, 4, 4, 4], 1, 1], [[6, 4, 4, 4, 2], 2], [[6, 4, 4, 4, 2], 1, 1],
    [[6, 6, 4, 2, 2], 2], [[8, 4, 4, 2, 2], 2], [[8, 6, 2, 2, 2], 2], [[10, 4, 2, 2, 2], 2], [[12, 2, 2, 2, 2], 2],
    [[[2, 2, 2, 2, 2], 4, 2, 2, 2], 2], [[[4, 2, 2, 2, 2], 2, 2, 2, 2], 2],
    [[[2, 2, 2, 2, 2], 2, 2, 2, 2], 4], [[[2, 2, 2, 2, 2], 2, 2, 2, 2], 2, 2],
    [[2, 2, 2, 2, 2], [[2, 2, 2, 2, 2]], 2], [[2, 2, 2, 2, 2], [[4, 2, 2, 2, 2]]], [[4, 2, 2, 2, 2], [[2, 2, 2, 2, 2]]],
    [[1, 1, 1, 1, 1], [13, 1, 1, 1, 1]], [5, 5, 4, 4, 4], [7, 5, 4, 3, 3], [6, 5, 4, 4, 3], [22], [20, 2], [18, 1, 1, 1, 1],
    [[4, 4, 4, 4, 4], [2]], [[5, 4, 4, 4, 3], 2], [[6, 4, 4, 3, 3], 2], [[4, 4, 4, 4, 2], 4], [[4, 4, 4, 4, 2], 2, 2],
    [16, 2, 2, 1, 1], [13, 4, 2, 2, 1],
    # heavy, for contrast
    [6, 4, 4, 4, 4], [6, 6, 4, 4, 2], [8, 4, 4, 4, 2], [10, 4, 4, 2, 2], [[4, 2, 2, 2, 2], 4, 2, 2, 2],
]
LIST7 = [(4, 4, 4, 4, 2, 2, 2), (6, 4, 4, 2, 2, 2, 2), (8, 4, 2, 2, 2, 2, 2), (10, 2, 2, 2, 2, 2, 2), (16, 1, 1, 1, 1, 1, 1),
         (13, 4, 1, 1, 1, 1, 1), (22,), (20, 2), (4, 3, 3, 3, 3, 3, 3), (14, 8), (6, 6, 2, 2, 2, 2, 2), (8, 8, 6), (15, 7)]
LIST11 = [(2,) * 11, (22,), (12,) + (1,) * 10, (4,) + (2,) * 9, (20, 2), (11, 11), (8, 5) + (1,) * 9, (10, 3) + (1,) * 9]

def tree_col(tree, p, a, rnd):
    """residues modulo p^a for the leaves of the tree, in order"""
    def walk(node, level, base):
        if isinstance(node, int):
            rest = base
            for l in range(level, a):
                rest += rnd.randrange(p) * p ** l
            return [rest] * node
        if level >= a:
            # no room for a further split: flatten
            def cnt(x):
                return x if isinstance(x, int) else sum(cnt(y) for y in x)
            return [base] * cnt(node)
        digs = rnd.sample(range(p), len(node))
        out = []
        for child, dg in zip(node, digs):
            out += walk(child, level + 1, base + dg * p ** level)
        return out
    return walk(tree, 0, 0)

def deal(n, rnd):
    qs = coords(n)
    m = 22
    cols = []
    for q in qs:
        p, a = list(factorize(q).items())[0]
        if p == 5:
            tree = rnd.choice(TREES5)
        elif p == 7:
            s = list(rnd.choice(LIST7))
            if a == 2 and rnd.random() < 0.5:
                tree = [s]
            else:
                tree = s
        else:
            tree = list(rnd.choice(LIST11))
        if rnd.random() < 0.1:
            k = rnd.randint(2, min(p, 7))
            cuts = sorted(rnd.sample(range(1, m), k - 1))
            tree = [b - c for c, b in zip([0] + cuts, cuts + [m])]
        col = tree_col(tree, p, a, rnd)
        assert len(col) == m, (tree, len(col))
        style = rnd.random()
        if style < 0.3:
            pass
        elif style < 0.75:
            pairs = [col[2 * i:2 * i + 2] for i in range(m // 2)]
            rnd.shuffle(pairs)
            col = [x for pr in pairs for x in pr]
        else:
            rnd.shuffle(col)
        cols.append(col)
    return [crt([cols[t][j] for t in range(len(qs))], qs) for j in range(m)]

def main():
    mode, secs, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed)
    rng = np.random.default_rng(seed)
    t0 = time.time()
    if mode == 'named':
        for name, n, B in NAMED:
            Np, N5, A, heavy = check22(B, n, rng, name)
            print('%-20s Z_%d: |N\'| = %d, |N_5 - F_0| = %d, |A| = %d, heavy %s' % (name, n, Np, N5, A, heavy), flush=True)
        while time.time() - t0 < secs:
            name, n, B = rnd.choice(NAMED)
            check22(perturb(B, n, rnd, rnd.choice([1, 1, 2, 3])), n, rng, name + ' perturbed')
    elif mode == 'deal':
        mods = [1925, 1925, 175, 875, 385, 1225, 35, 13475, 9625, 6125]
        while time.time() - t0 < secs:
            n = rnd.choice(mods)
            check22(deal(n, rnd), n, rng, 'deal')
    print('mode', mode, 'seed', seed, 'seconds %.0f' % (time.time() - t0))
    for k, v in st.items():
        print('  ', k, v)
    print('violations:', len(viol))
    print('done')

if __name__ == "__main__":
    main()
