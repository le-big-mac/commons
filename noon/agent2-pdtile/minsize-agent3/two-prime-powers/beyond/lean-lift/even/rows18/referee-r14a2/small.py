# small.py PART SEED SECONDS -- the quoted statements on multisets of their own, exact counts from the definition (rc.py).
#  PART 12 : twelve elements: |N'| <= 8 (T12's Lemma N12) and the last sentence of T14's Statement N12+ (for every
#            signing of N', one of the divisors prime to 3 at which it is bad divides all the others).
#  PART 10 : ten elements: |(II u III) \ F_0| <= 38 (Statement 10+), and by 3-split the numbers of the rows of N1's
#            proof of Theorem 5; |N'| <= 2.  Random 3-trees on moduli with 5 and 7.
#  PART 10x: ten elements, EXHAUSTIVE over the shapes of 3-trees of depth K (argument SEED is K): every multiset of
#            Z_(3^K) up to the order of the three subclasses of each group (the count does not see more on a power of 3).
#  PART 14 : fourteen elements: |II \ F_0| and |III \ F_0| against the two columns of T14's table, by 3-split.
import sys, time, random, itertools
import numpy as np
from rc import *
from rowt import T14

part, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
rng = random.Random(seed)
t0 = time.time()

# N1's proof of Theorem 5, rows read by the referee: II u III outside F_0, in signings of 1024
N1ROWS = {(10,): 0, (9, 1): 0, (8, 2): 16, (7, 3): 36, (6, 4): 12, (5, 5): 32, (8, 1, 1): 26, (7, 2, 1): 0, (6, 3, 1): 24,
          (5, 4, 1): 20, (6, 2, 2): 38, (5, 3, 2): 28, (4, 4, 2): 32, (4, 3, 3): 36}


def randpart(size, same_parity):
    if size <= 1:
        return (size,)
    if same_parity and size >= 3:
        lo = 1 if size % 2 else 2
        if size >= 3 * lo:
            while True:
                a = rng.randrange(lo, size, 2)
                b = rng.randrange(lo, size, 2)
                c = size - a - b
                if c >= lo:
                    return tuple(sorted((a, b, c), reverse=True))
    k = rng.choice([2, 3, 3]) if size >= 3 else 2
    cuts = sorted(rng.sample(range(1, size), k - 1))
    return tuple(sorted([b - a for a, b in zip([0] + cuts, cuts + [size])], reverse=True))


def tree3(size, depth, pstay, ppar):
    if size == 0:
        return []
    if depth == 0:
        return [0] * size
    if size == 1:
        return [rng.randrange(3 ** depth)]
    if size == 2 and rng.random() < 0.8:
        x = rng.randrange(3 ** depth)
        return [x, x]
    if rng.random() < pstay:
        t = rng.randrange(3)
        return [t + 3 * y for y in tree3(size, depth - 1, pstay, ppar)]
    part_ = randpart(size, rng.random() < ppar)
    digs = rng.sample(range(3), len(part_))
    out = []
    for dg, s in zip(digs, part_):
        out += [dg + 3 * y for y in tree3(s, depth - 1, pstay, ppar)]
    return out


def crt_all(res, mods):
    n = 1
    for q in mods:
        n *= q
    out = []
    for i in range(len(res[0])):
        x = 0
        for r, q in zip(res, mods):
            M = n // q
            x = (x + r[i] * M * pow(M, -1, q)) % n
        out.append(x)
    return n, out


