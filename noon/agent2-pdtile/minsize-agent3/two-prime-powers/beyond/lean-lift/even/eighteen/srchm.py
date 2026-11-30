"""agent3, 29 November 2026.  Annealing search for multisets of M elements on odd moduli with many bad signings:
the search of the fourteen-element text's author (lean-lift/even/fifteen/t14/srch.py) made general in M.
What is the author's: the method (exact test by hashing: for each divisor d of n the remainder of sum eps_b X^b modulo
Phi_d, an integer vector, is dotted with a fixed random integer vector with entries below 2^36; half of the signings,
first sign +), the moves (a random residue; a residue congruent to another element modulo a random divisor; a shift by
a multiple of n/p; the residue of another element; with an equal element the pair moves together nine times in ten
for the kind 'pairs'), and the annealing schedule's shape.
What is changed against srch.py, all of it: (1) M, the number of elements, is the first argument (srch.py: 14);
(2) the two temperatures are 14 and 0.7 times 2^((M-14)/2) (srch.py: 14 and 0.7; my srch16.py of this afternoon had
28 and 1.4 for sixteen, which is this rule); (3) the number of steps of one start is an argument (srch.py: 30000);
(4) the only kinds of start are 'pairs' (M/2 random pairs of equal elements) and 'seed' (a given multiset, spread to
the modulus when its own modulus divides it, with one to four elements moved); the kind 'rand' and its lists are left
out; (5) every record at or above the count to beat is recounted EXACTLY by a counter written here (integer
remainders modulo Phi_d, every divisor, in slices of 2^14 signings), not by count14.py, whose products would need
1.8 GB for twenty elements on Z_945; (6) the printing thresholds are the count to beat.
usage: srchm.py M SEED SECONDS STEPS BEAT KIND MOD [MOD ...] [seed=n:b1,b2,...]"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
m, seed, secs, STEPS, BEAT, kind = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
MODS = [int(x) for x in sys.argv[7:] if '=' not in x]
SEEDB = None
for x in sys.argv[7:]:
    if x.startswith('seed='):
        a, b = x[5:].split(':'); SEEDB = (int(a), [int(t) for t in b.split(',')]); assert len(SEEDB[1]) == m
assert kind in ('pairs', 'seed') and m % 2 == 0 and (kind == 'pairs' or SEEDB)
rng = random.Random(seed); nrng = np.random.default_rng(seed)
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int8); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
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
def full(B, n):
    divs, w = weights(n)
    return A.astype(np.int64) @ w[np.array(B) % n]
def cnt(h): return 2 * int((h == 0).any(axis=1).sum())
def exact(B, n):
    """the number of bad signings from the definition, in integers, in slices"""
    bad = np.zeros(len(idx), dtype=bool); Bn = np.array(B)
    for d in eng.divisors(n):
        R = red(d)[Bn % d]
        for s in range(0, len(idx), 1 << 14):
            V = A[s:s + (1 << 14)].astype(np.int64) @ R
            bad[s:s + (1 << 14)] |= ~np.any(V != 0, axis=1)
    return 2 * int(bad.sum())
def start(n):
    if kind == 'seed':
        n0, B0 = SEEDB; f = n // n0 if n % n0 == 0 else 1; B = [(b * f) % n for b in B0]
        for _ in range(rng.randint(1, 4)): B[rng.randrange(m)] = rng.randrange(n)
        return B
    P = [rng.randrange(n) for _ in range(m // 2)]; return [x for x in P for _ in range(2)]
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}
T0, T1 = 14.0 * 2 ** ((m - 14) / 2), 0.7 * 2 ** ((m - 14) / 2)
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]
    primes = [p for p in (3, 5, 7, 11, 13) if n % p == 0]
    B = start(n); h = full(B, n); cur = cnt(h); starts += 1; runbest = cur
    for step in range(STEPS):
        if step % 500 == 0 and time.time() - t0 > secs: break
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
        h2 = h + (A[:, move].sum(axis=1, dtype=np.int64))[:, None] * delta[None, :]
        c = cnt(h2); evals += 1
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            for j in move: B[j] = new
            h, cur = h2, c
            if cur > runbest: runbest = cur
            if cur > best.get(n, (0,))[0]: best[n] = (cur, sorted(B))
            if cur > record:
                record = cur
                if cur >= BEAT:
                    ex = exact(B, n)
                    print('%.0f s: record %d on Z_%d: %s  exact recount %d %s' % (time.time() - t0, cur, n, sorted(B), ex, 'EQUAL' if ex == cur else 'DIFFERENT'), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
print('M %d kind %s seed %d: starts %d, counts %d, seconds %.0f; best per modulus:' % (m, kind, seed, starts, evals, time.time() - t0))
for n in sorted(best):
    ex = exact(best[n][1], n)
    print('   Z_%d: %d (exact recount %d)  %s' % (n, best[n][0], ex, best[n][1]))
print('best count of each start, by modulus: ' + '; '.join('Z_%d %d: %d starts' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d of %d (the count to beat was %d)' % (record, 2 ** m, BEAT))
