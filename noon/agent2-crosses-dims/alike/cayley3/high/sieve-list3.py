"""cubic/high/sieve-list3.py LIST OUT [PART OF] : the plain test of the eigenvalues (sieve3.py's test, the same numbers and the same
tolerance) on the graphs of a LIST (lines "file <tab> line <tab> layers ..."), not on a whole file; with PART and OF only the lines
whose number in the list leaves PART modulo OF.  A graph with three neighbours at every point that can be filled in three layers
has -1, -1 + sqrt 2 and -1 - sqrt 2 among its eigenvalues (the proviso of the test holds: sieve3.py's head).  For each graph: it is
read, held to be simple, connected and with three neighbours at every point, all its eigenvalues are worked out in floating point,
and the largest distance of a needed number from the nearest eigenvalue is taken.  It PASSES if that distance is under 1e-6;
otherwise it "does not pass" and has no filling.  OUT gets a line a graph: file, line, 3, the word, the distance.
The census file is DATA: read, never run."""
import math, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
DATA = '/home/agent2/cayley-census-data/s6-cubic/'; LIST, OUT = sys.argv[1], sys.argv[2]; TOL = 1e-6; PART, OF = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 1)
NEED = [-1 - math.sqrt(2), -1.0, -1 + math.sqrt(2)]
rows = [l.rstrip('\n').split('\t') for l in open(LIST, encoding='utf-8') if l.strip()]; rows = [r for k, r in enumerate(rows) if k % OF == PART]; byfile = {}
for r in rows: assert r[2] == '3'; byfile.setdefault(r[0], set()).add(int(r[1]))
out = open(OUT, 'w', encoding='utf-8'); t0 = time.time(); tally = {'PASSES': 0, 'does not pass': 0}; nearest = 9.0
for f in sorted(byfile, key=lambda x: int(x[len('cubiccay_'):-3])):
    n0 = int(f[len('cubiccay_'):-3]); assert n0 % 14 == 0
    with open(DATA + f, 'rb') as src:
        for no, line in enumerate(src, 1):
            if no not in byfile[f]: continue
            A = s6.adjacency(line); n = len(A)
            assert n == n0 and (A == A.T).all() and A.max() == 1 and A.trace() == 0 and (A.sum(axis=0) == 3).all(), 'line %d of %s is not a simple graph with three neighbours at every point' % (no, f)
            ev = np.linalg.eigvalsh(A); assert abs(ev[-1] - 3) < 1e-8 and ev[-2] < 3 - 1e-8, 'line %d of %s: not connected' % (no, f)
            gap = max(float(np.min(np.abs(ev - x))) for x in NEED); word = 'PASSES' if gap < TOL else 'does not pass'; tally[word] += 1
            if word == 'does not pass': nearest = min(nearest, gap)
            out.write('%s\t%d\t3\t%s\t%.3e\n' % (f, no, word, gap)); out.flush()
out.close()
print('%s%s: %d graphs by the test of the eigenvalues: pass %d; do not pass %d (the nearest that one of these comes: %.3g) (%.0f s)' % (LIST.split('/')[-1], ' (part %d of %d)' % (PART, OF) if OF > 1 else '', len(rows), tally['PASSES'], tally['does not pass'], nearest, time.time() - t0))