def blocks(m, q, atoms):
    """residues modulo the prime power q for m elements: a random pattern of class sizes, digit by digit."""
    p = min(factor(q))
    rr = [0] * m
    groups = [list(atoms)]
    mult = 1
    while mult < q:
        newgroups = []
        for g in groups:
            mode = rng.random()
            if mode < 0.25:
                dg = rng.randrange(p)
                for at in g:
                    for i in at:
                        rr[i] += mult * dg
                newgroups.append(g)
                continue
            g = list(g)
            rng.shuffle(g)
            # a random composition into at most p classes, biased to "all p classes met"
            k = p if mode < 0.8 else rng.randrange(2, p + 1)
            cls = rng.sample(range(p), k)
            sub = {c: [] for c in cls}
            for t, at in enumerate(g):
                if t < k and rng.random() < 0.9:
                    c = cls[t]
                else:
                    c = cls[min(int(rng.random() ** 2 * k), k - 1)]
                sub[c].append(at)
                for i in at:
                    rr[i] += mult * c
            newgroups += [v for v in sub.values() if v]
        groups = newgroups
        mult *= p
    return rr


count = 0
fails = 0
if part == '12':
    worst = 0
    multi = 0
    least = {}
    hist = {}
    while time.time() - t0 < secs:
        qs = rng.choice([[5], [25], [125], [5, 7], [25, 7], [5, 49], [7], [49], [5, 11], [5, 7, 11], [25, 49], [5, 13],
                         [5, 7], [25, 7], [3, 5, 7], [9, 25, 7], [7, 11], [5, 7, 13]])
        m = 12
        if rng.random() < 0.5:
            atoms = [[i, i + 1] for i in range(0, m, 2)]
        else:
            atoms = [[i] for i in range(m)]
        if rng.random() < 0.3:
            atoms = [[0, 1, 2, 3]] + [[i] for i in range(4, m)] if rng.random() < 0.5 else [[0, 1, 2, 3, 4, 5]] + [[i] for i in range(6, m)]
        res = [blocks(m, q, atoms) for q in qs]
        n, A = crt_all(res, qs)
        ds = [d for d in divisors(n) if d % 3]
        tab = bad_table(A, n, ds)
        Np = orr(tab, ds, m) & ~tab[1]
        k = int(Np.sum())
        count += 1
        hist[k] = hist.get(k, 0) + 1
        worst = max(worst, k)
        if k > 8:
            fails += 1
            print('FAILURE N12 |N\'| =', k, n, A, flush=True)
        if k:
            idx = np.nonzero(Np)[0]
            first = np.zeros(len(idx), dtype=np.int64)
            nb = np.zeros(len(idx), dtype=np.int64)
            for e in ds:
                b = tab[e][idx]
                first[b & (first == 0)] = e
                nb += b
            for e in ds:
                b = tab[e][idx]
                if (e % first[b]).any():
                    fails += 1
                    print('FAILURE N12+ last sentence', n, A, e, flush=True)
            multi += int((nb > 1).sum())
            for e in first:
                least[int(e)] = least.get(int(e), 0) + 1
    print('part 12 seed %d: %d multisets of twelve elements, %d seconds; failures %d; largest |N\'| met %d; signings of N\' with more than one bad divisor prime to 3: %d'
          % (seed, count, time.time() - t0, fails, worst, multi))
    print('|N\'| (value: multisets):', sorted(hist.items()))
    print('least divisors of the signings of N\' (divisor: signings):', sorted(least.items()))

