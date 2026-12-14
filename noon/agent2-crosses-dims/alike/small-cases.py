# small-cases.py [NMAX] : which finite graphs on at most NMAX points (47: the list of Holt and Royle ends there) with k >= 4 neighbours at
# every point can have a perfect packing in h >= 3 layers at all, BY THE COUNT OF THE LAYERS ALONE?
#
# Let c_i be the number of points that have a centre over them in layer i (c_0 = c_{h+1} = 0).  Every point of layer i is covered exactly
# once: by a centre at itself or at one of its k neighbours in the layer, or by the centre below or above it.  So for i = 1, ..., h
#         (k + 1) c_i + c_{i-1} + c_{i+1} = n          (n the number of points of the graph).
# For k >= 2 no c_i with 1 <= i <= h is 0 (then c_{i-1} + c_{i+1} = n, while each of them is at most n/(k + 1)).  So from c_1 the numbers
# follow one by one, c_{i+1} = n - (k + 1) c_i - c_{i-1}, and the pile ends where a 0 comes; a negative number rules c_1 out.  The run cannot
# go on for ever: the step can be undone, so it would have to come back to (0, c_1), and a 0 ends it.  Every n, every k and every c_1 is
# tried; the search over h is therefore complete, for every number of layers.
#
# What then settles the cases found: on a PRIME number of points a graph with all points alike is a circulant (its group of symmetries moves
# the p points transitively, so p divides its order and it has a symmetry of order p, which turns all p points in one ring; number the points
# along the ring: x is joined to y exactly when x + 1 is joined to y + 1).  A circulant is the Cayley graph of the group of whole numbers
# modulo p, which is abelian; with four neighbours or more the write-up's theorem applies: no perfect packing in three layers or more.
# The cases that are left are those that vt-search.py searched (its print-out: vt-search.out).
import sys
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 47
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
cases = []; tried = 0
for n in range(5, NMAX + 1):
    for k in range(4, n):
        for c1 in range(1, n // (k + 1) + 1):
            prev, cur, seq = 0, c1, [c1]; tried += 1
            for step in range(4 * n * n + 8):
                nxt = n - (k + 1) * cur - prev
                if nxt <= 0: break
                prev, cur = cur, nxt; seq.append(cur)
            else: raise SystemExit('the run did not end: n = %d, k = %d, c_1 = %d' % (n, k, c1))
            if nxt == 0 and len(seq) >= 3: cases.append((n, k, len(seq), seq))
print('points n from 5 to %d, neighbours k from 4 to n - 1, every first number c_1: %d runs; cases with three layers or more that pass the count: %d' % (NMAX, tried, len(cases)))
searched = {}
for line in open('/home/agent2/crosses-dims/alike/vt-search.out', encoding='utf-8'):
    import re
    m = re.search(r': (\d+) graphs on (\d+) points with (\d+) neighbours at every point \((\d+) connected\); with a perfect packing in 3 layers: (\d+) ', line)
    if m: searched[(int(m.group(2)), int(m.group(3)), 3)] = (int(m.group(1)), int(m.group(5)))
left = 0
for n, k, h, seq in cases:
    if (n * k) % 2: how = 'no graph at all: n k is odd'
    elif isprime(n): how = '%d is a prime: a graph on it with all points alike is a circulant, an abelian Cayley graph, and the theorem forbids it' % n
    elif (n, k, h) in searched and searched[(n, k, h)][1] == 0: how = 'not a prime; searched: none of the %d graphs of the list (vt-search.out)' % searched[(n, k, h)][0]
    else: how = 'NOT SETTLED'; left += 1
    print('   n = %2d, k = %d, h = %d: centres in the layers %s; %s' % (n, k, h, ', '.join(map(str, seq)), how))
    assert all((k + 1) * seq[i] + (seq[i - 1] if i else 0) + (seq[i + 1] if i + 1 < h else 0) == n for i in range(h))
print('cases not settled: %d' % left)
if left == 0: print('SO: no graph on at most %d points with all points alike and four neighbours or more has a perfect packing in three layers or more.' % NMAX)
