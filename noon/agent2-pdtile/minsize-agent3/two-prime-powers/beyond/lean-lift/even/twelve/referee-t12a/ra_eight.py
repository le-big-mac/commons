# beta(8) = 39/128 (used with no slack in the row (8,2,2)): eight elements have at most 8 bad signings outside "sum 0".
# usage: ra_eight.py all n      all multisets of eight elements containing 0 on Z_n
#        ra_eight.py rand seed secs
import sys, time, random, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twelve/referee-t12a')
import numpy as np
from rlib import *
from ra_common import *
mode = sys.argv[1]
t0 = time.time()
S = signs(8)
F0 = S.sum(axis=1) == 0
hist = {}
fails = []
cnt = 0
def handle(B, n):
    global cnt
    bad = np.zeros(256, dtype=bool)
    for d in divisors(n):
        if d > 1:
            bad |= bad_at(B, d)
    c = int((bad & ~F0).sum())
    cnt += 1
    hist[c] = hist.get(c, 0) + 1
    if c > 8:
        fails.append((n, list(B), c))
        print('FAILURE', n, list(B), c, flush=True)
    return c
if mode == 'all':
    n = int(sys.argv[2])
    for rest in itertools.combinations_with_replacement(range(n), 7):
        handle((0,) + rest, n)
    desc = 'ALL multisets of eight elements containing 0 on Z_%d' % n
else:
    seed, secs = int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(seed)
    moduli = [27, 45, 63, 75, 81, 105, 135, 189, 225, 315, 405, 525, 945]
    bymod = {}
    while time.time() - t0 < secs:
        n = rng.choice(moduli)
        handle(tree_multiset(rng, 8, n), n)
        bymod[n] = bymod.get(n, 0) + 1
    desc = 'tree-shaped random multisets of eight elements, seed %d, by modulus %r' % (seed, dict(sorted(bymod.items())))
print('==', desc)
print('  multisets', cnt, ' numbers of bad signings outside sum 0 met (allowed: at most 8):', dict(sorted(hist.items())))
print('  FAILURES:', len(fails), fails[:5])
print('seconds: %d' % (time.time() - t0))
