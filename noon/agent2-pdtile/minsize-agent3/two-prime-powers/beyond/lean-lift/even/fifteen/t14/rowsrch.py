"""T14.  For each 3-split of fourteen elements: annealing for a multiset with that split (at level 1 of 3) with many bad
signings (hash method of srch.py; moves keep every residue modulo 3), then the exact analysis (t14lib.analyse) of the best
multiset of each run and of a sample of the multisets passed, each set against the row of Theorem A14 (rows.py):
II \\ F_0, III \\ F_0, N', the whole beyond F_0; for (10,2,2) also III \\ (F_0 u N') <= 152 and II \\ (F_0 u N') <= 428.
usage: rowsrch.py SEED SECONDS_PER_RUN PART(0|1|2) MOD [MOD ...]"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from t14lib import analyse
from rows import ROWS, NP, total
m = 14
seed, secs, part = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); MODS = [int(x) for x in sys.argv[4:]]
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
def cnt(h): return 2 * int((h == 0).any(axis=1).sum())
fails = 0; checked = 0
def check(B, n, split):
    global fails, checked
    a = analyse(B, n); checked += 1
    assert a['split'] == split and a['j0'] == 1, (B, n, a['split'], split)
    II, III = ROWS[split]; bad = []
    if a['II'] > II: bad.append('II %d > %d' % (a['II'], II))
    if a['III'] > III: bad.append('III %d > %d' % (a['III'], III))
    if a['Np'] > NP: bad.append("N' %d > %d" % (a['Np'], NP))
    if a['beyond'] > total(split): bad.append('beyond %d > %d' % (a['beyond'], total(split)))
    if a['low_outside_N']: bad.append('Lemma T: bad at a d with 3^j, j < j_0, not in N')
    if len(split) == 2 and a['IIx']: bad.append('two classes: II outside F_0 and N')
    if split == (10, 2, 2):
        if a['IIIx'] > 152: bad.append('IIIx %d > 152' % a['IIIx'])
        if a['IIx'] > 428: bad.append('IIx %d > 428' % a['IIx'])
    if bad: fails += 1; print('FAILURE', split, n, sorted(B), bad, flush=True)
    return a
splits = sorted(ROWS, reverse=True); mine = [s for i, s in enumerate(splits) if i % 3 == part and s != (14,)]   # (14): no split at level 1; it is the search for N prime (srch2.py nprime)
t00 = time.time()
for split in mine:
    best = (-1, None, None); runs = 0
    for n in MODS:
        divs, w = weights(n); pdivs = [d for d in divs if d > 1]; primes = [p for p in (3, 5, 7) if n % p == 0]
        sizes = list(split) + [0] * (3 - len(split))
        B = []
        for cls, k in enumerate(sizes): B += [(3 * rng.randrange(n // 3) + cls) % n for _ in range(k)]
        h = A @ w[np.array(B)]; cur = cnt(h); t0 = time.time(); step = 0; STEPS = int(2400 * secs); runs += 1; rb = (cur, B[:])
        while step < STEPS and time.time() - t0 < secs:
            step += 1; T = 12.0 * (0.6 / 12.0) ** (step / STEPS)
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
            if step % 1500 == 0: check(B, n, split)
        a = check(rb[1], n, split)
        if a['total'] != rb[0]: print('HASH AND EXACT DIFFER', rb, a['total'], flush=True)
        if a['beyond'] > best[0]: best = (a['beyond'], n, sorted(rb[1]), a['II'], a['III'], a['Np'])
    II, III = ROWS[split]
    print('split %s: best beyond F_0 met %d (II %d, III %d, N\' %d) on Z_%d %s; row: II <= %d, III <= %d, whole <= %d; runs %d' % (split, best[0], best[3], best[4], best[5], best[1], best[2], II, III, total(split), runs), flush=True)
print('part %d seed %d: multisets analysed exactly %d, failures %d, seconds %.0f' % (part, seed, checked, fails, time.time() - t00))
