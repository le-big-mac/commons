# validation of rcount.py: (1) against the slow polynomial counter on small moduli; (2) the brief's multiset.
import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t17b')
from rcount import *
rng = random.Random(7)
t = time.time()
nfail = 0; ncase = 0
for n in (15, 21, 45, 105, 75, 225, 35, 175, 315, 63, 27, 25, 125, 49):
    for trial in range(6):
        m = rng.choice((5, 6, 7, 8, 9, 10))
        # structured multisets: few residues, to make bad signings frequent
        pool = [rng.randrange(n) for _ in range(rng.choice((2, 3, 4, 6, n)))]
        B = [rng.choice(pool) if rng.random() < 0.6 else rng.randrange(n) for _ in range(m)]
        a = count_bad(B, n); b = count_bad_slow(B, n)
        ncase += 1
        if a != b:
            nfail += 1
            print('DIFFER', n, B, a, b)
print('small moduli: cases', ncase, 'differences', nfail, 'seconds', round(time.time() - t, 1))
B = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
t = time.time()
bs = bad_sets(B, 255255)
tot = None
for d in bs:
    tot = bs[d].copy() if tot is None else (tot | bs[d])
print('brief multiset: bad', 2 * int(tot.sum()), 'seconds', round(time.time() - t, 2))
print({d: 2 * int(v.sum()) for d, v in bs.items() if v.any()})
