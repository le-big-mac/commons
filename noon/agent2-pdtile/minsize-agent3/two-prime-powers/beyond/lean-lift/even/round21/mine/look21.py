"""agent3, 30 November 2026.  A look at twenty-one elements on even moduli (no proof of anything; one multiset): nineteen/look19.py with twenty-one for nineteen.
The multiset: the picture's twenty-one marks on Z_L, L = 4849845 = 3.5.7.11.13.17.19 (oddbest.json, the row m = 21).
1. Its bad set by a test: for a prime P = 1 (mod L) and each divisor d of L an element g_d of order d modulo P; a
   signing is taken as bad at d when sum eps_b g_d^b = 0 modulo P (necessary for vanishing at the primitive d-th roots
   of unity; passed by accident with a chance of about 1/P).  Two primes near 2^50; the two sets must be equal.
   Kept: for each divisor d the set BAD_d of the signings bad at d.
2. For every parity pattern chi (a sign vector) the overlap |Bad meet chi.Bad|, by a Walsh transform; and its part
   "on the diagonal", sum over d of |BAD_d meet chi.BAD_d| (the signing and its twist bad at the SAME divisor).
   A lift to Z_(2L) by chi has 2|Bad| - overlap(chi) bad signings.
3. If no pattern has overlap 0: among the patterns chi whose overlap is all on the diagonal, and for each a second
   pattern tau: on Z_(4L) the bad signings are Bad u chi.Bad u tau.W(chi), W(chi) = union over d of
   (BAD_d meet chi.BAD_d); the count is 2|Bad| - overlap(chi) + |tau.W(chi) minus (Bad u chi.Bad)|, the last term
   for all tau at once by a Walsh transform.
usage: look21.py JSON [CAP]"""
import json, sys, time
from math import prod
import numpy as np
t0 = time.time()
rows = json.load(open(sys.argv[1])); r = [x for x in rows if x['m'] == 21][0]
B = [int(x) for x in r['single_elements']] + [0] * int(r['zeros']); L = int(r['modulus']); M = len(B)
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 40
assert M == 21 and L == 4849845, (M, L)
print('the multiset on Z_%d: %s (the file says %s bad signings)' % (L, B, r['bad']))
PR = (3, 5, 7, 11, 13, 17, 19)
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
divs.sort()
N = 1 << M
idx = np.arange(N, dtype=np.int64)
# bit i set = sign - on element i; the signed sums by two halves of the elements (the low eleven bits and the high ten)
LO = 11; HI = M - LO
def half(vals, P):
    t = np.zeros(1, dtype=np.int64)
    for v in vals: t = np.concatenate([(t + v) % P, (t - v) % P])      # each new element is a higher bit
    return t
def bad_sets(P):
    e = (P - 1) // L; h = 2
    while True:
        g = pow(h, e, P)
        if all(pow(g, L // q, P) != 1 for q in PR): break
        h += 1
    out = {}
    for d in divs:
        gd = pow(g, L // d, P); vals = np.array([pow(gd, b % d, P) for b in B], dtype=np.int64)
        lo = half([int(x) for x in vals[:LO]], P); hi = half([int(x) for x in vals[LO:]], P)
        hit = (((hi[:, None] + lo[None, :]) % P) == 0).reshape(-1)
        if hit.any(): out[d] = hit
    return out
primes = []; k = (1 << 50) // L
while len(primes) < 2:
    k += 1
    if is_prime(k * L + 1): primes.append(k * L + 1)
S1, S2 = bad_sets(primes[0]), bad_sets(primes[1])
assert set(S1) == set(S2) and all((S1[d] == S2[d]).all() for d in S1), 'the two primes disagree'
BAD = np.zeros(N, dtype=bool)
for d in S1: BAD |= S1[d]
nb = int(BAD.sum())
print('bad signings by the test modulo %d and modulo %d (equal sets): %d of %d; by divisor (signings bad at d, not only first): %s; %d s'
      % (primes[0], primes[1], nb, N, ', '.join('%d: %d' % (d, int(S1[d].sum())) for d in sorted(S1)), time.time() - t0))
multi = np.zeros(N, dtype=np.int64)
for d in S1: multi += S1[d]
print('signings bad at more than one divisor: %d' % int((multi > 1).sum()))
def wht(a):
    a = a.astype(np.int64).copy(); h = 1
    while h < len(a):
        a = a.reshape(-1, 2, h); x = a[:, 0, :] + a[:, 1, :]; y = a[:, 0, :] - a[:, 1, :]
        a = np.stack([x, y], axis=1).reshape(-1); h *= 2
    return a
def autocorr(f):
    F = wht(f); return wht(F * F) // len(f)
def crosscorr(f, g):
    return wht(wht(f) * wht(g)) // len(f)
ov = autocorr(BAD)                       # ov[chi] = |Bad meet chi.Bad|, chi as a bit mask
diag = np.zeros(N, dtype=np.int64)
for d in S1: diag += autocorr(S1[d])
assert ov[0] == nb and ov[N - 1] == nb
off = ov - diag
inner = np.ones(N, dtype=bool); inner[0] = inner[N - 1] = False
m1 = int(ov[inner].min()); c1 = int((ov[inner] == m1).sum())
def pat(c): return ''.join('-' if (c >> i) & 1 else '+' for i in range(M))
cbest = int(np.flatnonzero(inner & (ov == m1))[0])
print('least overlap of the bad set with a twist of itself, over the parity patterns other than the two constant ones: %d (for %d patterns); a pattern: %s; a lift to Z_%d by it would have %d (twice %d is %d)'
      % (m1, c1, pat(cbest), 2 * L, 2 * nb - m1, nb, 2 * nb))
mo = int(off[inner].min()); cand = np.flatnonzero(inner & (off == mo))
print('least overlap OFF the diagonal: %d (for %d patterns); on the diagonal there: from %d to %d' % (mo, len(cand), int(diag[cand].min()), int(diag[cand].max())))
print('%d s' % (time.time() - t0))
if m1 > 0:
    best = (-1, None, None); done = 0
    order = cand[np.argsort(diag[cand])]
    for c in order[:CAP]:
        c = int(c)
        chiBAD = BAD[idx ^ c]; U2 = BAD | chiBAD
        W = np.zeros(N, dtype=bool)
        for d in S1: W |= S1[d] & S1[d][idx ^ c]
        cc = crosscorr(W, U2)            # cc[tau] = |tau.W meet (Bad u chi.Bad)|
        tot = int(U2.sum()) + int(W.sum()) - cc
        t = int(np.argmax(tot)); v = int(tot[t]); done += 1
        if v > best[0]:
            best = (v, c, t)
            print('   chi %s (overlap %d, off the diagonal %d, |W| %d): best tau %s gives %d on Z_%d (twice %d is %d); %d s'
                  % (pat(c), int(ov[c]), int(off[c]), int(W.sum()), pat(t), v, 4 * L, nb, 2 * nb, time.time() - t0), flush=True)
    print('patterns chi tried: %d of %d; the best count on Z_%d: %d, short of twice by %d' % (done, len(cand), 4 * L, best[0], 2 * nb - best[0]))
    json.dump({'B': B, 'L': L, 'chi': pat(best[1]), 'tau': pat(best[2]), 'count': best[0]}, open('look21.best.json', 'w'))
