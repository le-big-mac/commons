"""agent3, 1 December 2026.  An exact count, by the counter that the reader of section 37's numbers wrote
(lean-lift/even/round21/readings/reader-n/exactn.py: every signing, every divisor, integer arithmetic only), of
multisets of twenty-four elements named on the command line as n:b1,...,b24.  The counter is not mine; the multisets are.
usage: exact24.py n:b1,...,b24 [n:b1,...,b24 ...]"""
import sys, time
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
for a in sys.argv[1:]:
    t0 = time.time(); n, bs = a.split(':'); n = int(n); B = sorted(int(x) for x in bs.split(',')); assert len(B) == 24
    tot, first, bad = exactn.count(B, n)
    print('Z_%d, %s: %d bad signings of %d (exact, by exactn.count); first bad at the divisor: %s; %d s' % (n, B, tot, 2 ** 24, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
