# Referee's test of Lemmas P166 and P148 (and the counts of Remark 7 (a)) from the definition.
# Every count is held against the number of its OWN case as the TEXT states it, and the facts
# that the proofs take from K6, S8, the tables, N16 (e), N14, (P1), (P3) are asserted on every class.
import sys, time, random
import numpy as np
from math import comb
import refcount as rc
import importlib.util

spec = importlib.util.spec_from_file_location('reflists_mod', 'reflists_tables.py')
tb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tb)
o16, o14, b = tb.o16, tb.o14, tb.b
S8 = {(8,): (0, 0), (7, 1): (0, 70), (4, 4): (0, 70), (5, 2, 1): (0, 70), (6, 2): (4, 40), (5, 3): (8, 6),
      (4, 3, 1): (6, 0), (4, 2, 2): (8, 24), (3, 3, 2): (6, 4), (6, 1, 1): (8, 8)}
K6 = {(6,): (0, 0), (5, 1): (0, 0), (3, 2, 1): (0, 0), (4, 2): (0, 12), (3, 3): (2, 2), (4, 1, 1): (2, 0),
      (2, 2, 2): (2, 8)}


def m(s):
    if len(s) == 1:
        return 0
    p = 1
    for c in s:
        p *= b[c]
    return p


def own_case(fc, fk, size):
    """the number of the pair's own case, as the text states it"""
    sC, sK = fc['s'], fk['s']
    jC = fc['j'] if fc['j'] is not None else 10 ** 9
    jK = fk['j'] if fk['j'] is not None else 10 ** 9
    if size == 16:
        if fk['O'] == 0:
            return '(1)', 20 * o16[sC]
        if jK <= jC:
            return '(2)', 50852
        return '(3)', 2 * m(sC) + 20 * o16[sC]
    else:
        if fk['O'] == 0:
            return '(1)', 70 * o14[sC]
        if jK <= jC:
            if sK == (6, 1, 1):
                return '(2)', 34748
            O, M = S8[sK]
            return '(2)', O * 4046 + 614 * M + 34 * (70 - M)
        return '(3)', 8 * m(sC) + 70 * o14[sC]


stats = {}
cache = {}


def one(C, K, n, label=None, show=False):
    size = len(C)
    key = (tuple(C), n)
    if key not in cache:
        if len(cache) > 6:
            cache.clear()
        tC = rc.bad_table(C, n)
        cache[key] = (tC, rc.facts(C, n, tC))
    tC, fc = cache[key]
    tK = rc.bad_table(K, n)
    fk = rc.facts(K, n, tK)
    P = np.zeros((1 << len(C), 1 << len(K)), dtype=bool)
    for d in tC:
        if tC[d].any() and tK[d].any():
            P |= np.outer(tC[d], tK[d])
    P &= ~np.outer(tC[1], tK[1])
    cnt = int(P.sum())
    # facts used by the proofs
    tab = o16 if size == 16 else o14
    assert fc['O'] <= tab[fc['s']], ('table', C, n, fc['s'], fc['O'])
    assert fc['bad'] <= b[size]
    assert fc['NP'] <= (136 if size == 16 else 34), ('NP', C, n)
    assert fc['P1'] and fk['P1'], ('P1', C, K, n)
    assert fc['III'] <= m(fc['s']), ('P3', C, n)
    if size == 16:
        Omax, Zmax = K6[fk['s']]
        assert fk['O'] <= Omax and fk['Zge'] <= Zmax, ('K6', K, n, fk['s'], fk['O'], fk['Zge'])
        assert fk['O'] <= 2 and (fk['O'] == 0 or fk['Zge'] <= 8)
    else:
        Omax, Mmax = S8[fk['s']]
        if fk['s'] == (6, 1, 1):
            assert fk['O'] + fk['Zge'] <= 8, ('S8', K, n)
        else:
            assert fk['O'] <= Omax and (fk['O'] == 0 or fk['Zge'] <= Mmax), ('S8', K, n, fk['s'], fk['O'], fk['Zge'])
        assert fk['O'] <= 8
    # a signing of O_K is bad only from j_K on
    case, num = own_case(fc, fk, size)
    lem = 55384 if size == 16 else 52324
    assert cnt <= num <= lem, ('LEMMA FAILS', C, K, n, cnt, case, num)
    # the type counts of the proof
    typeA = int(P[:, fk['Oset']].sum())
    typeB = cnt - typeA
    st = stats.setdefault((size, case), dict(n=0, best=-1, bestgap=10 ** 9, arg=None, gaparg=None))
    st['n'] += 1
    if cnt > st['best']:
        st['best'] = cnt
        st['arg'] = (n, list(C), list(K), fc['s'], fc['j'], fk['s'], fk['j'], num, typeA, typeB)
    if num - cnt < st['bestgap']:
        st['bestgap'] = num - cnt
        st['gaparg'] = (n, list(C), list(K), cnt, num)
    if show:
        print('%s: Z_%d: %d pairs (type A %d, type B %d); case %s, its number %d; C: level %s, 3-split %s, |Bad| %d, |O| %d, |N\'| %d, |III| %d; K: level %s, 3-split %s, |O| %d, |Z_>=| %d'
              % (label, n, cnt, typeA, typeB, case, num, fc['j'], fc['s'], fc['bad'], fc['O'], fc['NP'], fc['III'],
                 fk['j'], fk['s'], fk['O'], fk['Zge']), flush=True)
    return cnt


