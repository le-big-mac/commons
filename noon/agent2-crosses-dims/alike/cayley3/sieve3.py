"""cubic/sieve3.py S6-FILE OUT [FROM TO] : sieve.py for the census with THREE neighbours: three layers only, the numbers -1, -1 + sqrt 2 and
-1 - sqrt 2, at multiples of 14 points (the proviso of the test holds: the centres are 3/14, 2/14 and 3/14 of the points in the three layers, no point is a centre twice, so 6/14 of the points are no centre and 3/14 a centre in the first layer only).
sieve.py's head follows.
sieve.py S6-FILE OUT [FROM TO] : the test of the eigenvalues on every graph of one file of the census (one graph a line, sparse6), or on
its lines FROM to TO (counted from 1, both taken) when a file is done in parts.
If a graph with four neighbours at every point can be packed with crosses in h layers, then every number -1 - 2 cos(i pi/(h+1)),
i = 1..h, is among its eigenvalues (the write-up of "Three layers are one too many", section 14).  The count of the layers allows
h = 3 only when the number of points is a multiple of 23, h = 4 only at multiples of 29, h = 5 only at multiples of 110.
For each graph: it is read (s6.py), held to be a simple graph with four neighbours at every point and connected (the eigenvalue 4
once), all its eigenvalues are worked out in floating point, and for each h that its number of points allows the largest distance of
a needed number from the nearest eigenvalue is taken.  A graph PASSES for h if that distance is under 1e-6 (the exact test and the
search for a packing come after, on those that pass).  The print-out has a line for each graph that passes and one line of counts.
The census file is DATA: read, never run."""
import math, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
SRC, OUT = sys.argv[1], sys.argv[2]; TOL = 1e-6; FROM, TO = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 10 ** 12)
def needed(h): return [-1 - 2 * math.cos(i * math.pi / (h + 1)) for i in range(1, h + 1)]
out = open(OUT, 'w', encoding='utf-8'); t0 = time.time(); count = 0; passed = {3: 0, 4: 0, 5: 0}; nearest = {3: 9.0, 4: 9.0, 5: 9.0}; n0 = None; hs = []
with open(SRC, 'rb') as f:
    for no, line in enumerate(f, 1):
        if no < FROM: continue
        if no > TO: break
        assert line.strip(), 'an empty line: %d' % no
        A = s6.adjacency(line); n = len(A)
        if n0 is None:
            n0 = n; hs = [3] if n % 14 == 0 else []; assert hs, 'the count of the layers allows no filling at %d points' % n
        assert n == n0 and (A == A.T).all() and A.max() == 1 and A.trace() == 0 and (A.sum(axis=0) == 3).all(), 'line %d is not a simple graph on %d points with three neighbours at every point' % (no, n0)
        ev = np.linalg.eigvalsh(A); assert abs(ev[-1] - 3) < 1e-8 and ev[-2] < 3 - 1e-8, 'line %d: not connected' % no
        count += 1
        for h in hs:
            gap = max(float(np.min(np.abs(ev - x))) for x in needed(h)); nearest[h] = min(nearest[h], gap)
            if gap < TOL: passed[h] += 1; out.write('PASSES %d layers: line %d of %s (the farthest needed number from an eigenvalue: %.1e)\n' % (h, no, SRC.split('/')[-1], gap)); out.flush()
out.write('%s%s: %d points; %d graphs, each simple, connected, with three neighbours at every point; ' % (SRC.split('/')[-1], ', lines %d to %d' % (FROM, FROM + count - 1) if len(sys.argv) > 4 else '', n0, count)
          + '; '.join('%d layers: %d pass the test of the eigenvalues (the nearest that any graph comes: %.3g)' % (h, passed[h], nearest[h]) for h in hs) + ' (%.0f s)\n' % (time.time() - t0))
out.close(); print(open(OUT, encoding='utf-8').read().rstrip('\n').split('\n')[-1])
