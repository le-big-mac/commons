"""T20's search: multisets of twenty elements made of K pairs of equal elements and S single elements (2K + S = 20),
on odd moduli, for many bad signings.  The method's shape (a hash value for every row and every divisor, changed in
place when an entry moves; annealing with a geometric schedule; the moves) is that of T18's srch18.py (which names
eighteen/srchm.py and T14's author for it); the rows by pairs ({-1,0,1} for a pair, with the weight 2^(zeros)) are
those of twenty/annealpairs.py.  New here: pairs AND singles together (rows in {-1,0,1}^K x {+-1}^S, a pair counted
with the coefficient 2), with lib22's tensor form of the hash values so that moduli with 11, 13, 49 cost no large
matrices.  Every record at or above BEAT is recounted from the definition by lib22.count over all 2^20 signings.
usage: mix20.py K S SEED SECONDS STEPS BEAT KIND HOLD MOD [MOD ...] [seed=n:b1,...,b(K+S)] [tscale=x]
   KIND: rand | seed | both (seed and rand in turn);  HOLD: 0 free; 1 every entry keeps its residue modulo 3;
   2 the singles keep theirs (a random start then puts the first two singles into two different classes modulo 3)"""
import sys, time, random, itertools
import numpy as np
import lib22
K, S, seed, secs, STEPS, BEAT, kind, HOLD = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7], int(sys.argv[8])
MODS = [int(x) for x in sys.argv[9:] if '=' not in x]
SEEDB = None; TSCALE = 1.0
for x in sys.argv[9:]:
    if x.startswith('seed='):
        a, b = x[5:].split(':'); SEEDB = (int(a), [int(t) for t in b.split(',')]); assert len(SEEDB[1]) == K + S
    if x.startswith('tscale='): TSCALE = float(x[7:])
