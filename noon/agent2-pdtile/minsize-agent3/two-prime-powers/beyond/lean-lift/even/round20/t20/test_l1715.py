"""T20: Lemmas L173 and L155 on BUILT multisets of twenty elements (the random classes of test_pairs20.py met no
signing of III at all for (17,3)).  usage: test_l1715.py SEED SECONDS l173|l155
B = C + K on Z_n, n = 3^a m: C (17 or 15 elements) in the class 0 modulo 3, K (3 or 5 elements) in the class 1; the
3-adic digits of the elements come from a random tree of splits (preferred: (r-2,1,1), (r-2,2), three near-equal
parts, then random), the residues at 5 and 7 from small palettes.  III(B) \\ F_0 = the signings outside F_0 bad at
some d with 9 | d, counted exactly over all 2^20 signings (fast20).  ASSERTED: at most the lemma's number."""
import sys, time, random
import numpy as np
import fast20, lib20
from tables20 import L173, L155
seed, secs, what = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed); CAP = L173 if what == 'l173' else L155; SZ = (17, 3) if what == 'l173' else (15, 5)
def tree(m, level, maxlevel, force=None):
    """m digit strings (lists) for the levels level .. maxlevel-1"""
    if level >= maxlevel: return [[] for _ in range(m)]
    if force is None and (m <= 1 or rng.random() < (0.15 if m > 5 else 0.4)):
        d = rng.randrange(3); return [[d] + t for t in tree(m, level + 1, maxlevel)] if m > 1 and rng.random() < 0.3 else [[d] + [rng.randrange(3) for _ in range(maxlevel - level - 1)] for _ in range(1)] * m
    if force is not None: parts = force
    else:
        r = rng.random()
        if m >= 3 and r < 0.35: parts = (m - 2, 1, 1)
        elif m >= 4 and r < 0.5: parts = (m - 2, 2)
        elif m >= 3 and r < 0.7: parts = (m - 2 * (m // 3), m // 3, m // 3)
        elif m >= 6 and r < 0.8: parts = (m - 4, 2, 2)
        else:
            a = rng.randint(1, m - 1); b = rng.randint(0, m - a); parts = tuple(x for x in (a, b, m - a - b) if x)
    out = []
    for d, k in zip(rng.sample(range(3), len(parts)), parts): out += [[d] + t for t in tree(k, level + 1, maxlevel)]
    return out
def build(n):
    a = 0
    while n % 3 ** (a + 1) == 0: a += 1
    rest = [q for p, q in lib20.ppfac(n) if q % 3]; B = []
    for cls, m in zip((0, 1), SZ):
        force = None
        if cls == 1: force = (1, 1, 1) if what == 'l173' else rng.choice([(3, 1, 1), (3, 1, 1), (3, 2)])
        lev0 = 1 if cls == 0 or rng.random() < 0.6 else 2
        digs = tree(m, lev0, a, force) if lev0 == 1 else [[1] + t for t in tree(m, 2, a, force)] if a >= 3 else tree(m, 1, a, force)
        pal = {q: rng.sample(range(q), rng.randint(1, min(q, 5 if cls == 0 else q))) for q in rest}; memo = {}
        for dg in digs:
            x3 = cls + sum(d * 3 ** (i + 1) for i, d in enumerate(dg)); key = tuple(dg) if rng.random() < 0.85 else (tuple(dg), rng.random())
            if key not in memo: memo[key] = [(q, rng.choice(pal[q])) for q in rest]
            if cls == 1 and what == 'l155' and 5 in rest and rng.random() < 0.5: memo[key] = [(q, (len(B) if q == 5 else r) % q) for q, r in memo[key]]
            v, M = x3 % 3 ** a, 3 ** a
            for q, r in memo[key]:
                t = ((r - v) * pow(M, -1, q)) % q; v += M * t; M *= q
            B.append(v)
    return B
t0 = time.time(); nb = 0; best = (0, None); pos = 0
while time.time() - t0 < secs:
    n = rng.choice([81, 135, 405, 243, 945, 405]); B = build(n)
    if len(B) != 20: continue
    ds = [d for d in lib20.divisors(n) if d % 9 == 0]; bs = fast20.bad_sets(B, n, ds + [1])
    c = 2 * int((np.any([bs[d] for d in ds], axis=0) & ~bs[1]).sum()); assert c <= CAP, (B, n, c)
    nb += 1; pos += c > 0
    if c > best[0]: best = (c, (n, B))
print('%s on built multisets, seed %d: %d multisets in %.0f seconds (%d of them with a signing of III outside F_0), no assertion failed; the lemma\'s number %d; the largest |III \\ F_0| met %d at %s' % (what, seed, nb, time.time() - t0, pos, CAP, best[0], best[1]))
