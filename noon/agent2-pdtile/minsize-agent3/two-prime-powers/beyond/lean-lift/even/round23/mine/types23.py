"""agent3, 30 November 2026.  Other multisets of twenty-three elements with 947100 bad signings, and their lifts to even
moduli (no proof of anything; a sample).  A multiset is BUILT from T23's ten conditions on Z_L, L = 4849845: elements
0, 1 are S_3; 2..5 S_5; 6..11 S_7; 12 is y; 13..22 are the ten single elements of 11 (K).  Free: Z (the five further
elements of the class of eleven of 13: five of K, or four of K and one of S_7), w (the seventh element of the class of
seven of 17), T_19 (five elements, not both of S_3, at most one of S_7 u {y}).  Each prime's single elements get
distinct nonzero residues, the class gets 0.  For each multiset: its bad set by a test modulo two primes P = 1 (mod L)
(as look23.py; asserted to have 947100 signings), the least overlap with a twist (the best lift to Z_2L), the least
"overlap off the diagonal" over the parity patterns that are not constant (no lift to any 2^k.L has more than twice
947100 less that number), and the best lift to Z_4L over the patterns with the least such number.
usage: types23.py SEED HOW_MANY      (prints one line a multiset)"""
import sys, time, random, json
import numpy as np
t0 = time.time()
L = 4849845; PR = (3, 5, 7, 11, 13, 17, 19); M = 23; N = 1 << M
seed, many = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
S3, S5, S7, Y0, K = [0, 1], [2, 3, 4, 5], list(range(6, 12)), 12, list(range(13, 23))
def crt(res):
    x = 0
    for p in PR:
        m = L // p; x = (x + res[p] * m * pow(m, -1, p)) % L
    return x
def build():
    nz = rng.choice([0, 1]); Z = rng.sample(K, 5 - nz) + rng.sample(S7, nz)
    w = rng.choice([i for i in range(M) if i not in S3 + S5])
    while True:
        T19 = rng.sample(range(M), 5)
        if len(set(T19) & set(S3)) <= 1 and len(set(T19) & set(S7 + [Y0])) <= 1: break
    cls = {3: [i for i in range(M) if i not in S3], 5: [i for i in range(M) if i not in S5], 7: [i for i in range(M) if i not in S7],
           11: S3 + S5 + S7 + [Y0], 13: S3 + S5 + Z, 17: S3 + S5 + [w], 19: T19}
    res = [dict() for _ in range(M)]
    for p in PR:
        singles = [i for i in range(M) if i not in cls[p]]; assert len(singles) == p - 1, (p, len(singles))
        vals = list(range(1, p)); rng.shuffle(vals)
        for i in range(M): res[i][p] = 0
        for i, v in zip(singles, vals): res[i][p] = v
    B = [crt(r) for r in res]
    kind = lambda i: '3' if i in S3 else '5' if i in S5 else '7' if i in S7 else 'y' if i == Y0 else 'k'
    desc = 'Z:%s%s w:%s%s T19:%s' % (''.join(sorted(kind(i) for i in Z)), '', kind(w), 'z' if w in Z else '', ''.join(sorted(kind(i) + ('z' if i in Z else '') + ('w' if i == w else '') for i in T19)))
    return B, desc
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
divs = [1]
for p in PR: divs = divs + [d * p for d in divs]
divs.sort(); idx = np.arange(N, dtype=np.int64); LO = 11
def half(vals, P):
    t = np.zeros(1, dtype=np.int64)
    for v in vals: t = np.concatenate([(t + v) % P, (t - v) % P])
    return t
def bad_sets(B, P):
    e = (P - 1) // L; h = 2
    while True:
        g = pow(h, e, P)
        if all(pow(g, L // q, P) != 1 for q in PR): break
        h += 1
    out = {}
    for d in divs:
        gd = pow(g, L // d, P); vals = [pow(gd, b % d, P) for b in B]
        lo = half(vals[:LO], P); hi = half(vals[LO:], P)
        hit = (((hi[:, None] + lo[None, :]) % P) == 0).reshape(-1)
        if hit.any(): out[d] = hit
    return out
primes = []; k = (1 << 50) // L
while len(primes) < 2:
    k += 1
    if is_prime(k * L + 1): primes.append(k * L + 1)
def wht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1); h *= 2
    return a
def autocorr(f):
    F = wht(f); return wht(F * F) // len(f)
def crosscorr(f, g): return wht(wht(f) * wht(g)) // len(f)
def pat(c): return ''.join('-' if (c >> i) & 1 else '+' for i in range(M))
inner = np.ones(N, dtype=bool); inner[0] = inner[N - 1] = False
for it in range(many):
    B, desc = build()
    S1 = bad_sets(B, primes[0]); S2 = bad_sets(B, primes[1])
    assert set(S1) == set(S2) and all((S1[d] == S2[d]).all() for d in S1), 'the two primes disagree'
    del S2
    BAD = np.zeros(N, dtype=bool); multi = np.zeros(N, dtype=np.int8)
    for d in S1: BAD |= S1[d]; multi += S1[d]
    nb = int(BAD.sum()); assert nb == 947100, (nb, desc, B)
    ov = autocorr(BAD); diag = np.zeros(N, dtype=np.int64)
    for d in S1: diag += autocorr(S1[d])
    off = ov - diag; m1 = int(ov[inner].min()); mo = int(off[inner].min()); cand = np.flatnonzero(inner & (off == mo))
    best = (-1, 0, 0)
    for c in cand[np.argsort(diag[cand])][:12]:
        c = int(c); U2 = BAD | BAD[idx ^ c]; W = np.zeros(N, dtype=bool)
        for d in S1: W |= S1[d] & S1[d][idx ^ c]
        tot = int(U2.sum()) + int(W.sum()) - crosscorr(W, U2); t = int(np.argmax(tot))
        if int(tot[t]) > best[0]: best = (int(tot[t]), c, t)
    print('seed %d #%d | %s | bad %d, at two divisors %d | least overlap %d: Z_2L %d | least off the diagonal %d (%d patterns): bound %d | best on Z_4L found %d (chi %s tau %s) | B = %s | %d s'
          % (seed, it, desc, nb, int((multi > 1).sum()), m1, 2 * nb - m1, mo, len(cand), 2 * nb - mo, best[0], pat(best[1]), pat(best[2]), B, time.time() - t0), flush=True)