m = 2 * K + S; E = K + S; assert m == 22
rng = random.Random(seed); nrng = np.random.default_rng(seed)
ROWS = np.array([t for t in itertools.product(*([(-1, 0, 1)] * K + [(-1, 1)] * S)) if any(t) and next(x for x in t if x) == 1], dtype=np.int8)
WT = (2 ** (ROWS[:, :K] == 0).sum(axis=1)).astype(np.int64)
BASE = (1 << K) if S == 0 else 0
assert BASE + 2 * int(WT.sum()) == 1 << m
COEF = np.array([2] * K + [1] * S, dtype=np.int64)
COL = [ROWS[:, i].astype(np.int64) * COEF[i] for i in range(E)]
W = {}
def weights(n):
    if n not in W:
        divs = lib22.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64); bb = np.arange(n)
        for k, d in enumerate(divs):
            if d == 1: w[:, k] = 1; continue
            pf = lib22.ppfac(d)
            T = nrng.integers(1, 1 << 40, size=[q - q // p for p, q in pf], dtype=np.int64)
            for i, (p, q) in enumerate(pf):
                T = np.moveaxis(np.tensordot(lib22.Rq(p, q), T, axes=([1], [i])), 0, i)
            w[:, k] = T[tuple(bb % q for p, q in pf)]
        W[n] = (divs, w)
    return W[n]
def full(P, n):
    divs, w = weights(n)
    return (ROWS.astype(np.int64) * COEF[None, :]) @ w[np.array(P) % n]
def cnt(h): return BASE + 2 * int(WT[(h == 0).any(axis=1)].sum())
def expand(P): return sorted([b for b in P[:K] for _ in (0, 1)] + list(P[K:]))
def start(n, k):
    if k == 'seed':
        n0, P0 = SEEDB; f = n // n0 if n % n0 == 0 else 1; P = [(b * f) % n for b in P0]
        for _ in range(rng.randint(1, 3)):
            i = rng.randrange(E); P[i] = (3 * rng.randrange(n // 3) + P[i] % 3) % n if (HOLD == 1 or (HOLD == 2 and i >= K)) else rng.randrange(n)
        return P
    P = [rng.randrange(n) for _ in range(E)]
    if HOLD == 2 and S >= 2:
        c = rng.sample(range(3), 2)
        for j in range(2): P[K + j] = 3 * rng.randrange(n // 3) + c[j]
    return P
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}; bysplit = {}
T0, T1 = TSCALE * 14.0 * 2 ** ((m - 14) / 2), TSCALE * 0.7 * 2 ** ((m - 14) / 2)
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]
    pf = lib22.ppfac(n); primes = [p for p, q in pf]
    k = kind if kind != 'both' else ('seed' if starts % 2 == 0 else 'rand')
    P = start(n, k); h = full(P, n); cur = cnt(h); starts += 1; runbest = cur
    for step in range(STEPS):
        if step % 200 == 0 and time.time() - t0 > secs: break
        T = T0 * (T1 / T0) ** (step / STEPS)
        i = rng.randrange(E); r = rng.random(); move = [i]; news = None
        if r < 0.15: new = rng.randrange(n)
        elif r < 0.30:
            d = rng.choice(pdivs); j = rng.randrange(E); new = (P[j] + d * rng.randrange(n // d)) % n
        elif r < 0.50:
            p = rng.choice(primes); new = (P[i] + (n // p) * rng.randrange(1, p)) % n
        elif r < 0.65:
            p, q = rng.choice(pf); new = (P[i] + (n // q) * rng.randrange(1, q)) % n
        elif r < 0.80:
            p, q = rng.choice(pf); j = rng.randrange(E); u = (n // q) * pow(n // q, -1, q) % n
            new = (P[i] + u * (P[j] - P[i])) % n
        elif r < 0.90:
            j = rng.randrange(E); new = P[j]
        else:
            if len(pf) < 2: continue
            p, q = rng.choice(pf); qq = q // (p ** rng.randrange(0, 3)) if q > p else q
            qq = max(qq, p); p2 = rng.choice([x for x in primes if x != p]); sh = (n // p2) * rng.randrange(1, p2)
            move = [j for j in range(E) if (P[j] - P[i]) % qq == 0]
            if len(move) == E: continue
            news = [(P[j] + sh) % n for j in move]
        if news is None:
            if new == P[i]: continue
            news = [new]
        if HOLD and any((x - P[j]) % 3 and (HOLD == 1 or j >= K) for j, x in zip(move, news)): continue
        h2 = h.copy()
        for j, x in zip(move, news): h2 += COL[j][:, None] * (w[x] - w[P[j]])[None, :]
        c = cnt(h2); evals += 1
        if c >= cur or rng.random() < np.exp((c - cur) / T):
            for j, x in zip(move, news): P[j] = x
            h, cur = h2, c
            if cur > runbest: runbest = cur
            B = expand(P); sp = lib22.classes(B, 3)
            if cur > bysplit.get(sp, (0,))[0]: bysplit[sp] = (cur, n, B)
            if cur > best.get(n, (0,))[0]: best[n] = (cur, B)
            if cur > record:
                record = cur
                if cur >= BEAT:
                    ex = lib22.count(B, n)
                    print('%.0f s: record %d on Z_%d, first split %s: %s  exact recount %d %s' % (time.time() - t0, cur, n, sp, B, ex, 'EQUAL' if ex == cur else 'DIFFERENT'), flush=True)
    chk = cnt(full(P, n))
    if chk != cur: print('INCONSISTENT state at the end of a start: %d against %d' % (chk, cur), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
print('K %d pairs and S %d singles, kind %s hold %d seed %d tscale %s: starts %d, counts %d, seconds %.0f; best per modulus:' % (K, S, kind, HOLD, seed, TSCALE, starts, evals, time.time() - t0))
for n in sorted(best):
    ex, det = lib22.count(best[n][1], n, detail=True)
    print('   Z_%d: %d (exact recount %d %s)  %s  %s  classes mod 3 %s' % (n, best[n][0], ex, 'EQUAL' if ex == best[n][0] else 'DIFFERENT', best[n][1], det, lib22.classes(best[n][1], 3)))
print('best per first split (hash counts, not recounted): ' + '; '.join('%s: %d on Z_%d %s' % (sp, c, n, B) for sp, (c, n, B) in sorted(bysplit.items(), key=lambda t: -t[1][0])[:14]))
print('best count of each start, by modulus: ' + '; '.join('Z_%d %d: %d starts' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d of %d (the count to beat was %d)' % (record, 2 ** m, BEAT))
