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
(4) the remainders of X^b modulo Phi_d are made here, one after the other (times X, minus the leading coefficient
times Phi_d), and not by fourteen/eng.py's redmat, whose whole table would not fit into 2 GB for moduli like 14175;
`annealpairs.py selftest` compares the two for every divisor of 2835.
Every record at or above BEAT is recounted from the definition over all 2^(2K) signings (integer remainders modulo
Phi_d, every divisor, in slices: the function exact of srchm.py, with the remainders of (4) and a slice that
shrinks as the degree grows).
Third form (30 November 2026, after the round on twenty elements, whose outputs a20-*.out were made by the second form,
annealpairs.second-form.py): exact() multiplies in floating point (the sums are small integers; asserted; `selftest2`
compares it with the integer form), and every start prints a line with its best.  Nothing else is changed.
usage: annealpairs.py K SEED SECONDS STEPS BEAT SPLIT MOD [MOD ...] [seed=n:b1,...,bK]"""
import sys, time, random, itertools
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
PHI = {}
def divide(P, Q):
    """P / Q for integer polynomials (low to high), Q monic, the division exact"""
    P = P.copy(); dq = len(Q) - 1; out = np.zeros(len(P) - dq, dtype=np.int64)
    for k in range(len(P) - 1, dq - 1, -1):
        c = P[k]; out[k - dq] = c
        if c: P[k - dq:k + 1] -= c * Q
    assert not P.any(); return out
def phi_poly(d):
    if d not in PHI:
        P = np.zeros(d + 1, dtype=np.int64); P[0] = -1; P[d] = 1
        for e in eng.divisors(d):
            if e < d: P = divide(P, phi_poly(e))
        PHI[d] = P
    return PHI[d]
def remainders(d):
    """yields (b, the remainder of X^b modulo Phi_d as an integer vector of length phi(d)) for b = 0 .. d - 1"""
    Q = phi_poly(d); f = len(Q) - 1; r = np.zeros(f, dtype=np.int64); r[0] = 1
    for b in range(d):
        yield b, r
        c = r[f - 1]; r = np.roll(r, 1); r[0] = 0
        if c: r = r - c * Q[:f]
if sys.argv[1] == 'selftest':
    for d in eng.divisors(2835):
        R = np.array(eng.redmat(d), dtype=np.int64).reshape(d, -1); n_ok = 0
        for b, r in remainders(d):
            assert len(r) == R.shape[1] and (r == R[b]).all(), (d, b)
            n_ok += 1
        print('divisor %d: %d remainders of degree below %d equal to redmat\'s' % (d, n_ok, R.shape[1]))
    raise SystemExit
SELF2 = sys.argv[1] == 'selftest2'
if SELF2: sys.argv[1:] = ['8', '1', '0', '0', '0', 'free', '2835']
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
W = {}
def weights(n):
    if n not in W:
        divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for k, d in enumerate(divs):
            v = nrng.integers(1, 1 << 36, size=len(phi_poly(d)) - 1, dtype=np.int64)
            wd = np.array([int(r @ v) for b, r in remainders(d)], dtype=np.int64)
            w[:, k] = wd[np.arange(n) % d]
        W[n] = (divs, w)
    return W[n]
def full(P, n):
    divs, w = weights(n)
    return ROWS.astype(np.int64) @ w[np.array(P) % n]
def cnt(h): return (1 << K) + 2 * int(WT[(h == 0).any(axis=1)].sum())
FAST = True      # 30 November 2026, third form: the products of exact() in floating point (the sums are small integers, exact there; asserted), about ten times as fast; `annealpairs.py selftest2` compares it with the integer form
def exact(B, n):
    """the number of bad signings from the definition, in integers, in slices (srchm.py's)"""
    idx = np.arange(1 << (m - 1), dtype=np.int64)
    bad = np.zeros(len(idx), dtype=bool); Bn = np.array(B)
    for d in eng.divisors(n):
        need = set(int(b) % d for b in Bn); rem = {b: r.copy() for b, r in remainders(d) if b in need}
        R = np.array([rem[int(b) % d] for b in Bn], dtype=np.int64)
        SL = max(64, min(1 << 14, (1 << 24) // R.shape[1]))
        assert int(np.abs(R).sum(axis=0).max()) < 2 ** 50      # every signed sum of the rows is then exact in floating point
        Rf = R.astype(np.float64) if FAST else R
        for s in range(0, len(idx), SL):
            A = np.ones((min(SL, len(idx) - s), m), dtype=np.float64 if FAST else np.int64)
            A[:, 1:] = 1 - 2 * ((idx[s:s + SL, None] >> np.arange(m - 1)[None, :]) & 1)
            V = A @ Rf
            bad[s:s + SL] |= ~np.any(V != 0, axis=1)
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
if SELF2:
    import random as _r
    rr = _r.Random(5); ok = 0
    cases = [(945, [300, 300, 312, 312, 549, 549, 861, 861, 897, 897, 898, 898, 908, 908]), (2835, [305, 305, 471, 471, 742, 742, 908, 908, 1106, 1106, 1539, 1539, 1842, 1842, 1984, 1984])]
    cases += [(nn, sorted(rr.randrange(nn) for _ in range(mm))) for nn, mm in ((135, 12), (315, 13), (945, 14), (2835, 12), (1155, 12), (3465, 10))]
    for nn, BB in cases:
        m = len(BB); FAST = True; a = exact(BB, nn); FAST = False; b = exact(BB, nn); ok += (a == b)
        print('Z_%d, %d elements: floating point %d, integers %d: %s' % (nn, m, a, b, 'equal' if a == b else 'DIFFERENT'))
    print('equal in %d of %d cases' % (ok, len(cases))); raise SystemExit
t0 = time.time(); best = {}; record = 0; evals = 0; starts = 0; hist = {}
T0, T1 = 14.0 * 2 ** ((m - 14) / 2), 0.7 * 2 ** ((m - 14) / 2)
while time.time() - t0 < secs:
    n = rng.choice(MODS); divs, w = weights(n); pdivs = [d for d in divs if d > 1]
    primes = [p for p in (3, 5, 7, 11, 13) if n % p == 0]
    P = start(n); h = full(P, n); cur = cnt(h); starts += 1; runbest = cur; runP = sorted(P)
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
            if cur > runbest: runbest = cur; runP = sorted(P)
            if cur > best.get(n, (0,))[0]: best[n] = (cur, sorted(P))
            if cur > record:
                record = cur
                if cur >= BEAT:
                    B = sorted(b for b in P for _ in (0, 1)); ex = exact(B, n)
                    print('%.0f s: record %d on Z_%d, first split %s: %s  exact recount %d %s' % (time.time() - t0, cur, n, split_of(P), B, ex, 'EQUAL' if ex == cur else 'DIFFERENT'), flush=True)
    hist[(n, runbest)] = hist.get((n, runbest), 0) + 1
    print('start %d ended at %.0f s: its best %d on Z_%d (the search\'s own count, not recounted), first split %s, pairs at %s' % (starts, time.time() - t0, runbest, n, split_of(runP), runP), flush=True)      # third form: a line for every start
print('K %d pairs, split %s, seed %d: starts %d, counts %d, seconds %.0f; best per modulus:' % (K, split, seed, starts, evals, time.time() - t0))
for n in sorted(best):
    B = sorted(b for b in best[n][1] for _ in (0, 1)); ex = exact(B, n)
    print('   Z_%d: %d (exact recount %d %s), first split %s: %s' % (n, best[n][0], ex, 'EQUAL' if ex == best[n][0] else 'DIFFERENT', split_of(best[n][1]), B))
print('best count of each start, by modulus: ' + '; '.join('Z_%d %d: %d starts' % (n, c, k) for (n, c), k in sorted(hist.items())))
print('RECORD: %d of %d (the count to beat was %d)' % (record, 2 ** m, BEAT))
