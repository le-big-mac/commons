# run7.py -- twenty-two elements: a class of eighteen with |Z(C)| above 8432, tripled, with two pairs added; all bad signings counted
# from the definition (zc.bad_at at every divisor).  First the record itself (836930), as a check of the counter.
# usage: run7.py SECONDS
import sys, time, itertools, numpy as np
from zc import bad_at, divisors
from chk import crt

t0 = time.time(); budget = float(sys.argv[1])

def count_bad(B, n):
    tot = None; f0 = 0
    for d in divisors(n):
        b = bad_at(B, d)
        if d == 1: f0 = 2 * int(b.sum())
        tot = b if tot is None else (tot | b)
    return 2 * int(tot.sum()), f0

rec = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
t1 = time.time()
c, f0 = count_bad([x for x in rec for _ in (0, 1)], 93555)
print('the record on Z_93555:', c, 'bad signings ; with sum 0:', f0, '; outside:', c - f0, '; seconds', round(time.time() - t1, 1), flush=True)

cases = [
 ('the text\'s class with 8468, first split (6,6,6), Z_405', [16, 86, 93, 97, 113, 140, 140, 141, 160, 160, 167, 174, 194, 222, 223, 304, 315, 315], 405, 5),
 ('the class with 8458, first split (10,4,4), Z_2835', [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468], 2835, 35),
 ('the class with 8464 met by the text\'s search, first split (6,6,6), Z_2835', [822, 822, 1355, 1355, 1463, 1463, 1519, 1519, 1571, 2004, 2004, 2347, 2347, 2381, 2502, 2502, 2689, 2689], 2835, 35),
]
for name, C, n, mm in cases:
    n3 = 3 * n
    C3 = [(3 * x) % n3 for x in C]
    if mm == 5: opts = list(range(5))
    else: opts = sorted(set(x % mm for x in C3))
    best = (-1,); done = 0; hist = {}
    for r, rp in itertools.product(opts, opts):
        if time.time() - t0 > budget: break
        a = crt([(1, 3), (r, mm)]); b = crt([(2, 3), (rp, mm)])
        # lift to Z_n3 with the higher digits of 3 equal to 0: a is determined modulo 3*mm, take it as it is (3*mm divides n3)
        B = C3 + [a, a, b, b]
        c, f0 = count_bad(B, n3); done += 1
        hist[c - f0] = hist.get(c - f0, 0) + 1
        if c > best[0]: best = (c, c - f0, r, rp, sorted(B))
        if c > 836930: print('MORE THAN 836930:', c, 'on Z_%d' % n3, sorted(B), flush=True)
    print(name, '| tripled on Z_%d with two pairs of equal elements, residues of the pairs modulo %d from %s : %d multisets counted ;' % (n3, mm, opts, done),
          'largest number of bad signings', best[0], '(outside sum 0:', best[1], ') at residues', best[2:4], best[4] if len(best) > 4 else '', flush=True)
    print('   outside sum 0, how often:', sorted(hist.items(), reverse=True)[:8], flush=True)
print('seconds', round(time.time() - t0, 1))
