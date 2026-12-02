# Referee r1644b, second look: Lemma III16 (b) as it stands, on classes of sixteen built to break it (my counter, Z(C) from the definition).
# 3-parts: Z20's class with 2218 (its residues modulo 81, which have signings of S'(C) in Z(C) when five classes modulo 5 are met) and the class of
# sixteen of the best multiset (2208); residues modulo 5 laid at random UNDER the clause (C in one class modulo 5^(i-1), a class missed, at most two
# classes above four, each at most six), with a second level of 5 at random; controls just outside the clause.
import random, collections, time
import numpy as np
from cnt_ref import bad_codes, divisors
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def ZofC(Cl, n):
    sets = {d: bad_codes(Cl, d) for d in divisors(n)}
    ZC = np.zeros(1 << 16, dtype=bool)
    for d in sets:
        v = v3(d)
        if v == 0: continue
        m = np.zeros(1 << 16, dtype=bool); m[sets[d]] = True
        for g in divisors(d // 3**v): m[sets[g]] = False
        ZC |= m
    return int(ZC.sum())
def crt(rs, ms):
    n = 1
    for m in ms: n *= m
    x = 0
    for r, m in zip(rs, ms):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
rng = random.Random(1644)
Cz = [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343]          # on Z_405
best = [x for x in [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319] for _ in (0, 1)]  # on Z_8505
PARTS = [('Z20 class', [c % 81 for c in Cz], 81), ('best class', [c % 243 for c in best], 243)]
UNDER = [(4,4,4,4,0), (6,6,4,0,0), (6,6,2,2,0), (6,4,4,2,0), (6,5,3,2,0), (5,5,4,2,0), (6,6,3,1,0), (5,4,4,3,0), (6,4,3,3,0), (4,4,4,3,1)[:0] or (6,6,4,0,0)]
OUT = [(7,7,2,0,0), (8,4,4,0,0), (7,5,4,0,0), (4,3,3,3,3), (4,4,4,2,2), (6,4,2,2,2), (8,8,0,0,0), (10,6,0,0,0), (6,5,5,0,0)]
def clause(sizes):
    big = [x for x in sizes if x > 4]
    return min(sizes) == 0 and len(big) <= 2 and all(x <= 6 for x in big)
assert all(clause(s) for s in UNDER) and not any(clause(s) for s in OUT)
t0 = time.time(); res = {'under': collections.Counter(), 'out': collections.Counter()}; mx = {'under': 0, 'out': 0}; n_under = 0; n_out = 0; above = collections.Counter()
for name, r3, m3 in PARTS:
    for rep in range(110):
        for kind, pool in (('under', UNDER), ('out', OUT)):
            if kind == 'out' and rep >= 40: continue
            sizes = rng.choice(pool)
            cls = [t for t in range(5) for _ in range(sizes[t])]; rng.shuffle(cls)
            lvl = rep % 3      # 0: modulus with 5 only; 1: a second level of 5 at random; 2: second level laid in pairs
            if lvl == 0: r5 = cls; m5 = 5
            elif lvl == 1: r5 = [c + 5*rng.randrange(5) for c in cls]; m5 = 25
            else:
                cnt = collections.Counter(); r5 = []
                for c in cls: r5.append(c + 5*((cnt[c] // 2) % 5)); cnt[c] += 1
                m5 = 25
            n = m3 * m5
            Cl = [crt([a, b], [m3, m5]) for a, b in zip(r3, r5)]
            z = ZofC(Cl, n)
            mx[kind] = max(mx[kind], z)
            if kind == 'under':
                n_under += 1
                assert z <= 2208, (name, sizes, Cl, n, z)
            else:
                n_out += 1
                assert z <= 2226, (name, sizes, Cl, n, z)
                if z > 2208: above[(name, sizes)] += 1
print('classes of sixteen under the clause of Lemma III16 (b): %d, largest |Z(C)| = %d (asserted at most 2208); outside the clause: %d, largest %d (asserted at most 2226); above 2208 outside the clause: %s; seconds %.0f' % (n_under, mx['under'], n_out, mx['out'], dict(above), time.time() - t0))
