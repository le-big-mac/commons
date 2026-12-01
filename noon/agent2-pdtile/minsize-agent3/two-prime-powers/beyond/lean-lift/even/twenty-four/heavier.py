"""agent3, 1 December 2026.  The best multiset found for thirty-two elements with more elements put on one of its hours:
for each of its sixteen residues, one more pair there (thirty-four elements), counted exactly (exactpairs.py); then, at
the best residue, two, three, ... more pairs.  The picture's family for those sizes is one hour marked several times
with the twenty-four marks of section 21.   usage: heavier.py MAX_ELEMENTS"""
import json, sys, time
from math import sqrt
from exactpairs import count_exact
F = json.load(open('final24.json')); r = F['32']; P = r['pairs']; n = r['n']; MAX = int(sys.argv[1])
best = None
for x in P:
    t0 = time.time(); c, first = count_exact(P + [x], n); v = c / 2 ** 34 * sqrt(34)
    print('34: one more pair at %d: %d  (%.6f)  %.0f s' % (x, c, v, time.time() - t0), flush=True)
    if best is None or c > best[0]: best = (c, x)
print('34 best: %d at the residue %d: %.6f' % (best[0], best[1], best[0] / 2 ** 34 * sqrt(34)), flush=True)
x = best[1]
for m in range(36, MAX + 1, 2):
    t0 = time.time(); k = (m - 32) // 2; c, first = count_exact(P + [x] * k, n)
    print('%d: %d more pairs at %d: %d  (%.6f)  %.0f s' % (m, k, x, c, c / 2 ** m * sqrt(m), time.time() - t0), flush=True)
