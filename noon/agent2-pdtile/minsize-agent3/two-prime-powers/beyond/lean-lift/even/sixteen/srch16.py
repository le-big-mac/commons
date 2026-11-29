"""Sixteen elements (agent3, 29 November 2026): the annealing search of the fourteen-element text's author
(lean-lift/even/fifteen/t14/srch.py), with 16 for 14, eight pairs for seven, my sixteen-element multiset of section 31
as the seed and 15174 as the count to beat; nothing else is changed.  The original head follows.
T14, 29 November 2026.  Annealing search for multisets of fourteen elements on odd moduli with many bad signings.
Exact test by hashing: for each divisor d of n, the remainder of sum eps_b X^b modulo Phi_d (integer vector, eng.redmat)
is dotted with a fixed random integer vector (entries below 2^36); the hash is 0 if the remainder is 0, and otherwise
0 only with negligible chance; every record is recounted from count14.count (exact).  Half of the signings (first sign +).
usage: srch16.py SEED SECONDS KIND MOD [MOD ...]     KIND: rand | pairs | seed"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from count14 import count
m = 16
seed, secs, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
MODS = [int(x) for x in sys.argv[4:]]
rng = random.Random(seed); nrng = np.random.default_rng(seed)
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
W = {}
def weights(n):
    if n not in W:
        divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for k, d in enumerate(divs):
            R = eng.redmat(d); v = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64)
            wd = R @ v
            w[:, k] = wd[np.arange(n) % d]
        W[n] = (divs, w)
    return W[n]
def full(B, n):
    divs, w = weights(n)
    return A @ w[np.array(B) % n]            # 8192 x ndiv
def cnt(h): return 2 * int((h == 0).any(axis=1).sum())
BEST14 = [15, 15, 66, 66, 78, 78, 81, 81, 87, 87, 114, 114, 128, 128, 133, 133]   # sixteen elements on Z_135, 15174 (section 31)
EVEN = [(12, 2, 2), (10, 4, 2), (8, 6, 2), (8, 4, 4), (6, 6, 4), (14, 2, 0), (12, 4, 0), (10, 6, 0), (8, 8, 0)]
def start(n):
    if kind == 'seed':
        f = n // 135; B = [(b * f) % n for b in BEST14]
        for _ in range(rng.randint(1, 4)):
            B[rng.randrange(m)] = rng.randrange(n)
        return B
    if kind == 'pairs':
        P = [rng.randrange(n) for _ in range(8)]; return [x for x in P for _ in range(2)]
    if n % 3 == 0 and rng.random() < 0.8:
        sizes = list(rng.choice(EVEN)); rng.shuffle(sizes); B = []
        for cls, k in enumerate(sizes): B += [(3 * rng.randrange(n // 3) + cls) % n for _ in range(k)]
        if rng.random() < 0.5:
            B.sort(key=lambda x: x % 3); out = []
            for cls in range(3):
                E = [x for x in B if x % 3 == cls]
                if len(E) <= 8 and len(E) % 2 == 0 and rng.random() < 0.7: E = [E[i - i % 2] for i in range(len(E))]
                out += E
            B = out
        return B
    return [rng.randrange(n) for _ in range(m)]
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}
STEPS = 30000
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]
    primes = [p for p in (3, 5, 7, 11, 13) if n % p == 0]
    B = start(n); h = full(B, n); cur = cnt(h); starts += 1; runbest = cur
    T0, T1 = 28.0, 1.4
    for step in range(STEPS):
        if step % 2000 == 0 and time.time() - t0 > secs: break
        T = T0 * (T1 / T0) ** (step / STEPS)
        i = rng.randrange(m); r = rng.random()
        mates = [j for j in range(m) if j != i and B[j] == B[i]]
        if r < 0.3: new = rng.randrange(n)
        elif r < 0.6:
            d = rng.choice(pdivs); j = rng.randrange(m); new = (B[j] + d * rng.randrange(n // d)) % n
        elif r < 0.85:
            p = rng.choice(primes); new = (B[i] + (n // p) * rng.randrange(1, p)) % n
        else:
            j = rng.randrange(m); new = B[j]
        if new == B[i]: continue
        move = [i]
        if mates and rng.random() < (0.9 if kind == 'pairs' else 0.5): move.append(mates[0])
        delta = w[new] - w[B[i]]
        h2 = h + (A[:, move].sum(axis=1))[:, None] * delta[None, :]
        c = cnt(h2); evals += 1
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            for j in move: B[j] = new
            h, cur = h2, c
            if cur > runbest: runbest = cur
            if cur > best.get(n, (0,))[0]: best[n] = (cur, sorted(B))
            if cur > record:
                record = cur
                if cur >= 15000:
                    ex = count(B, n)
                    print('%.0f s: record %d on Z_%d: %s  exact recount %d %s' % (time.time() - t0, cur, n, sorted(B), ex, 'EQUAL' if ex == cur else 'DIFFERENT'), flush=True)
            if cur > 15174:
                ex = count(B, n); print('ABOVE 15174: %d on Z_%d: %s exact %d' % (cur, n, sorted(B), ex), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
print('kind %s seed %d: starts %d, counts %d, seconds %.0f; best per modulus:' % (kind, seed, starts, evals, time.time() - t0))
for n in sorted(best):
    ex = count(best[n][1], n)
    print('   Z_%d: %d (exact recount %d)  %s' % (n, best[n][0], ex, best[n][1]))
print('best of each run, by modulus: ' + '; '.join('Z_%d %d: %d runs' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d of %d' % (record, 2 ** m))