elif part in ('10', '14'):
    m = int(part)
    best = {}
    best2 = {}
    best3 = {}
    worstN = 0
    while time.time() - t0 < secs:
        k = rng.choice([1, 2, 2, 3, 3, 4, 5])
        qs = rng.choice([[], [], [5], [5], [7], [5, 7], [5, 7], [25], [11], [13], [5, 11]])
        if m == 14 and k >= 4 and len(qs) > 1:
            qs = qs[:1]
        r3 = tree3(m, k, rng.choice([0, 0, 0.2]), rng.choice([0.5, 0.8, 1.0]))
        grp = {}
        for i, r in enumerate(r3):
            grp.setdefault(r, []).append(i)
        atoms = []
        pairs = rng.random() < 0.6
        for g in grp.values():
            if pairs:
                for a in range(0, len(g), 2):
                    atoms.append(g[a:a + 2])
            else:
                atoms += [[i] for i in g]
        res = [r3] + [blocks(m, q, atoms) for q in qs]
        n, D = crt_all(res, [3 ** k] + qs)
        pc = pieces(D, n)
        if pc['j0'] is None:
            continue
        sp = tuple(len(c) for c in pc['cls'])
        a2 = int((pc['II'] & ~pc['F0']).sum())
        a3 = int((pc['III'] & ~pc['F0']).sum())
        a23 = int(((pc['II'] | pc['III']) & ~pc['F0']).sum())
        nN = int((pc['N'] & ~pc['F0']).sum())
        count += 1
        best[sp] = max(best.get(sp, 0), a23)
        best2[sp] = max(best2.get(sp, 0), a2)
        best3[sp] = max(best3.get(sp, 0), a3)
        worstN = max(worstN, nN)
        if m == 10:
            if a23 > N1ROWS[sp] or a23 > 38 or nN > 2:
                fails += 1
                print('FAILURE 10', n, D, sp, a2, a3, a23, nN, flush=True)
        else:
            if a2 > T14[sp][0] or a3 > T14[sp][1] or nN > 34:
                fails += 1
                print('FAILURE 14', n, D, sp, a2, a3, nN, flush=True)
    print('part %s seed %d: %d multisets of %d elements with a 3-split, %d seconds; failures %d; largest |N\'| met %d'
          % (part, seed, count, m, time.time() - t0, fails, worstN))
    if m == 10:
        print('largest |(II u III) \\ F_0| met by 3-split (met / the row of N1\'s proof):',
              sorted([(sp, v, N1ROWS[sp]) for sp, v in best.items()], key=lambda t: -t[1]))
    else:
        print('3-split: largest |II \\ F_0| met / column, largest |III \\ F_0| met / column, largest of the union met:')
        for sp in sorted(best, key=lambda s: -best[s]):
            print('  ', sp, best2[sp], '/', T14[sp][0], ' ', best3[sp], '/', T14[sp][1], ' ', best[sp])

elif part == '10x':
    K = seed
    m = 10
    from functools import lru_cache

    @lru_cache(None)
    def shapes(size, depth):
        """all multisets of `size` elements of Z_(3^depth) up to the order of the subclasses: tuples of residues."""
        if depth == 0:
            return [tuple([0] * size)]
        out = []
        for a in range(size, -1, -1):
            for b in range(min(a, size - a), -1, -1):
                c = size - a - b
                if c > b or c < 0:
                    continue
                sa, sb, sc = shapes(a, depth - 1), shapes(b, depth - 1), shapes(c, depth - 1)
                for ia, x in enumerate(sa):
                    for ib, y in enumerate(sb):
                        if a == b and ib > ia:
                            continue
                        for ic, z in enumerate(sc):
                            if b == c and ic > ib:
                                continue
                            out.append(tuple([3 * t for t in x] + [1 + 3 * t for t in y] + [2 + 3 * t for t in z]))
        return out

    allsh = shapes(m, K)
    n = 3 ** K
    best = {}
    for D in allsh:
        pc = pieces(list(D), n)
        if pc['j0'] is None:
            continue
        sp = tuple(len(c) for c in pc['cls'])
        a23 = int(((pc['II'] | pc['III']) & ~pc['F0']).sum())
        bd = int((pc['BAD'] & ~pc['F0']).sum())
        count += 1
        best[sp] = max(best.get(sp, 0), a23)
        if a23 > N1ROWS[sp] or bd != a23:
            fails += 1
            print('FAILURE 10x', n, D, sp, a23, bd, flush=True)
        if time.time() - t0 > secs:
            print('STOPPED EARLY after', count, 'of', len(allsh))
            break
    print('part 10x: Z_%d, %d shapes of 3-trees of ten elements (all: %d), %d with a 3-split counted, %d seconds; failures %d'
          % (n, len(allsh), len(allsh), count, time.time() - t0, fails))
    print('largest |(II u III) \\ F_0| met by 3-split (met / the row of N1\'s proof):',
          sorted([(sp, v, N1ROWS[sp]) for sp, v in best.items()], key=lambda t: -t[1]))
