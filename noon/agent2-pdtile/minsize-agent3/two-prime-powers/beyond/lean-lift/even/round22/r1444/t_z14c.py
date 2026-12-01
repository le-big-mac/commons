"""R1444: Statement Z14 once more (as t_z14.py), on multisets of fourteen elements made of TRIPLES b, b + n/3, b + 2n/3
(three equal signs on a triple are bad at every d with the full power of 3) and pairs of equal elements, so that the
3-splits with classes of odd size have signings in Z_0 too.  ASSERTED: |Z_0(X)| <= the cap of the 3-split.
usage: t_z14c.py SEED SECONDS"""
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
def gen():
    n = rng.choice([27, 81, 135, 135, 405, 945, 189, 315]); a = lib22.v3(n); m = n // 3 ** a; sp = rng.choice(SPLITS); X = []
    if a < 2: return None
    pal = {q: rng.sample(range(q), rng.randint(1, 2)) for p, q in lib22.ppfac(m)}
    for c, size in enumerate(sp):
        left = size
        strings = [tuple(rng.randrange(3) if rng.random() < 0.5 else 0 for _ in range(a - 2)) for _ in range(rng.randint(1, 3))]
        while left:
            s = rng.choice(strings); r3 = c + sum(dg * 3 ** (e + 1) for e, dg in enumerate(s))
            b = crt([(3 ** a, r3 % 3 ** a)] + [(q, rng.choice(pal[q])) for q in pal])
            if left >= 3 and (left % 2 == 1 or rng.random() < 0.5): X += [b, (b + n // 3) % n, (b + 2 * n // 3) % n]; left -= 3
            elif left >= 2: X += [b, b]; left -= 2
            else: X += [b]; left -= 1
    return n, X
t0 = time.time(); k = 0; top = {}; cnt = Counter()
while time.time() - t0 < secs:
    g = gen()
    if g is None: continue
    n, X = g; k += 1
    j, cl = lib22.split3(X, n); sp = tuple(len(c) for c in cl); z = int(p22.ZC(X, n, 0).sum())
    assert z <= CAP[sp], ('Z14', n, X, sp, z); cnt[sp] += 1
    if z > top.get(sp, (-1,))[0]: top[sp] = (z, n, sorted(X))
print('seed %d: %d multisets of fourteen elements in %.0f seconds; |Z_0(X)| <= the cap of the 3-split for each (asserted)' % (seed, k, time.time() - t0))
print('   3-split: multisets, cap, largest |Z_0| met:  ' + '; '.join('%s: %d, %d, %d' % (sp, cnt[sp], CAP[sp], top[sp][0]) for sp in sorted(top, reverse=True)))
