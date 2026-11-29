"""T14.  Annealing against two pieces of the row (10,2,2): multisets with 3-split (10,2,2) at level 1 (moves keep residues
modulo 3); objective IIx = number of signings bad at some d with 3 || d, outside F_0 and outside N' (proved: at most 420 + 8),
or IIIx = number bad at some d with 9 | d, outside F_0 and N' (proved: at most 152).  Hash method of srch.py; the best of
every run is recounted exactly by t14lib.analyse and set against the row.
usage: srchS.py SEED SECONDS IIx|IIIx MOD [MOD ...]"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from t14lib import analyse, v
m = 14
seed, secs, obj = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]; MODS = [int(x) for x in sys.argv[4:]]
rng = random.Random(seed); nrng = np.random.default_rng(seed)
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
W = {}
def weights(n):
    if n not in W:
        divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for k, d in enumerate(divs):
            R = eng.redmat(d); vv = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64); w[:, k] = (R @ vv)[np.arange(n) % d]
        W[n] = (divs, w)
    return W[n]
t0 = time.time(); runs = 0; fails = 0; hist = {}; best = (-1, None, None)
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]; primes = [p for p in (3, 5, 7, 11) if n % p == 0]
    cN = [k for k, d in enumerate(divs) if d % 3 != 0]; cT = [k for k, d in enumerate(divs) if (v(3, d) == 1 if obj == 'IIx' else v(3, d) >= 2)]
    def cnt(h): return 2 * int(((h[:, cT] == 0).any(axis=1) & ~(h[:, cN] == 0).any(axis=1)).sum())
    B = [(3 * rng.randrange(n // 3) + c) % n for c in [0] * 10 + [1, 1, 2, 2]]
    if rng.random() < 0.5: B[11] = B[10]; B[13] = B[12]
    h = A @ w[np.array(B)]; cur = cnt(h); rb = (cur, B[:]); STEPS = 12000; runs += 1
    for step in range(STEPS):
        if step % 1000 == 0 and time.time() - t0 > secs: break
        T = 6.0 * (0.4 / 6.0) ** (step / STEPS)
        i = rng.randrange(m); r = rng.random(); mates = [j for j in range(m) if j != i and B[j] == B[i]]
        if r < 0.3: new = (3 * rng.randrange(n // 3) + B[i] % 3) % n
        elif r < 0.6:
            d = rng.choice(pdivs); j = rng.randrange(m); new = (B[j] + d * rng.randrange(n // d)) % n
        elif r < 0.85:
            p = rng.choice(primes); new = (B[i] + (n // p) * rng.randrange(1, p)) % n
        else: new = B[rng.randrange(m)]
        if new == B[i] or new % 3 != B[i] % 3: continue
        move = [i] + (mates[:1] if mates and rng.random() < 0.5 else [])
        h2 = h + (A[:, move].sum(axis=1))[:, None] * (w[new] - w[B[i]])[None, :]; c = cnt(h2)
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            for j in move: B[j] = new
            h, cur = h2, c
            if cur > rb[0]: rb = (cur, B[:])
    a = analyse(rb[1], n); val = a[obj]; hist[(n, val)] = hist.get((n, val), 0) + 1
    bad = []
    if a['split'] != (10, 2, 2): bad.append('split %s' % (a['split'],))
    if a['IIx'] > 428: bad.append('IIx %d > 428' % a['IIx'])
    if a['IIIx'] > 152: bad.append('IIIx %d > 152' % a['IIIx'])
    if a['Np'] > 34: bad.append("N' %d > 34" % a['Np'])
    if a['beyond'] > 614: bad.append('beyond %d > 614' % a['beyond'])
    if val != rb[0]: bad.append('hash %d and exact %d differ' % (rb[0], val))
    if bad: fails += 1; print('FAILURE', n, sorted(rb[1]), bad, flush=True)
    if val > best[0]: best = (val, n, sorted(rb[1]), a['beyond'], a['Np'], a['IIx'], a['IIIx'])
print('objective %s seed %d moduli %s: runs %d, failures %d, seconds %.0f' % (obj, seed, MODS, runs, fails, time.time() - t0))
print("   best: %s = %d on Z_%d %s (beyond F_0 %d, N' %d, IIx %d, IIIx %d)" % (obj, best[0], best[1], best[2], best[3], best[4], best[5], best[6]))
print('   best of each run (modulus, value: runs): ' + '; '.join('Z_%d %d: %d' % (n, c, k) for (n, c), k in sorted(hist.items())))
