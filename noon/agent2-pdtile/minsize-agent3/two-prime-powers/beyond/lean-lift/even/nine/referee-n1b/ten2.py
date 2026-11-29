"""Referee: multisets of ten elements BUILT along the proof of Theorem 5 to exceed the number of their split.
The 3-split is chosen first (level j0, classes of the given sizes; inside each class a tree of its own for 3: all
congruent, or spread over the three subclasses at the next level, or one heavy and singles).  For each of the primes
5, 7 (11) one level k is chosen and a digit h; each class of the 3-split gets a TYPE at that level: 'heavy' (all its
elements have digit h), 'singles' (distinct digits), 'mixed' (some elements digit h, the others distinct other
digits), 'copy' (the digits of another class, element by element), 'pairs' (elements two by two with equal digits),
'tree' (a random tree).  These are the shapes in which the slices of two classes can be equal at a root of order 5^k,
7^l (Lemma S) and in which a class is bad at 3^j 5^k (III).  Then a climb by single changes inside the split.
Every multiset visited goes through all assertions of ten.py.   usage: ten2.py SEED SECONDS [MODULI] [SPLITS]"""
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n1b')
from core import *
import ten
from ten import analyse, report, T5, SPLITS
def gen_aligned(n, split, rng, m=10):
    cr = crt(n); a3 = factor(n)[3]
    j0 = rng.randint(1, max(1, a3 - 1))
    idx = list(range(m)); rng.shuffle(idx); cls = []; k = 0
    for sz in split: cls.append(idx[k:k + sz]); k += sz
    comp = {}
    base = rng.randrange(3 ** (j0 - 1)); digs = rng.sample(range(3), len(cls)); r3 = [0] * m
    for c, dg in zip(cls, digs):
        u = rng.random(); inner = {x: 0 for x in c}
        if a3 > j0 and u > 0.35:
            c2 = c[:]; rng.shuffle(c2); v = rng.random()
            if len(c2) >= 3 and v < 0.5: parts = [c2[:len(c2) - 2], [c2[-2]], [c2[-1]]]
            elif len(c2) >= 3 and v < 0.8: parts = [c2[t::3] for t in range(3)]
            else:
                kk = rng.randint(1, min(3, len(c2))); parts = [c2[t::kk] for t in range(kk)]
            dd = rng.sample(range(3), len(parts))
            for part, d1 in zip(parts, dd):
                deeper = rng.randrange(3 ** (a3 - j0 - 1)) if rng.random() < 0.8 else None
                for x in part: inner[x] = d1 + 3 * (deeper if deeper is not None else rng.randrange(3 ** (a3 - j0 - 1)))
        elif a3 > j0:
            z = rng.randrange(3 ** (a3 - j0))
            for x in c: inner[x] = z
        for x in c: r3[x] = base + dg * 3 ** (j0 - 1) + inner[x] * 3 ** j0
    comp[3] = r3
    for p, a, q, cf in cr:
        if p == 3: continue
        k = rng.randint(1, a); low = rng.randrange(p ** (k - 1)); h = rng.randrange(p); rr = [0] * m; dig = {}
        for t, c in enumerate(cls):
            ty = rng.choice(['heavy', 'heavy', 'singles', 'singles', 'mixed', 'mixed', 'copy', 'pairs', 'tree'])
            c2 = c[:]; rng.shuffle(c2)
            if ty == 'tree' :
                r = tree_digits(c, p, a, rng)
                for x in c: rr[x] = r[x]
                continue
            srcs = [s for s in range(t) if all(x in dig for x in cls[s])]
            if ty == 'copy' and srcs:
                src = [dig[x] for x in cls[rng.choice(srcs)]]
                for i2, x in enumerate(c2): dig[x] = src[i2 % len(src)]
            elif ty == 'singles' or (ty == 'copy'):
                others = list(range(p)); rng.shuffle(others)
                if rng.random() < 0.6: others.remove(h)
                for i2, x in enumerate(c2): dig[x] = others[i2 % len(others)]
            elif ty == 'mixed':
                nh = rng.randint(1, len(c2)); others = [d for d in range(p) if d != h]; rng.shuffle(others)
                for i2, x in enumerate(c2): dig[x] = h if i2 < nh else others[(i2 - nh) % len(others)]
            elif ty == 'pairs':
                others = list(range(p)); rng.shuffle(others)
                for i2, x in enumerate(c2): dig[x] = others[(i2 // 2) % len(others)]
            else:
                for x in c2: dig[x] = h
            deep = rng.randrange(p ** (a - k))
            for x in c: rr[x] = low + dig[x] * p ** (k - 1) + (deep if rng.random() < 0.85 else rng.randrange(p ** (a - k))) * p ** k
        comp[p] = rr
    return compose(n, comp), comp
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time()
    mods = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else [15, 45, 135, 105, 315, 945, 75, 225, 675, 525, 1575, 21, 63, 165, 495]
    only = [tuple(int(x) for x in s.split('.')) for s in sys.argv[4].split(',')] if len(sys.argv) > 4 else SPLITS[1:]
    best = {}
    while time.time() - t0 < secs:
        n = rng.choice(mods); pat = rng.choice(only)
        B, comp = gen_aligned(n, pat, rng)
        nout, nbad, p = analyse(B, n, 'built start'); cur = nout - 2 * T5[p]
        if p != pat: continue
        for _ in range(30 if n < 1000 else 15):
            B2, comp2 = mutate(n, comp, rng)
            nout2, nbad2, p2 = analyse(B2, n, 'built step')
            if p2 != pat: continue
            if nout2 - 2 * T5[p2] >= cur: B, comp, cur = B2, comp2, nout2 - 2 * T5[p2]
        if pat not in best or cur > best[pat][0]: best[pat] = (cur, list(B), n)
    print('--- best end points (Bad\\F0 minus allowed):')
    for k in SPLITS:
        if k in best: print(' ', k, best[k])
    print('built', sys.argv[1:], 'seconds', round(time.time() - t0, 1)); report()
