"""Further task: two more instruments for the count of the fixed multiset of twenty-six elements (13 pairs).
(1) lib24.count: the forms of exactn evaluated on every row in {-1,0,1}^13 that is still alive (no hash, no halves).
(2) the coordinator's multimitm.Counter: the test modulo one prime near 2^55 (can only count too many), by divisor.
usage: check26.py"""
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import lib24, multimitm
line = open('build26-fix.out').readline()
n = int(line.split('Z_')[1].split(',')[0]); els = [int(x) for x in line.split('[')[1].split(']')[0].split(',')]
pairs = sorted(set(els)); assert len(pairs) == 13 and sorted(pairs + pairs) == sorted(els)
t0 = time.time(); tot, first = lib24.count(pairs, n)
print('lib24.count (exact): %d; first bad at: %s; %d s' % (tot, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
t0 = time.time(); C = multimitm.Counter(n); tot2, first2 = C.count(els, by_divisor=True)
print('multimitm.Counter (one prime, %d): %d; first at: %s; %d s' % (C.P, tot2, ', '.join('%d: %d' % kv for kv in sorted(first2.items())), time.time() - t0), flush=True)
