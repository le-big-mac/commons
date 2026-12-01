# validation of rcount.py: (1) against the definition (polynomial remainder modulo Phi_d, all signings) on small random
# multisets; (2) against known counts.
import sys, time, random
import numpy as np
import rcount as rc

def check_small(nrep, seed):
    rnd = random.Random(seed)
    nok = 0
    for _ in range(nrep):
        n = rnd.choice([15, 21, 35, 45, 63, 75, 77, 105, 147, 175, 225, 245, 315, 385])
        m = rnd.choice([6, 8, 9, 10, 11, 12])
        k = rnd.choice([2, 3, 4, 6, 12])
        pool = [rnd.randrange(n) for _ in range(k)]
        B = [rnd.choice(pool) + rnd.choice([0, 0, n // 3 if n % 3 == 0 else 0, n // 5 if n % 5 == 0 else 0, n // 7 if n % 7 == 0 else 0, 2 * n // 5 if n % 5 == 0 else 0]) for _ in range(m)]
        B = [b % n for b in B]
        dfn = rc.count_definition(B, n)
        mine = rc.all_bad(B, n)
        for d in dfn:
            full = set(int(x) for x in dfn[d])
            half = set(int(x) for x in mine[d])
            comp = (1 << m) - 1
            both = half | set(comp ^ x for x in half)
            assert both == full, (B, n, d, len(both), len(full))
        nok += 1
    return nok

t0 = time.time()
print('rcount agrees with the definition (every divisor, the SETS of signings) on', check_small(int(sys.argv[1]), 5), 'small random multisets (asserted)', flush=True)

def total(B, n):
    m = len(B)
    bad = rc.all_bad(B, n)
    a = np.zeros(1 << (m - 1), bool)
    for d in bad:
        a[bad[d]] = True
    return 2 * int(a.sum())

# section 36: eleven pairs on Z_2835, 836512 expected
pairs36 = [104, 752, 827, 1201, 1223, 1757, 2000, 2249, 2706, 2708, 2780]
B36 = sorted(pairs36 * 2)
t = time.time(); c = total(B36, 2835); print('section 36 on Z_2835:', c, 'expected 836512', 'EQUAL' if c == 836512 else 'DIFFERENT', round(time.time() - t, 1), 's', flush=True)
# the text's by-product
S36x11 = [1757, 4036, 4592, 5541, 5774, 6497, 6893, 12541, 16424, 16883, 16955, 17837, 19010, 20597, 22625, 22784, 23432, 23903, 24929, 25388, 27515, 28221]
t = time.time(); c = total(S36x11, 31185); print('S36x11-0 on Z_31185:', c, 'the text says 836514', 'EQUAL' if c == 836514 else 'DIFFERENT', round(time.time() - t, 1), 's', flush=True)
r = rc.analyse(S36x11, 31185); print('   Nprime', r['Nprime'], 'A', r['A'], 'F2ok', r['F2ok'], flush=True)
# the brief's multiset on Z_93555
pairsY = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
BY = sorted(pairsY * 2)
t = time.time(); c = total(BY, 93555); print('brief item 7, pairs on Z_93555:', c, 'the brief says 836930', 'EQUAL' if c == 836930 else 'DIFFERENT', round(time.time() - t, 1), 's', flush=True)
r = rc.analyse(BY, 93555); print('   Nprime', r['Nprime'], 'A', r['A'], 'F2ok', r['F2ok'], flush=True)
c = total([b % 8505 for b in BY], 8505); print('   the same reduced modulo 8505:', c, '(the brief says 836928 for a multiset on Z_8505)', flush=True)
# twenty-three elements, the round's lower bound
B23 = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
t = time.time(); c = total(B23, 111546435); print('twenty-three on Z_111546435:', c, 'expected 947100', 'EQUAL' if c == 947100 else 'DIFFERENT', round(time.time() - t, 1), 's', flush=True)
print('done', round(time.time() - t0, 1), 's')
