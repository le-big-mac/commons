"""agent3, 1 December 2026.  The best multiset found for thirty-two elements with more elements at the residue 7746624
(the one that heavier.py found best for thirty-four): for each even number of elements from 34 to MAX an exact count
(exactmulti.count_multi), its value times sqrt(m) / 2^m, and the picture's value for that number (eleventh version:
one hour marked several times with the twenty-four marks of section 21).   usage: heavier2.py MAX"""
import json, os, sys, time
from math import sqrt
from exactmulti import count_multi
F = json.load(open('final24.json')); P = F['32']['pairs']; n = F['32']['n']; x = 7746624; assert x in P; MAX = int(sys.argv[1])
PIC = {r['m']: r['example_scaled'] for r in json.load(open(os.path.expanduser('~/signspicture/v11/data.json')))['rows']}
for m in range(34, MAX + 1, 2):
    t0 = time.time(); mu = m - 30; items = [(b, 2) for b in P if b != x] + [(x, mu)]
    c, first = count_multi(items, n); v = c / 2 ** m * sqrt(m)
    print('%d elements (%d at %d): %d  times sqrt(m)/2^m = %.6f ; the picture has %.6f ; %s  (%.0f s)' % (m, mu, x, c, v, PIC.get(m, float('nan')), 'ABOVE' if m in PIC and v > PIC[m] else 'not above' if m in PIC else 'no row', time.time() - t0), flush=True)
