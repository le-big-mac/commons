# The rest of Z_25: the multisets of nine containing 0 after the first 8912000 (in the order of the first run).
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
import math
t0 = time.time(); n = 25; skip = 8912000
stats = new_stats(); buf = []; CH = max(200, 200000//n); total = 0
for tail in itertools.islice(itertools.combinations_with_replacement(range(n), 8), skip, None):
    buf.append((0,)+tail); total += 1
    if len(buf) == CH: run_chunk(np.array(buf), n, stats); buf = []
if buf: run_chunk(np.array(buf), n, stats)
print('all multisets of nine containing 0 on Z_25:', math.comb(32, 8), '; skipped (done in the first run):', skip, '; done here:', total)
report(stats, 'the rest of Z_25 (%d s)' % (time.time()-t0))
