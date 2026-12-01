"""R1444: Statement Z14 again (as t_z14.py), on multisets of fourteen elements built from the 3-tree: a first split
drawn from all 24 (odd classes too), each class split again at the next digits with few values, residues modulo 5 and 7
from palettes of one to three values, single elements and pairs.  ASSERTED: |Z_0(X)| <= the cap of the 3-split.
usage: t_z14b.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import lib22, p22
CAP = {(14,): 0, (13, 1): 0, (12, 2): 308, (12, 1, 1): 330, (11, 3): 468, (11, 2, 1): 0, (10, 4): 240, (10, 3, 1): 276, (10, 2, 2): 420 + 8 + 152,
       (9, 5): 570, (9, 4, 1): 254, (9, 3, 2): 176 + 252, (8, 6): 316, (8, 5, 1): 260, (8, 4, 2): 460 + 96, (8, 3, 3): 276 + 172, (7, 7): 462,
       (7, 6, 1): 280, (7, 5, 2): 104 + 256, (7, 4, 3): 312 + 216, (6, 6, 2): 450 + 120, (6, 5, 3): 260 + 232, (6, 4, 4): 494 + 72, (5, 5, 4): 338 + 192}
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); SPLITS = [s for s in CAP if s != (14,)]
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
def tree():
    n = rng.choice([405, 945, 945, 2835, 2835, 135, 1215]); a = lib22.v3(n); m = n // 3 ** a; sp = rng.choice(SPLITS); X = []
    pal = {q: rng.sample(range(q), rng.randint(1, 3)) for p, q in lib22.ppfac(m)}
    for c, size in enumerate(sp):
        # the class c: its elements get later digits from a small set of digit strings
        strings = [tuple(rng.randrange(3) if rng.random() < 0.6 else 0 for _ in range(a - 1)) for _ in range(rng.randint(1, 4))]
        left = size
        while left:
            s = rng.choice(strings); r3 = c + sum(dg * 3 ** (e + 1) for e, dg in enumerate(s))
            x = crt([(3 ** a, r3 % 3 ** a)] + [(q, rng.choice(pal[q])) for q in pal])
            t = min(left, rng.choice([1, 1, 2, 2, 3])); X += [x] * t; left -= t
    return n, X
t0 = time.time(); k = 0; top = {}; cnt = Counter()
while time.time() - t0 < secs:
    n, X = tree(); k += 1
    j, cl = lib22.split3(X, n); sp = tuple(len(c) for c in cl); z = int(p22.ZC(X, n, 0).sum())
    assert z <= CAP[sp], ('Z14', n, X, sp, z); cnt[sp] += 1
    if z > top.get(sp, (-1,))[0]: top[sp] = (z, n, sorted(X))
print('seed %d: %d multisets of fourteen elements in %.0f seconds; |Z_0(X)| <= the cap of the 3-split for each (asserted)' % (seed, k, time.time() - t0))
for sp in sorted(top, reverse=True): print('   %s: %d multisets, cap %d, largest |Z_0| met %d (Z_%d %s)' % (sp, cnt[sp], CAP[sp], top[sp][0], top[sp][1], top[sp][2]))
