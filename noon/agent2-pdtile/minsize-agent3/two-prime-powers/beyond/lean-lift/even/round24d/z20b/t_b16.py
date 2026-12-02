r"""Z20b, test of Statement 8 (Lemma B'), for sixteen elements with the classes (6,6,4) only: sixteen elements with three classes (6,6,4) modulo 3, drawn from a multiset B
with ONE class D modulo 5 of at most ten elements and the others of at most four, the sixteen meeting at most four classes
(i = 1), on Z_(3 * 25 or 125 * 7).  9 does not divide the modulus, so Z(C) = E(C) u Y(C) and |E(C)| = 1872:
the program ASSERTS |Z(C)| = 1872, that is Y(C) empty.  D in the structures (2,2,2,2,2), (6,1,1,1,1) (with the seven classes
modulo 7), (5,5) with (1^5),(1^5), or at random; the small classes congruent or at random; the classes modulo 3 at random or
with each small class cut one, one, one / two, two.
Planted control (the hypothesis broken: five classes modulo 5 are met), Z20's: |Z(C)| > 1872 there.
usage: t_b16.py SEED NUMBER"""
import sys, random
from lib3 import *
import zcnt
seed = int(sys.argv[1]); NUM = int(sys.argv[2]); rng = random.Random(seed)
S = Signings(16)
def one():
    sizes = rng.choice(((10, 4, 2), (10, 3, 3), (10, 3, 3), (10, 4, 1, 1), (10, 2, 2, 2), (9, 4, 3), (8, 4, 4), (10, 4, 2), (7, 4, 4, 1), (6, 4, 4, 2)))
    style = rng.choice(('b', 'c', 'a', 'rand', 'same'))
    pk = 125 if style == 'a' else rng.choice((25, 25, 125))
    r5 = []; r7 = []
    for c, k in enumerate(sizes):
        if c == 0:
            if style == 'b': st = [x % 5 for x in range(k)]
            elif style == 'c': st = ([0] * 6 + [1, 2, 3, 4])[:k]
            elif style == 'a': st = [(x // 5) + 5 * (x % 5) for x in range(k)]
            elif style == 'same': st = [0] * k
            else: st = [rng.randrange(pk // 5) for _ in range(k)]
            s7 = ([1, 2, 3, 4, 5, 6, 0, 0, 0, 0])[:k] if style == 'c' else [0] * k
        else:
            h = rng.randrange(pk // 5); v = rng.randrange(7)
            st = [h if rng.random() < 0.9 else rng.randrange(pk // 5) for _ in range(k)]
            s7 = [v if rng.random() < 0.9 else rng.randrange(7) for _ in range(k)]
        r5 += [c + 5 * s for s in st]; r7 += s7
    cls3 = [0] * 6 + [1] * 6 + [2] * 4
    if rng.random() < 0.6: rng.shuffle(cls3)
    else:
        # the small classes cut evenly over the three classes of C where that is possible, D takes the rest
        want = {0: 6, 1: 6, 2: 4}; cls3 = [None] * 16; pos = sizes[0]
        for k in sizes[1:]:
            ts = [0, 1, 2] if k == 3 else rng.choice(([0, 0, 1, 1], [2, 2, 2, 2], [0, 0, 2, 2], [1, 1, 2, 2]))[:k] if k == 4 else rng.choice(([0, 0], [1, 1], [2, 2], [0, 1]))[:k]
            for t in ts:
                cls3[pos] = t; want[t] -= 1; pos += 1
        if min(want.values()) < 0: return None
        rest = [t for t in want for _ in range(want[t])]; rng.shuffle(rest)
        for x in range(sizes[0]): cls3[x] = rest[x]
    C = [crt([a, b, c], [3, pk, 7]) for a, b, c in zip(cls3, r5, r7)]
    return C, 3 * pk * 7, sizes, style
done = 0; seen = {}
while done < NUM:
    got = one()
    if got is None: continue
    C, n, sizes, style = got
    z = zcnt.analyse(C, n, S)['Z']; done += 1; seen[sizes] = seen.get(sizes, 0) + 1
    assert z == 1872, (C, n, z)
print('seed %d: %d multisets of sixteen elements with classes (6,6,4) modulo 3 under the hypothesis (sizes modulo 5: %s): |Z(C)| = 1872 for every one (asserted)' % (seed, NUM, sorted(seen.items())))
cls3 = [0] * 6 + [1] * 6 + [2] * 4; r5 = [0, 0, 1, 2, 3, 4, 0, 0, 1, 2, 3, 4, 1, 2, 3, 4]
C = [crt([a, b], [3, 5]) for a, b in zip(cls3, r5)]; z = zcnt.analyse(C, 15, S)['Z']
print('planted control (five classes modulo 5 are met; Z20\'s), %s on Z_15: |Z(C)| = %d (1872 + %d)' % (sorted(C), z, z - 1872))
assert z > 1872
