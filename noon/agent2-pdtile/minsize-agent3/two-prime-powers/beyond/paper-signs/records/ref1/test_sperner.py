# Referee 1: Theorem (Sperner; Erdos) against exact counts.  The numbers a_k are taken in rings Z[x]/Phi_d
# (d = 1: integers; d = 4: Gaussian integers; d = 3, 5, 8, 12: cyclotomic integers), as integer coordinate vectors;
# two such numbers are equal as complex numbers exactly when their coordinates are equal.  For each family the
# largest number of signings with one and the same signed sum is compared with C(s, floor(s/2)).
import sys, time, random
from collections import Counter
from itertools import product
from math import comb
import numpy as np
from core import cyclo, signs

rng = random.Random(20261128)
S = Counter()
worst = {}
t0 = time.time()


def maxmult(vecs):
    """vecs: s x deg integer array; the largest multiplicity of a value of the signed sum over all 2^s signings"""
    s = len(vecs)
    if s == 0:
        return 1
    V = signs(s) @ np.array(vecs, dtype=np.int64)
    c = Counter(map(bytes, np.ascontiguousarray(V)))
    return max(c.values())


def one(vecs, kind):
    s = len(vecs)
    mm = maxmult(vecs)
    S['families: ' + kind] += 1
    if mm > comb(s, s // 2):
        print('FAIL', kind, vecs, mm, flush=True)
        S['FAIL'] += 1
    if mm == comb(s, s // 2):
        S['families that attain the bound: ' + kind] += 1


# exhaustive: all nonzero integers of absolute value <= 2, s <= 7; all Gaussian units and 1 +- i etc., s <= 5
for s in range(0, 8):
    for a in product([-2, -1, 1, 2], repeat=s):
        one([[x] for x in a], 'exhaustive, integers in {-2,-1,1,2}, s <= 7')
G = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1) if (x, y) != (0, 0)]
for s in range(0, 6):
    for a in product(G, repeat=s):
        one([list(x) for x in a], 'exhaustive, Gaussian integers with coordinates in {-1,0,1}, s <= 5')

# random: integers, Gaussian integers, cyclotomic integers; s up to 12
for d, name in [(1, 'integers'), (4, 'Gaussian integers'), (3, 'Eisenstein integers'), (5, 'Z[zeta_5]'),
                (8, 'Z[zeta_8]'), (12, 'Z[zeta_12]')]:
    deg = len(cyclo(d)) - 1
    for trial in range(1500):
        s = rng.randint(0, 12)
        B = rng.choice([1, 1, 2, 3])
        vecs = []
        while len(vecs) < s:
            v = [rng.randint(-B, B) for _ in range(deg)]
            if any(v):
                vecs.append(v)
        one(vecs, 'random, ' + name + ', s <= 12')
    # roots of unity only (the case used in the paper): a_k = +- x^j
    for trial in range(1500):
        s = rng.randint(0, 12)
        vecs = []
        for _ in range(s):
            v = [0] * deg
            v[rng.randrange(deg)] = rng.choice([1, -1])
            vecs.append(v)
        one(vecs, 'random, signed powers of the generator in ' + name + ', s <= 12')

# the bound is attained by a_k = 1 for every s
for s in range(0, 15):
    assert maxmult([[1]] * s) == comb(s, s // 2)
S['a_k = 1: bound attained, s = 0..14'] += 15

for k in sorted(S):
    print('%9d  %s' % (S[k], k))
print('seconds: %.1f' % (time.time() - t0))
