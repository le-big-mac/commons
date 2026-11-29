# Exhaustive on Z_(p*q): every multiset of fourteen elements with all q classes modulo q occupied (level 1 of q live),
# every distribution over the classes modulo p; up to permutations of the classes modulo q of equal size and of the classes modulo p.
# usage: exq.py q p SECONDS      (q = 11 or 13, p = 5 or 7)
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


q, p, seconds = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
n = p * q
total = failures = 0
for rs in parts(14, q):
    k = 0
    mx11 = mxt = 0
    st11 = set()
    done = True
    for cols in tables(rs, p, list(rs)):
        B = sorted(crt((a, c), (p, q)) for a, col in enumerate(cols) for c, kk in enumerate(col) for _ in range(kk))
        tot, fails, info = check14(B, n)
        k += 1
        if fails:
            failures += 1
            print('FAILURE', n, B, fails, flush=True)
        mx11 = max(mx11, info['n11'])
        mxt = max(mxt, tot)
        if info['n11']:
            st11.add(info['st5'])
        if k % 1000 == 0 and time.time() - T0 > seconds:
            done = False
            break
    total += k
    print("Z_%d, classes modulo %d of sizes %s, every distribution modulo %d: tables %d%s; largest N' %d; largest |N_11| %d, met with the structures of 5: %s"
          % (n, q, rs, p, k, '' if done else ' (STOPPED BY TIME, NOT EXHAUSTED)', mxt, mx11, sorted(st11)), flush=True)
    if not done:
        break
print('exq', q, p, ': tables in all', total, ', failures', failures, ', seconds %.0f' % (time.time() - T0))
