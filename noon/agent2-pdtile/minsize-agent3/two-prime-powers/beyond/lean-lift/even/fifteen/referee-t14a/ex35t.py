# Exhaustive on Z_35: every multiset of fourteen elements with all seven classes modulo 7 occupied (level 1 of 7 live),
# up to permutations of the classes modulo 7 of equal size and of the classes modulo 5.
# usage: ex35t.py SECONDS first last   (the partitions of 14 into seven parts >= 1, numbered from 0)
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14a')
import rlib
from rlib import check14, crt
from deep import tables

T0 = time.time()


def parts(n, k, mx=None):
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for x in range(min(n, mx), 0, -1):
        for rest in parts(n - x, k - 1, x):
            yield (x,) + rest


seconds = float(sys.argv[1])
P = list(parts(14, 7))
first, last = int(sys.argv[2]), int(sys.argv[3])
total = failures = 0
allmax_empty = 0
for rs in P[first:last]:
    k = 0
    mxx = mxe = mxd = mxt = 0
    done = True
    for cols in tables(rs, 5, list(rs)):
        B = sorted(crt((a, c), (5, 7)) for a, col in enumerate(cols) for c, kk in enumerate(col) for _ in range(kk))
        tot, fails, info = check14(B, 35)
        k += 1
        if fails:
            failures += 1
            print('FAILURE', 35, B, fails, flush=True)
        mxx = max(mxx, info['n7x'])
        mxt = max(mxt, tot)
        if info['n5']:
            mxd = max(mxd, tot - info['n5'])
        else:
            mxe = max(mxe, tot)
        if k % 1000 == 0 and time.time() - T0 > seconds:
            done = False
            break
    total += k
    allmax_empty = max(allmax_empty, mxe)
    print("Z_35, classes modulo 7 of sizes %s, every distribution modulo 5: tables %d%s; largest |N_7x| %d; largest N' %d; largest N' beside N_5 empty %d; largest N' - |N_5| beside N_5 not empty %d"
          % (rs, k, '' if done else ' (STOPPED BY TIME, NOT EXHAUSTED)', mxx, mxt, mxe, mxd), flush=True)
    if not done:
        break
print('ex35t partitions', first, 'to', last, 'of', len(P), ': tables in all', total, ', failures', failures, ", largest N' beside N_5 empty", allmax_empty, ', seconds %.0f' % (time.time() - T0))
