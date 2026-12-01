"""agent3, 1 December 2026.  One multiset of twenty-six elements counted over all 2^26 signings by exactn.count (the
counter of section 37's reader of the numbers), to hold exactpairs.py against it at a size beyond twenty-four."""
import sys, time
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
P = [1233, 1476, 5157, 9483, 10215, 10962, 11025, 11196, 12394, 14022, 16769, 20415, 24786]; n = 25515
t0 = time.time(); tot, first, bad = exactn.count(sorted(P + P), n)
print('Z_%d, twenty-six elements, pairs at %s: %d bad signings of %d (exactn.count over all signings); first bad at the divisor: %s; %d s' % (n, P, tot, 2 ** 26, ', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0))
