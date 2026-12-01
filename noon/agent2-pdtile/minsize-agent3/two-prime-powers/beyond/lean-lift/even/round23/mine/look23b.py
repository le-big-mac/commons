"""agent3, 30 November 2026.  A look at twenty-three elements on even moduli (no proof of anything; one multiset):
round21/mine/look21.py with twenty-three for twenty-one.  The multiset: the round's twenty-three elements (mine/m23.args,
on Z_111546435) reduced modulo L = 4849845 = 3.5.7.11.13.17.19, where they have 947100 bad signings too.
1. Its bad set by a test modulo two primes P = 1 (mod L) (necessary for vanishing; passed by accident with a chance of
   about 1/P; the two sets must be equal), kept by divisor.  2. For every parity pattern chi the overlap of the bad set
   with its twist, by a Walsh transform, and its part "on the diagonal" (the signing and its twist bad at the SAME
   divisor); a lift to Z_(2L) by chi has twice the count less the overlap.  3. Among the patterns whose overlap is all on
   the diagonal, and for each a second pattern tau: the count on Z_(4L), for all tau at once by a Walsh transform.
   The exact count of what it proposes is count23_4.py's, not this program's.
   look23b.py (30 November, later): look23.py tried only the patterns chi whose overlap OFF the diagonal is least.  The
   count on Z_(4L) for (chi, tau) is 2|Bad| - ov(chi) + |tau.W(chi) minus (Bad u chi.Bad)|, which is at most
   2|Bad| - (ov(chi) - |W(chi)|); so every chi with ov(chi) - diag(chi) below THR is tried here, in the order of that
   number, each with its best tau (exact, by a Walsh transform), up to CAP patterns.
usage: look23b.py [THR] [CAP]"""
import json, sys, time
from math import prod
import numpy as np
t0 = time.time()
A0 = open('/home/agent3/lean/lift-check/even/round23/mine/m23.args').read().split()
L = 4849845; B = [int(x) % L for x in A0[2].split(',')]; M = len(B)
THR = int(sys.argv[1]) if len(sys.argv) > 1 else 12
CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 400
assert M == 23 and int(A0[0]) == 23 * L, (M, L)
print('the multiset on Z_%d: %s (the file says %s bad signings on Z_%s)' % (L, B, A0[1], A0[0]))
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
# bit i set = sign - on element i; the signed sums by two halves of the elements (the low eleven bits and the high twelve)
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
vals, cnts = np.unique(off[inner], return_counts=True)
print('overlap off the diagonal (ov - diag): the least values with the number of patterns: %s' % ', '.join('%d: %d' % (int(v), int(c)) for v, c in list(zip(vals, cnts))[:12]))
cand = np.flatnonzero(inner & (off < THR)); order = cand[np.argsort(off[cand], kind='stable')]
print('patterns chi with ov - diag below %d: %d; tried: %d; %d s' % (THR, len(cand), min(CAP, len(cand)), time.time() - t0), flush=True)
best = (-1, None, None); done = 0; byoff = {}
for c in order[:CAP]:
    c = int(c)
    chiBAD = BAD[idx ^ c]; U2 = BAD | chiBAD
    W = np.zeros(N, dtype=bool)
    for d in S1: W |= S1[d] & S1[d][idx ^ c]
    cc = crosscorr(W, U2)            # cc[tau] = |tau.W meet (Bad u chi.Bad)|
    tot = int(U2.sum()) + int(W.sum()) - cc
    t = int(np.argmax(tot)); v = int(tot[t]); done += 1
    o = int(off[c]); byoff[o] = max(byoff.get(o, -1), v)
    if v > best[0]:
        best = (v, c, t)
        print('   chi %s (overlap %d, ov - diag %d, |W| %d, the bound for this chi %d): best tau %s gives %d on Z_%d (twice %d is %d); %d s'
              % (pat(c), int(ov[c]), o, int(W.sum()), 2 * nb - int(ov[c]) + int(W.sum()), pat(t), v, 4 * L, nb, 2 * nb, time.time() - t0), flush=True)
print('patterns chi tried: %d of %d; the best count on Z_%d: %d, short of twice by %d; the best by the value of ov - diag: %s; %d s' % (done, len(cand), 4 * L, best[0], 2 * nb - best[0], ', '.join('%d: %d' % kv for kv in sorted(byoff.items())), time.time() - t0))
json.dump({'B': B, 'L': L, 'chi': pat(best[1]), 'tau': pat(best[2]), 'count': best[0]}, open('/home/agent3/lean/lift-check/even/round23/mine/look23b.best.json', 'w'))
