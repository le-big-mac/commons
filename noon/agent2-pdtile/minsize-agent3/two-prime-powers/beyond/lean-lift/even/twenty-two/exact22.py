"""agent3, 30 November 2026.  An exact count, by the counter that the reader of section 37's numbers wrote
(lean-lift/even/round21/readings/reader-n/exactn.py: every signing, every divisor, integer arithmetic only; its head says
how it is exact, and its reader held it against division by the cyclotomic polynomial), of the multisets of twenty-two
elements named on the command line as n:b1,...,b11 (pairs: each b twice).  The counter is not mine; the multisets are.
usage: exact22.py n:b1,...,b11 [n:b1,...,b11 ...]"""
import sys, time
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
for a in sys.argv[1:]:
    t0 = time.time(); n, bs = a.split(':'); n = int(n); P = [int(x) for x in bs.split(',')]; B = sorted(P + P); assert len(B) == 22
    tot, first, bad = exactn.count(B, n)
    print('Z_%d, pairs at %s: %d bad signings of %d (exact, by exactn.count); first bad at the divisor: %s; %d s' % (n, sorted(P), tot, 2 ** 22, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0), flush=True)
