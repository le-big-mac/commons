# mk16.py -- sixteen elements with 3-split (12,2,2) built for many signings of S' in Z: the class of twelve is three times the
# class with |Z| = 144 met by walk-c12-945-1 (its residues modulo 27), with residues (4,4,2,1,1) modulo 5 laid in every one
# of a few orders; each pair has one element in each of the two classes modulo 5 that hold one element of the twelve.
# R16a's Lemma W20 has 2202 for this 3-split (2226 is the number that the text Z20 uses for every class of sixteen).
import itertools, random
from zc20 import analyze, show
def crt2(r, q, s, p):
    for x in range(r, q * p, q):
        if x % p == s: return x
K12 = [28, 63, 73, 182, 182, 357, 357, 432, 435, 483, 627, 840]
r81 = [3 * (b % 27) for b in K12]
rng = random.Random(1); best = None; n_tried = 0
base5 = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4]
for t in range(60):
    r5 = base5[:]
    if t: rng.shuffle(r5)
    C = [crt2(a, 81, b, 5) for a, b in zip(r81, r5)] + [crt2(1, 81, 3, 5), crt2(1, 81, 4, 5), crt2(2, 81, 3, 5), crt2(2, 81, 4, 5)]
    r = analyze(405, C); n_tried += 1
    if best is None or r['Z'] > best[0]['Z']: best = (r, C)
r, C = best
print('%d orders tried on Z_405; the largest |Z|: %d (against 2202: %s; against 2226: %s) on %s' % (n_tried, r['Z'], 'ABOVE' if r['Z'] > 2202 else 'not above', 'ABOVE' if r['Z'] > 2226 else 'not above', C))
print('   ', show(r))
open('built1222.txt', 'w').write(repr((405, C)) + '\n')
