"""T14.  Annealing search, second version (the method of srch.py: exact hashing of the remainders modulo Phi_d, every record
recounted by count14.count for the objective 'total').
usage: srch2.py SEED SECONDS OBJ KIND MOD [MOD ...] [seed=n:b1,b2,...]
OBJ: total (all bad signings) | nprime (bad at a divisor prime to 3, signs not adding up to 0)
KIND: rand | pairs | seed (start from the multiset given by seed=, spread to the modulus, a few elements moved; with
'pairs' in the name of the kind equal elements are moved together)"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from count14 import count
m = 14
seed, secs, obj, kind = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
MODS = [int(x) for x in sys.argv[5:] if '=' not in x]
SEEDB = None
for x in sys.argv[5:]:
    if x.startswith('seed='):
        a, b = x[5:].split(':'); SEEDB = (int(a), [int(t) for t in b.split(',')])
rng = random.Random(seed); nrng = np.random.default_rng(seed)
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
W = {}
def redrows(d, v):
    """dot products of the rows of redmat(d) with v, without storing the matrix when d is large"""
    if d <= 1300: return eng.redmat(d) @ v
    phi = np.array(eng.cyclo(d), dtype=np.int64); k = len(phi) - 1; cur = np.zeros(k, dtype=np.int64); cur[0] = 1; out = np.zeros(d, dtype=np.int64)
    for j in range(d):
        out[j] = int(cur @ v); top = int(cur[-1]); cur = np.roll(cur, 1); cur[0] = 0
        if top: cur -= top * phi[:k]
    return out
def weights(n):
    if n not in W:
        divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for k, d in enumerate(divs):
            phi = len(eng.cyclo(d)) - 1; v = nrng.integers(1, 1 << 36, size=phi, dtype=np.int64)
            wd = redrows(d, v); w[:, k] = wd[np.arange(n) % d]
        W[n] = (divs, w)
    return W[n]
def full(B, n): return A @ weights(n)[1][np.array(B) % n]
def cnt(h, cols):
    if obj == 'total': return 2 * int((h == 0).any(axis=1).sum())
    return 2 * int(((h[:, cols] == 0).any(axis=1) & (h[:, 0] != 0)).sum())
EVEN = [(10, 2, 2), (8, 4, 2), (6, 6, 2), (6, 4, 4), (12, 2, 0), (10, 4, 0), (8, 6, 0)]
def start(n):
    if kind.startswith('seed'):
        n0, B0 = SEEDB; f = n // n0; B = [(b * 1 + n0 * rng.randrange(f)) % n for b in B0] if 'lift' in kind else [(b * f) % n for b in B0]
        if 'pairs' in kind:                      # keep equal elements equal
            seen = {}
            for i, b in enumerate(B0):
                if b in seen: B[i] = B[seen[b]]
                else: seen[b] = i
        for _ in range(rng.randint(0, 3)):
            i = rng.randrange(m); new = rng.randrange(n)
            for j in [j for j in range(m) if B[j] == B[i]] if 'pairs' in kind else [i]: B[j] = new
        return B
    if kind == 'pairs':
        P = [rng.randrange(n) for _ in range(7)]; return [x for x in P for _ in range(2)]
    if n % 3 == 0 and rng.random() < 0.8:
        sizes = list(rng.choice(EVEN)); rng.shuffle(sizes); B = []
        for cls, k in enumerate(sizes): B += [(3 * rng.randrange(n // 3) + cls) % n for _ in range(k)]
        return B
    return [rng.randrange(n) for _ in range(m)]
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}
STEPS = 20000; THRESH = 4038 if obj == 'total' else 10 ** 9; shown = set()
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]
    cols = [k for k, d in enumerate(divs) if d % 3 != 0 and d > 1]
    primes = [p for p in (3, 5, 7, 11, 13) if n % p == 0]
    B = start(n); h = full(B, n); cur = cnt(h, cols); starts += 1; runbest = cur
    T0, T1 = (14.0, 0.7) if obj == 'total' else (4.0, 0.4)
    if kind.startswith('seed'): T0 = T0 / 3
    for step in range(STEPS):
        if step % 1000 == 0 and time.time() - t0 > secs: break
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
        if mates and rng.random() < (0.9 if 'pairs' in kind else 0.5): move += mates if 'pairs' in kind else mates[:1]
        delta = w[new] - w[B[i]]
        h2 = h + (A[:, move].sum(axis=1))[:, None] * delta[None, :]
        c = cnt(h2, cols); evals += 1
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            for j in move: B[j] = new
            h, cur = h2, c
            if cur > runbest: runbest = cur
            if cur > best.get(n, (0,))[0]: best[n] = (cur, sorted(B))
            if cur > record:
                record = cur
                ex = count(B, n) if obj == 'total' else -1
                print('%.0f s: record %d on Z_%d: %s  exact recount (total) %d' % (time.time() - t0, cur, n, sorted(B), ex), flush=True)
            if cur > THRESH and (n, cur) not in shown:
                shown.add((n, cur)); ex = count(B, n); print('ABOVE %d: %d on Z_%d: %s exact %d' % (THRESH, cur, n, sorted(B), ex), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
print('obj %s kind %s seed %d: starts %d, counts %d, seconds %.0f; best per modulus:' % (obj, kind, seed, starts, evals, time.time() - t0))
for n in sorted(best):
    print('   Z_%d: %d  %s' % (n, best[n][0], best[n][1]))
print('best of each run, by modulus: ' + '; '.join('Z_%d %d: %d runs' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d' % record)
