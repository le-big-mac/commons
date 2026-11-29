"""T14, after the reports: annealing against "|N'(B)| <= 22 if N_5 is empty" (Remark N14').  Objective: the number of signings
of N' whose signs do not add up to +-10 (every signing of N_5 has sum +-10, by Lemma N14).  Hash method of srch.py; the best
multiset of every run is recounted exactly: N', N_5 (bad at 5^(i_1), sum not 0), and N' less N_5 must be at most 22, and N'
at most 22 if N_5 is empty.  usage: srchE.py SEED SECONDS MOD [MOD ...]   (moduli prime to 3)"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from t14lib import badmasks, live_levels
m = 14
seed, secs = int(sys.argv[1]), float(sys.argv[2]); MODS = [int(x) for x in sys.argv[3:]]
rng = random.Random(seed); nrng = np.random.default_rng(seed)
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
S = A.sum(axis=1); OK = (S != 0) & (np.abs(S) != 10)
W = {}
def weights(n):
    if n not in W:
        divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for k, d in enumerate(divs):
            R = eng.redmat(d); vv = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64); w[:, k] = (R @ vv)[np.arange(n) % d]
        W[n] = (divs, w)
    return W[n]
def cnt(h): return 2 * int(((h[:, 1:] == 0).any(axis=1) & OK).sum())
t0 = time.time(); runs = 0; fails = 0; hist = {}; best = (-1, None, None)
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]; primes = [p for p in (5, 7, 11, 13) if n % p == 0]
    if n % 385 == 0 and rng.random() < 0.8:          # a start near the known multisets with 22 (the first referee's on Z_385, and one of test_e.py on Z_1925)
        if n % 1925 == 0 and rng.random() < 0.5: B0, n0 = [75, 110, 250, 425, 495, 500, 650, 750, 880, 1150, 1265, 1400, 1775, 1825], 1925
        else: B0, n0 = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345], 385
        B = [(b + n0 * rng.randrange(n // n0)) % n for b in B0]
        for _ in range(rng.randint(0, 2)): B[rng.randrange(m)] = rng.randrange(n)
    else: B = [rng.randrange(n) for _ in range(m)]
    h = A @ w[np.array(B)]; cur = cnt(h); rb = (cur, B[:]); STEPS = 15000; runs += 1
    for step in range(STEPS):
        if step % 1000 == 0 and time.time() - t0 > secs: break
        T = 0.7 * (0.15 / 0.7) ** (step / STEPS)
        i = rng.randrange(m); r = rng.random(); mates = [j for j in range(m) if j != i and B[j] == B[i]]
        if r < 0.3: new = rng.randrange(n)
        elif r < 0.6:
            d = rng.choice(pdivs); j = rng.randrange(m); new = (B[j] + d * rng.randrange(n // d)) % n
        elif r < 0.85:
            p = rng.choice(primes); new = (B[i] + (n // p) * rng.randrange(1, p)) % n
        else: new = B[rng.randrange(m)]
        if new == B[i]: continue
        move = [i] + (mates[:1] if mates and rng.random() < 0.5 else [])
        h2 = h + (A[:, move].sum(axis=1))[:, None] * (w[new] - w[B[i]])[None, :]; c = cnt(h2)
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            for j in move: B[j] = new
            h, cur = h2, c
            if cur > rb[0]: rb = (cur, B[:])
    Ah, bm = badmasks(rb[1], n); s = Ah.sum(axis=1); N = np.zeros(len(s), dtype=bool)
    for d, mk in bm.items():
        if d > 1: N |= mk
    N &= s != 0; l5 = live_levels(rb[1], n, 5); n5 = (bm[5 ** min(l5)] & (s != 0)) if l5 else np.zeros(len(s), dtype=bool)
    Np, N5 = 2 * int(N.sum()), 2 * int(n5.sum()); rest = 2 * int((N & ~n5).sum()); bad = []
    if rest > 22: bad.append("N' less N_5 = %d > 22" % rest)
    if N5 == 0 and Np > 22: bad.append("N_5 empty, N' = %d > 22" % Np)
    if Np > 34: bad.append("N' = %d > 34" % Np)
    if bad: fails += 1; print('FAILURE', n, sorted(rb[1]), bad, flush=True)
    hist[(n, rest)] = hist.get((n, rest), 0) + 1
    if rest > best[0]: best = (rest, n, sorted(rb[1]), Np, N5)
print("seed %d moduli %s: runs %d, failures %d, seconds %.0f" % (seed, MODS, runs, fails, time.time() - t0))
print("   best: N' less N_5 = %d on Z_%d %s (N' %d, N_5 %d; exact)" % best)
print("   best of each run, exact (modulus, N' less N_5: runs): " + '; '.join('Z_%d %d: %d' % (n, c, k) for (n, c), k in sorted(hist.items())))
