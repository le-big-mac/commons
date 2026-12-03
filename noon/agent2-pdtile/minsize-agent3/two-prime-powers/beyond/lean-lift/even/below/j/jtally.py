# For referee jb's change 8: how many multisets of test 1 (even sizes) have a bad signing outside sum 0.
# The multisets are those of jtest-even.out again: the generator `families` is cut from jtest.py as it stands and run
# with the same seed, count, sizes and moduli (the checks of jtest.py draw no random number).  As a check that they are
# the same multisets, the number with N' not empty is tallied again (jtest-even.out: 6811 of 21600).
import sys, random, time
from math import comb
import numpy as np
from jlib import divisors, bad_by_divisor, prime_to_3_part

src = open('jtest.py', encoding='utf-8').read()
a = src.index('def in_class')
b = src.index('class Stats')
ns = {'prime_to_3_part': prime_to_3_part}
exec(src[a:b], ns)
families = ns['families']
seed, count, ms = 11, 30, [10, 12, 14, 16]
moduli = [5, 7, 15, 21, 25, 35, 45, 49, 55, 65, 75, 105, 175]
rng = random.Random(seed)
t0 = time.time()
tot = pos = outside = 0
by_m = {}
by_fam = {}
for m in ms:
    for n in moduli:
        L = prime_to_3_part(n)
        for _ in range(count):
            for label, B in families(rng, n, m):
                bad = bad_by_divisor(B, n)
                al = np.zeros(1 << m, dtype=bool)
                for d in divisors(n):
                    al |= bad[d]
                Nm = np.zeros(1 << m, dtype=bool)
                for d in divisors(L):
                    Nm |= bad[d]
                Np = int(np.count_nonzero(Nm & ~bad[1]))
                nb = int(np.count_nonzero(al))
                z = int(np.count_nonzero(bad[1]))
                assert z == comb(m, m // 2) and nb >= z
                tot += 1
                pos += Np > 0
                outside += nb > z
                t = by_m.setdefault(m, [0, 0, 0])
                t[0] += 1
                t[1] += Np > 0
                t[2] += nb > z
                key = label.split(',')[0] if label.startswith('heavy class + layer') or label.startswith('heavy element + layer') else label
                f = by_fam.setdefault(key, [0, 0, 0])
                f[0] += 1
                f[1] += Np > 0
                f[2] += nb > z
    print('m = %d done, %.0f s' % (m, time.time() - t0), flush=True)
print('multisets: %d ; with N\' not empty: %d ; with a bad signing outside sum 0: %d' % (tot, pos, outside))
for m in ms:
    print('m = %d: %d multisets, %d with N\' not empty, %d with a bad signing outside sum 0' % (m, by_m[m][0], by_m[m][1], by_m[m][2]))
for k in sorted(by_fam):
    print('%s: %d multisets, %d with N\' not empty, %d with a bad signing outside sum 0' % (k, by_fam[k][0], by_fam[k][1], by_fam[k][2]))
print('%.0f s' % (time.time() - t0))
