# Every 3-tree of depth two on nine labelled elements (pairs: a partition into at most three blocks, each block split into
# at most three), with (a) on Z_45: each of the five kinds of full partitions modulo 5; (b) on Z_315: the classes modulo 7
# of sizes (3,1,1,1,1,1,1) and the classes modulo 5 of sizes (5,1,1,1,1), the block of five meeting the block of three in
# t = 0, 1, 2, 3 elements (all cases up to renaming).  All statements checked on every configuration.
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
t0 = time.time(); which = sys.argv[1]; sel = [int(x) for x in sys.argv[2].split(',')]
def rgs(m, kmax):
    def rec(pref, mx):
        if len(pref) == m: yield tuple(pref); return
        for v in range(min(mx+1, kmax-1)+1): yield from rec(pref+[v], max(mx, v))
    if m == 0: yield ()
    else: yield from rec([0], 0)
SUB = {k: list(rgs(k, 3)) for k in range(0, 10)}
trees = []
for P1 in rgs(9, 3):
    blocks = [[e for e in range(9) if P1[e] == t] for t in range(max(P1)+1)]
    for combo in itertools.product(*[SUB[len(b)] for b in blocks]):
        r = [0]*9
        for b, sub in zip(blocks, combo):
            for e, s in zip(b, sub): r[e] = P1[e] + 3*s
        trees.append(r)
T9 = np.array(trees); print('3-trees of depth two on nine labelled elements:', len(T9), flush=True)
if which == '45':
    n = 45; kinds = [[0,0,0,0,0,1,2,3,4], [0,0,0,0,1,1,2,3,4], [0,0,0,1,1,1,2,3,4], [0,0,0,1,1,2,2,3,4], [0,0,1,1,2,2,3,3,4]]
    jobs = [('classes modulo 5: %s' % kinds[t], (T9*10 + np.array(kinds[t])[None, :]*36) % 45) for t in sel]
else:
    n = 315; r7 = np.array([0, 0, 0, 1, 2, 3, 4, 5, 6]); jobs = []
    for t in sel:
        heavy = list(range(t)) + list(range(3, 8-t)); r5 = [0]*9; s = 1
        for e in range(9):
            if e not in heavy: r5[e] = s; s += 1
        assert s == 5 and len(heavy) == 5
        jobs.append(('block of five of 5 meets the block of three of 7 in %d' % t, (T9*280 + np.array(r5)[None, :]*126 + r7[None, :]*225) % 315))
CH = 6000 if n == 45 else 800
for name, Bs in jobs:
    stats = new_stats(); stopped = False
    for a in range(0, len(Bs), CH):
        run_chunk(Bs[a:a+CH], n, stats)
        if time.time()-t0 > 670: stopped = True; break
    if stopped: print('STOPPED BY THE CLOCK after', stats['n'], 'of', len(Bs))
    report(stats, 'Z_%d, %s (%d s)' % (n, name, time.time()-t0))
    if stopped: break
