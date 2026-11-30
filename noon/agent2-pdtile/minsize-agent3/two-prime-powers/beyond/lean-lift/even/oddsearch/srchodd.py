"""agent3, 29 November 2026.  A search for multisets of M elements (M odd or even) on a modulus n with many bad
signings, one element at a time: annealing on a count by a test, from random starts.  Written for the question that
the readers of section 33 left: no real search for seventeen elements stands in the records outside one kind of
multiset.  Not a copy of an earlier program; the kinds of move are those of T17's srch17.py (change, copy or exchange
the residue of an element modulo one prime power; a random element) and one of srchm.py (copy another element whole).
The count: for a prime P = 1 (mod n) near 2^50 and each divisor d of n an element g_d of order d modulo P; a signing
is taken as bad at d when sum eps_b g_d^b = 0 modulo P.  A bad signing always passes; a signing that is not bad at d
passes by accident with a chance of about 1/P.  The sums are kept for all signings with first sign + and all divisors
and changed in place when one element moves.  Every new record of a start at or above BEAT is counted again with a
second prime (the two must agree); nothing here is an exact count in integers.
usage: srchodd.py M SEED SECONDS STEPS BEAT START TSCALE MOD [MOD ...]     START: rand | struct | seed=n:b1,b2,...
  TSCALE multiplies both temperatures (1 = those of srchm.py: 14 and 0.7 times 2^((M-14)/2)).
  Second version (after a trial on thirteen elements, where the first reached 996 of 1260): one more kind of move,
  two elements of one class modulo a prime power taken together to another class (it keeps the parities of the class
  sizes, on which every signing bad at that prime depends), and the temperature scale as an argument.
  Third version (the second reached 1252 of 1260 at thirteen and stayed there: the two signings of the prime 13 need
  thirteen different residues, which no single move rewards): one more kind of move, an element sent to a class
  modulo a prime power that no element is in.  The count alone still decides what is accepted.
  Fourth version (the third reached 1258 of 1260 and 4648 of 4654): one more kind of move, tried once in twenty: modulo
  a prime power q with at most q - 1 elements outside its largest class, those elements are sent to different classes
  other than the largest (several elements at once).  It proposes the shape "one class and single elements" that the
  proved cases have; whether it is taken is decided by the count as for every move.
  rand: M random elements; struct: a random first split modulo 3 of the kind (M-2, 1, 1) with the rest random;
  seed: the given multiset (reduced to the modulus) with one to three elements redrawn."""
import sys, time, math, random
import numpy as np
M, SEED, SECS, STEPS, BEAT, START = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
TSCALE = float(sys.argv[7]); MODS = [int(x) for x in sys.argv[8:]]
rng = random.Random(SEED)
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n):
    ds = [1]
    for p, e in factor(n).items(): ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)
