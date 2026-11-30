"""agent3, 30 November 2026.  Annealing search over multisets of K PAIRS of equal elements on an odd modulus, for many
bad signings: my general search eighteen/srchm.py (which is the search of the fourteen-element text's author,
lean-lift/even/fifteen/t14/srch.py, made general in the number of elements) cut down to multisets of pairs.
What is taken over unchanged from srchm.py (and so from the author): the test by hashing (for each divisor d of n the
remainder of sum eps_b X^b modulo Phi_d, an integer vector, dotted with a fixed random integer vector with entries
below 2^36), the four moves (a random residue; a residue congruent to another element modulo a random divisor; a
shift by a multiple of n/p; the residue of another element), their shares 0.3, 0.3, 0.25, 0.15, the two temperatures
14 and 0.7 times 2^((M-14)/2) with M = 2K, the geometric schedule, and the exact recount of every record.
What is new here, all of it: (1) the multiset is K pairs and a move always moves a whole pair; the signings of a pair
give it the weight +2, -2 or 0 (in two ways), so the signed sums run over the rows t in {-1, 0, 1}^K with
multiplicity 2^(number of zeros); the search counts the (3^K - 1)/2 rows whose first nonzero entry is +1, twice, and
the row 0 (2^K signings, bad at every divisor): 29524 rows for twenty elements where srchm.py has 524288;
(2) SPLIT: 'free', or 'a,b,c' = the numbers of PAIRS in the classes 0, 1, 2 modulo 3, kept by the start and by
every move (a move that would leave its class is not made); (3) a seed is K residues.
Every record at or above BEAT is recounted from the definition over all 2^(2K) signings (integer remainders modulo
Phi_d, every divisor, slices of 2^14: the function exact of srchm.py).
usage: annealpairs.py K SEED SECONDS STEPS BEAT SPLIT MOD [MOD ...] [seed=n:b1,...,bK]"""
import sys, time, random, itertools
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
K, seed, secs, STEPS, BEAT, split = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
MODS = [int(x) for x in sys.argv[7:] if '=' not in x]
SEEDB = None
for x in sys.argv[7:]:
    if x.startswith('seed='):
        a, b = x[5:].split(':'); SEEDB = (int(a), [int(t) for t in b.split(',')]); assert len(SEEDB[1]) == K
SPLIT = None if split == 'free' else tuple(int(x) for x in split.split(','))
assert SPLIT is None or (len(SPLIT) == 3 and sum(SPLIT) == K and all(n % 3 == 0 for n in MODS))
m = 2 * K
rng = random.Random(seed); nrng = np.random.default_rng(seed)
ROWS = np.array([t for t in itertools.product((-1, 0, 1), repeat=K) if any(t) and next(x for x in t if x) == 1], dtype=np.int8)
assert len(ROWS) == (3 ** K - 1) // 2
WT = (2 ** (ROWS == 0).sum(axis=1)).astype(np.int64)
assert (1 << K) + 2 * int(WT.sum()) == 1 << m
COL = [ROWS[:, i].astype(np.int64) for i in range(K)]
W = {}; RED = {}
def red(d):
    if d not in RED: RED[d] = np.array(eng.redmat(d), dtype=np.int64).reshape(d, -1)
    return RED[d]
def weights(n):
    if n not in W:
        divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for k, d in enumerate(divs):
            R = red(d); v = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64)
            wd = R @ v
            w[:, k] = wd[np.arange(n) % d]
        W[n] = (divs, w)
    return W[n]
def full(P, n):
    divs, w = weights(n)
    return ROWS.astype(np.int64) @ w[np.array(P) % n]
def cnt(h): return (1 << K) + 2 * int(WT[(h == 0).any(axis=1)].sum())
def exact(B, n):
    """the number of bad signings from the definition, in integers, in slices (srchm.py's)"""
    idx = np.arange(1 << (m - 1), dtype=np.int64)
    bad = np.zeros(len(idx), dtype=bool); Bn = np.array(B)
    for d in eng.divisors(n):
        R = red(d)[Bn % d]
        for s in range(0, len(idx), 1 << 14):
            A = np.ones((min(1 << 14, len(idx) - s), m), dtype=np.int64)
            A[:, 1:] = 1 - 2 * ((idx[s:s + (1 << 14), None] >> np.arange(m - 1)[None, :]) & 1)
            V = A @ R
            bad[s:s + (1 << 14)] |= ~np.any(V != 0, axis=1)
    return 2 * int(bad.sum())
def start(n):
    if SEEDB:
        n0, P0 = SEEDB; f = n // n0 if n % n0 == 0 else 1; P = [(b * f) % n for b in P0]
        if SPLIT is not None: assert tuple(sum(1 for b in P if b % 3 == c) for c in range(3)) == SPLIT
        for _ in range(rng.randint(1, 3)):
            i = rng.randrange(K); P[i] = (3 * rng.randrange(n // 3) + P[i] % 3) % n if SPLIT is not None else rng.randrange(n)
        return P
    if SPLIT is None: return [rng.randrange(n) for _ in range(K)]
    return [3 * rng.randrange(n // 3) + c for c in range(3) for _ in range(SPLIT[c])]
def split_of(P): return tuple(sorted((2 * sum(1 for b in P if b % 3 == c) for c in range(3)), reverse=True))
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}
T0, T1 = 14.0 * 2 ** ((m - 14) / 2), 0.7 * 2 ** ((m - 14) / 2)
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]
    primes = [p for p in (3, 5, 7, 11, 13) if n % p == 0]
    P = start(n); h = full(P, n); cur = cnt(h); starts += 1; runbest = cur
    for step in range(STEPS):
        if step % 500 == 0 and time.time() - t0 > secs: break
        T = T0 * (T1 / T0) ** (step / STEPS)
        i = rng.randrange(K); r = rng.random()
        if r < 0.3: new = rng.randrange(n)
        elif r < 0.6:
            d = rng.choice(pdivs); j = rng.randrange(K); new = (P[j] + d * rng.randrange(n // d)) % n
        elif r < 0.85:
            p = rng.choice(primes); new = (P[i] + (n // p) * rng.randrange(1, p)) % n
        else:
            j = rng.randrange(K); new = P[j]
        if new == P[i]: continue
        if SPLIT is not None and new % 3 != P[i] % 3: continue
        h2 = h + COL[i][:, None] * (w[new] - w[P[i]])[None, :]
        c = cnt(h2); evals += 1
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            P[i] = new; h, cur = h2, c
            if cur > runbest: runbest = cur
            if cur > best.get(n, (0,))[0]: best[n] = (cur, sorted(P))
            if cur > record:
                record = cur
                if cur >= BEAT:
                    B = sorted(b for b in P for _ in (0, 1)); ex = exact(B, n)
                    print('%.0f s: record %d on Z_%d, first split %s: %s  exact recount %d %s' % (time.time() - t0, cur, n, split_of(P), B, ex, 'EQUAL' if ex == cur else 'DIFFERENT'), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
print('K %d pairs, split %s, seed %d: starts %d, counts %d, seconds %.0f; best per modulus:' % (K, split, seed, starts, evals, time.time() - t0))
for n in sorted(best):
    B = sorted(b for b in best[n][1] for _ in (0, 1)); ex = exact(B, n)
    print('   Z_%d: %d (exact recount %d %s), first split %s: %s' % (n, best[n][0], ex, 'EQUAL' if ex == best[n][0] else 'DIFFERENT', split_of(best[n][1]), B))
print('best count of each start, by modulus: ' + '; '.join('Z_%d %d: %d starts' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d of %d (the count to beat was %d)' % (record, 2 ** m, BEAT))
