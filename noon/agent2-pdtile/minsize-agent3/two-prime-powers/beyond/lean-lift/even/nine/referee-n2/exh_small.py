# Every multiset of nine elements containing 0 on Z_n (translation does not change the bad set), all statements checked.
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
t0 = time.time()
for n in [int(x) for x in sys.argv[1:]]:
    stats = new_stats(); buf = []
    CH = max(200, 200000//n)
    for tail in itertools.combinations_with_replacement(range(n), 8):
        buf.append((0,)+tail)
        if len(buf) == CH: run_chunk(np.array(buf), n, stats); buf = []
        if time.time()-t0 > 690: print('STOPPED BY THE CLOCK at', stats['n']); break
    if buf: run_chunk(np.array(buf), n, stats)
    report(stats, 'all multisets of nine containing 0 on Z_%d (%d s)' % (n, time.time()-t0))