idx = np.arange(1 << (M - 1), dtype=np.int64)
SGN = np.ones((len(idx), M), dtype=np.int64); SGN[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(M - 1)[None, :]) & 1)
CTX = {}
def ctx(n, which):
    """the prime, the divisors and the elements g_d for the modulus n; which = 0 or 1 (two different primes)"""
    if (n, which) not in CTX:
        k = (1 << 50) // n + 7 * which; found = 0
        while True:
            k += 1
            if is_prime(k * n + 1):
                P = k * n + 1; break
        f = factor(n); h = 2
        while True:
            g = pow(h, (P - 1) // n, P)
            if all(pow(g, n // q, P) != 1 for q in f): break
            h += 1
        ds = divisors(n); CTX[(n, which)] = (P, ds, [pow(g, n // d, P) for d in ds])
    return CTX[(n, which)]
def wts(b, n, which=0):
    P, ds, gs = ctx(n, which)
    return np.array([pow(gd, b % d, P) for gd, d in zip(gs, ds)], dtype=np.int64)
def full(B, n, which=0):
    P = ctx(n, which)[0]; h = np.zeros((len(idx), len(ctx(n, which)[1])), dtype=np.int64)
    for i, b in enumerate(B):
        h += SGN[:, i:i + 1] * wts(b, n, which)[None, :]; np.mod(h, P, out=h)
    return h
def cnt(h): return 2 * int((h == 0).any(axis=1).sum())
def crt2(r, q, rest, n):
    """the element that is r modulo q and rest modulo n/q (q a prime power dividing n exactly)"""
    m2 = n // q
    return (r * m2 * pow(m2, -1, q) + rest * q * pow(q, -1, m2)) % n if m2 > 1 else r % n
def start(n):
    if START == 'rand': return [rng.randrange(n) for _ in range(M)]
    if START == 'struct':
        B = [rng.randrange(n) for _ in range(M)]; f = factor(n)
        if 3 in f:
            q = 3 ** f[3]; c = rng.randrange(q); rest = q // 3
            for i in range(M):
                r = (c + rest * (0 if i >= 2 else i + 1) + 3 * 0) % q if f[3] == 1 else (c + (q // 3) * (0 if i >= 2 else i + 1)) % q
                B[i] = crt2(r, q, B[i] % (n // q), n)
        rng.shuffle(B); return B
    n0, bs = START[5:].split(':'); B = [int(x) % n for x in bs.split(',')]; assert len(B) == M
    for _ in range(rng.randint(1, 3)): B[rng.randrange(M)] = rng.randrange(n)
    return B
t0 = time.time(); record = 0; evals = 0; starts = 0; best = {}; runbests = []
T0, T1 = TSCALE * 14.0 * 2 ** ((M - 14) / 2), TSCALE * 0.7 * 2 ** ((M - 14) / 2)
print('M %d seed %d: %s starts, moduli %s, %d steps a start, %d s; count to beat %d; temperatures %.1f to %.1f' % (M, SEED, START[:6], MODS, STEPS, SECS, BEAT, T0, T1), flush=True)
while time.time() - t0 < SECS:
    n = rng.choice(MODS); P = ctx(n, 0)[0]; f = factor(n); pps = [p ** e for p, e in f.items()]
    B = start(n); h = full(B, n); cur = cnt(h); starts += 1; runbest = (cur, sorted(B))
    for step in range(STEPS):
        if step % 200 == 0 and time.time() - t0 > SECS: break
        T = T0 * (T1 / T0) ** (step / STEPS)
        i = rng.randrange(M); r = rng.random(); moves = []
        if r < 0.05:
            q = rng.choice(pps); cls = {}
            for j in range(M): cls.setdefault(B[j] % q, []).append(j)
            big = max(cls, key=lambda c: (len(cls[c]), rng.random())); others = [j for c in cls if c != big for j in cls[c]]
            if others and len(others) <= q - 1:
                tg = [c for c in range(q) if c != big]; rng.shuffle(tg)
                moves = [(j, crt2(tg[k], q, B[j] % (n // q), n)) for k, j in enumerate(others)]
        elif r < 0.13:
            q = rng.choice(pps); moves = [(i, crt2(rng.randrange(q), q, B[i] % (n // q), n))]
        elif r < 0.25:
            q = rng.choice(pps); occ = set(b % q for b in B); free = [c for c in range(q) if c not in occ] if q <= 4 * M else []
            if free: moves = [(i, crt2(rng.choice(free), q, B[i] % (n // q), n))]
        elif r < 0.4:
            q = rng.choice(pps); mates = [j for j in range(M) if j != i and B[j] % q == B[i] % q]
            if mates:
                j = rng.choice(mates); k = rng.randrange(M); t = B[k] % q if rng.random() < 0.7 else rng.randrange(q)
                moves = [(i, crt2(t, q, B[i] % (n // q), n)), (j, crt2(t, q, B[j] % (n // q), n))]
        elif r < 0.65:
            q = rng.choice(pps); j = rng.randrange(M); moves = [(i, crt2(B[j] % q, q, B[i] % (n // q), n))]
        elif r < 0.8:
            q = rng.choice(pps); j = rng.randrange(M)
            if j != i: moves = [(i, crt2(B[j] % q, q, B[i] % (n // q), n)), (j, crt2(B[i] % q, q, B[j] % (n // q), n))]
        elif r < 0.9: moves = [(i, rng.randrange(n))]
        else: moves = [(i, B[rng.randrange(M)])]
        moves = [(a, b) for a, b in moves if b != B[a]]
        if not moves: continue
        h2 = h
        for a, b in moves:
            delta = wts(b, n) - wts(B[a], n)
            h2 = h2 + SGN[:, a:a + 1] * delta[None, :]
        np.mod(h2, P, out=h2)
        c = cnt(h2); evals += 1
        if c >= cur or rng.random() < math.exp((c - cur) / T):
            for a, b in moves: B[a] = b
            h, cur = h2, c
            if cur > runbest[0]:
                runbest = (cur, sorted(B))
                if cur > record:
                    record = cur
                    if cur >= BEAT:
                        c2 = cnt(full(B, n, 1))
                        print('%d s: record %d on Z_%d (the second prime: %d%s): %s' % (time.time() - t0, cur, n, c2, '' if c2 == cur else ' DIFFERENT', sorted(B)), flush=True)
    runbests.append((runbest[0], n))
    if runbest[0] > best.get(n, (0,))[0]: best[n] = runbest
print('M %d seed %d: starts %d, counts %d, seconds %d; best per modulus:' % (M, SEED, starts, evals, time.time() - t0))
for n in sorted(best):
    c2 = cnt(full(best[n][1], n, 1))
    print('  Z_%d: %d (the second prime: %d%s) %s' % (n, best[n][0], c2, '' if c2 == best[n][0] else ' DIFFERENT', best[n][1]))
print('best count of each start (count, modulus):', sorted(runbests, reverse=True))