T16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]      # Z_945 (T16, Theorem B16)
T14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]                # Z_945 (T14, Theorem B14)
T12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]                                      # Z_45
C1222 = [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 1, 1, 2, 2]                    # Z_135: 3*T12 + {1,1,2,2}


def named():
    print('--- named pairs')
    one(T16, [0] * 6, 945, 'T16 sixteen, six equal', True)
    one(T16, [0, 0, 945, 945, 1890, 1890], 2835, 'T16 sixteen read on Z_2835, K (2,2,2) in one class mod 945', True)
    for w in (35, 105, 315):
        one(T16, [0, 0, w, w, 2 * w, 2 * w], 945, 'T16 sixteen, K = [0,0,w,w,2w,2w], w = %d' % w, True)
    one([3 * c for c in T16], [0, 0, 35, 35, 70, 70], 2835, '3*T16 on Z_2835, K (2,2,2) at level 1 (K splits first)', True)
    one([3 * c for c in T16], [0, 0, 105, 105, 210, 210], 2835, '3*T16 on Z_2835, K (2,2,2) at level 2 (equal levels)', True)
    one([3 * c for c in T16], [0, 0, 945, 945, 1890, 1890], 2835, '3*T16 on Z_2835, K (2,2,2) at level 4', True)
    one([3 * c for c in T16], [0, 945, 1890, 5, 950, 1895], 2835, '3*T16 on Z_2835, K (3,3) at level 1', True)
    one(T16, [0, 0, 0, 0, 315, 630], 945, 'T16, K (4,1,1) at level 3', True)
    one(C1222, [0] * 6, 405, '3*T12+{1,1,2,2} read on Z_405, six equal', True)
    one(C1222, [0, 0, 135, 135, 270, 270], 405, '3*T12+{1,1,2,2} read on Z_405, K (2,2,2) in one class mod 135', True)
    one(C1222, [0, 0, 45, 45, 90, 90], 405, 'the same C, K (2,2,2) level 3', True)
    one(C1222, [0, 0, 1, 1, 2, 2], 405, 'the same C, K (2,2,2) level 1 (equal levels)', True)
    one([0] * 16, [0, 0, 1, 1, 2, 2], 9, 'sixteen equal, K (2,2,2): case (2) with j_C infinite', True)
    one(T14, [0] * 8, 945, 'T14 fourteen, eight equal', True)
    one(T14, [0, 0, 0, 0, 945, 945, 1890, 1890], 2835, 'T14 fourteen read on Z_2835, K (4,2,2) in one class mod 945', True)
    for w in (35, 105, 315):
        one(T14, [0, 0, 0, 0, w, w, 2 * w, 2 * w], 945, 'T14 fourteen, K = [0,0,0,0,w,w,2w,2w], w = %d' % w, True)
    one([3 * c for c in T14], [0, 0, 0, 0, 35, 35, 70, 70], 2835, '3*T14 on Z_2835, K (4,2,2) at level 1 (K splits first)', True)
    one([3 * c for c in T14], [0, 0, 0, 0, 105, 105, 210, 210], 2835, '3*T14 on Z_2835, K (4,2,2) at level 2 (equal levels)', True)
    one([0] * 14, [0, 0, 0, 0, 1, 1, 2, 2], 9, 'fourteen equal, K (4,2,2): case (2) with j_C infinite', True)
    one([0] * 14, [0, 0, 0, 0, 0, 0, 1, 1], 9, 'fourteen equal, K (6,2)', True)
    # K of the kinds (5,3), (6,2), (3,3,2), (4,3,1), (6,1,1) of Lemma S8 with O_K not empty
    one([3 * c for c in T14], [0, 567, 1134, 1701, 2268, 1, 946, 1891], 2835, '3*T14, K (5,3): a coset of order 5 and one of order 3', True)
    one(T14, [0, 189, 378, 567, 756, 1, 316, 631], 945, 'T14, K (5,3) at level 1', True)
    one(T14, [0, 315, 630, 9, 324, 639, 3, 3], 945, 'T14, K (3,3,2) at level 2', True)
    one(T14, [0, 0, 0, 0, 0, 0, 315, 630], 945, 'T14, K (6,1,1) at level 3', True)
    one(T14, [0, 0, 0, 0, 105, 420, 735, 210], 945, 'T14, K (4,3,1) at level 2', True)
    # Remark 7 (a), third count: T12's twelve beside ten elements (P1210 is the other referee's; only the count)
    tC = rc.bad_table(T12, 405)
    for K in ([0] * 6 + [45, 45, 90, 90], [0] * 10):
        tK = rc.bad_table(K, 405)
        P = np.zeros((1 << 12, 1 << 10), dtype=bool)
        for d in tC:
            P |= np.outer(tC[d], tK[d])
        P &= ~np.outer(tC[1], tK[1])
        print('T12 twelve read on Z_405 beside', K, ':', int(P.sum()), 'pairs', flush=True)


