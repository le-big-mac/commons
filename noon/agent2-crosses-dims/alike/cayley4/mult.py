"""mult.py : the graphs that pass the plain test of the eigenvalues (passed.tsv), held to A STRONGER TEST that the lemma gives for a graph
with a symmetry of prime order p that fixes no point (every Cayley graph has one for each prime p that divides its number of points:
an element of order p of the group).  If such a graph is packed in h layers and p does not divide certain numbers of centres, then a
needed number is an eigenvalue of EVERY small table B_j, j = 1..p-1, of that symmetry; the tables act on subspaces at right angles,
so the number occurs at least p - 1 times among the graph's eigenvalues.
  h = 3, n = 23 m, centres 4m, 3m, 4m, p = 23 not dividing m: each of -1, -1 + sqrt 2, -1 - sqrt 2 at least 22 times (the paper's lemma).
  h = 4, n = 29 m, centres 5m, 4m, 4m, 5m, p = 29 not dividing m: each of the four numbers at least 28 times (the lemma's form for four
         layers; 29 is not 5).
  h = 5, n = 110 m, centres 19m, 15m, 16m, 15m, 19m, p = 11 (m is at most 9): -1 at least 10 times (if -1 were missing from a table,
         the centres of the third layer would be whole rings, and 11 does not divide 16m), and -1 + sqrt 3, -1 - sqrt 3 at least 10
         times each (if they were missing, five numbers of points would be multiples of 11, among them n_3 + n_15, which is 2m modulo
         11).  THIS FORM FOR FIVE LAYERS IS NEW (15 December 2026) AND NOBODY HAS READ IT; for -2 and 0 the count gives nothing.
For each graph of the list: the multiplicities of its needed numbers (floating point, within 1e-6) and what the test says.
Writes left.tsv: the graphs that the stronger test does not exclude."""
import math, sys
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
DATA = '/home/agent2/cayley-census-data/s6/'; HOME = '/home/agent2/cayley-census/'
def needed(h): return [-1 - 2 * math.cos(i * math.pi / (h + 1)) for i in range(1, h + 1)]
rows = [l.rstrip('\n').split('\t') for l in open(HOME + 'passed.tsv', encoding='utf-8')]; byfile = {}
for f, ln, h in rows: byfile.setdefault(f, {}).setdefault(int(ln), []).append(int(h))
left = []; tally = {}
for f in sorted(byfile, key=lambda x: int(x[len('quarticcay_'):-3])):
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            A = s6.adjacency(line); n = len(A); ev = np.linalg.eigvalsh(A)
            for h in byfile[f][no]:
                mult = [int(np.sum(np.abs(ev - x) < 1e-6)) for x in needed(h)]; assert min(mult) >= 1
                if h == 3: m = n // 23; bound = [22, 22, 22] if m % 23 else None
                elif h == 4: m = n // 29; bound = [28, 28, 28, 28] if m % 29 else None
                else: m = n // 110; assert m % 11; bound = [10, 0, 10, 0, 10]
                out = bound is not None and any(a < b for a, b in zip(mult, bound)); key = (n, h, tuple(mult), out); tally[key] = tally.get(key, 0) + 1
                if not out: left.append((f, no, h, mult))
for (n, h, mult, out), c in sorted(tally.items()): print('%4d points, %d layers: %4d graphs with the needed numbers %s times: %s' % (n, h, c, list(mult), 'EXCLUDED by the multiplicities' if out else 'NOT EXCLUDED'))
open(HOME + 'left.tsv', 'w', encoding='utf-8').write(''.join('%s\t%d\t%d\t%s\n' % (f, no, h, ' '.join(map(str, mult))) for f, no, h, mult in left))
print('%d graphs of the list; excluded by the multiplicities: %d; left: %d' % (len(rows), len(rows) - len(left), len(left)))