def palette_class(rng, n, size, kinds):
    """a class of `size` elements made of pairs/blocks on a few residues, by a random tree of 3-splits"""
    a3 = rc.factorize(n).get(3, 0)
    q = n // 3 ** a3
    kind = rng.choice(kinds)
    if kind == 'scaled16':
        base, mod = rng.choice([(T16, 945), (C1222, 135)])
        if n % mod:
            kind = 'tree'
        else:
            f = n // mod
            k = rng.choice([c for c in (1, 3, 9, 27) if f % c == 0])
            u = rng.choice([u for u in range(1, 50) if np.gcd(u, n) == 1])
            sh = rng.randrange(n)
            return sorted((c * k * u + sh) % n for c in base)
    if kind == 'scaled14':
        base, mod = T14, 945
        if n % mod:
            kind = 'tree'
        else:
            f = n // mod
            k = rng.choice([c for c in (1, 3, 9, 27) if f % c == 0])
            u = rng.choice([u for u in range(1, 50) if np.gcd(u, n) == 1])
            sh = rng.randrange(n)
            return sorted((c * k * u + sh) % n for c in base)
    # tree: split the size into up to three parts at successive levels; leaves are equal elements,
    # the residues modulo q from a palette of at most four values
    pal = [rng.randrange(q) for _ in range(rng.choice([1, 1, 2, 3, 4]))]
    out = []

    def rec(sz, level, res3):
        if sz == 0:
            return
        if level > a3 or sz == 1 or (sz <= 2 and rng.random() < 0.6) or rng.random() < 0.15:
            # leaf block: all elements with this residue modulo 3^a3 (digits above are 0), residues modulo q from the palette
            for i in range(sz):
                r = pal[(i // 2 if rng.random() < 0.8 else rng.randrange(8)) % len(pal)] if q > 1 else 0
                # CRT
                x = next(x for x in range(res3 % 3 ** a3, n, 3 ** a3) if x % q == r) if q > 1 else res3 % 3 ** a3
                out.append(x)
            return
        # choose the parts
        if rng.random() < 0.25:
            parts = [sz, 0, 0]
        else:
            evens = rng.random() < 0.75
            while True:
                x1 = rng.randrange(0, sz + 1)
                x2 = rng.randrange(0, sz - x1 + 1)
                parts = [x1, x2, sz - x1 - x2]
                if not evens or all(p % 2 == 0 for p in parts) or sz % 2:
                    break
        rng.shuffle(parts)
        for t, p in enumerate(parts):
            rec(p, level + 1, res3 + t * 3 ** (level - 1))

    rec(size, 1, 0)
    assert len(out) == size
    return sorted(out)


def small_class(rng, n, size):
    """a class K with O_K not empty in most draws: cosets of order 3 (and 5) at a random level"""
    a3 = rc.factorize(n).get(3, 0)
    j = rng.randrange(1, a3 + 1)
    w = n // 3 ** (a3 - j + 1)          # w, 2w differ from 0 first modulo 3^j
    g = rng.choice([w] + [w * u for u in (2, 4, 5, 7) if np.gcd(u, 3) == 1])
    sh = rng.randrange(n)
    if size == 6:
        kind = rng.choice(['222', '222', '222', '33', '411', 'rand'])
        if kind == '222':
            K = [0, 0, g, g, 2 * g, 2 * g]
        elif kind == '33':
            t = n // 3
            c = rng.choice([1, 2, 5, 10]) * 3 ** (j - 1)
            K = [0, t, 2 * t, c, c + t, c + 2 * t]
        elif kind == '411':
            K = [0, 0, 0, 0, g, 2 * g]
        else:
            K = [rng.choice([0, g, 2 * g, 1, 3, 9]) for _ in range(6)]
    else:
        kind = rng.choice(['422', '422', '422', '62', '53', '332', '431', '611', 'rand'])
        t = n // 3
        if kind == '422':
            K = [0, 0, 0, 0, g, g, 2 * g, 2 * g]
        elif kind == '62':
            K = [0, t, 2 * t, 0, t, 2 * t, g, g] if rng.random() < 0.5 else [0] * 6 + [g, g]
        elif kind == '53':
            f = n // 5 if n % 5 == 0 else 0
            c = 3 ** (j - 1)
            K = [0, f, 2 * f, 3 * f, 4 * f, c, c + t, c + 2 * t]
        elif kind == '332':
            c = 3 ** (j - 1)
            K = [0, t, 2 * t, c, c + t, c + 2 * t, 2 * c, 2 * c]
        elif kind == '431':
            K = [0, 0, 0, 0, g, g + t, g + 2 * t, 2 * g]
        elif kind == '611':
            K = [0] * 6 + [g, 2 * g]
        else:
            K = [rng.choice([0, g, 2 * g, 1, 3, 9]) for _ in range(8)]
    return sorted((x + sh) % n for x in K)


def run(size, seed, seconds, moduli):
    rng = random.Random(seed)
    t0 = time.time()
    cnt = 0
    ksz = 6 if size == 16 else 8
    kinds = ['tree', 'tree', 'tree', 'scaled16' if size == 16 else 'scaled14']
    while time.time() - t0 < seconds:
        n = rng.choice(moduli)
        C = palette_class(rng, n, size, kinds)
        for _ in range(6):
            K = small_class(rng, n, ksz)
            if rng.random() < 0.5:
                # put K into one class of C modulo a divisor: shift K to an element of C
                K = sorted((x - K[0] + rng.choice(C)) % n for x in K)
            one(C, K, n)
            cnt += 1
    print('--- built and random pairs, sizes (%d, %d), seed %d, moduli %s: %d counts in %d seconds, no assertion failed'
          % (size, ksz, seed, moduli, cnt, time.time() - t0))
    for (sz, case), st in sorted(stats.items()):
        if sz == size:
            print('   case %s: %d counts; the largest %d at %s; nearest to its case number: %d below, at %s'
                  % (case, st['n'], st['best'], st['arg'], st['bestgap'], st['gaparg']))
    sys.stdout.flush()


if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'named':
        named()
        for (sz, case), st in sorted(stats.items()):
            print('   size %d case %s: %d counts; the largest %d; nearest to its case number: %d below' % (sz, case, st['n'], st['best'], st['bestgap']))
        print('no assertion failed')
    else:
        run(int(what), int(sys.argv[2]), int(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')])
