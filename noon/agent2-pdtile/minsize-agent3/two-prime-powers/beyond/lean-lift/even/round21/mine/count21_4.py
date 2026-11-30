"""agent3, 30 November 2026.  The twenty-one-element multiset that look21.py proposes on Z_(4L), L = 4849845, counted over
ALL divisors of 4L by the test modulo two primes P = 1 (mod 4L) (as seventeen/mine/count4.py: at each divisor d an
element of order d modulo P; a signing is taken as bad at d when its signed sum of powers is 0 modulo P; necessary for
vanishing at the primitive d-th roots of unity, passed by accident with a chance of about 1/P).  The multiset: each
element of the picture's twenty-one marks keeps its residue modulo L; its last binary digit is 1 where chi has '-', the
digit before it is 1 where tau has '-'.  Also counted the same way: its reductions modulo L and modulo 2L.
usage: count21_4.py look21.best.json   (nineteen/count19_4.py with the signed sums by two halves of the elements)"""
import json, sys, time
import numpy as np
t0 = time.time()
J = json.load(open(sys.argv[1])); B0, L, chi, tau = J['B'], J['L'], J['chi'], J['tau']; M = len(B0)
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
B = []
for i in range(M):
    r4 = (1 if chi[i] == '-' else 0) + (2 if tau[i] == '-' else 0)
    x = next(b for b in (B0[i], B0[i] + L, B0[i] + 2 * L, B0[i] + 3 * L) if b % 4 == r4); B.append(x)
n = 4 * L
print('the multiset on Z_%d: %s' % (n, sorted(B)))
print('   modulo 4: %s' % sorted(b % 4 for b in B))
odd = [1]
for p in PR: odd = odd + [d * p for d in odd]
N = 1 << M; idx = np.arange(N, dtype=np.int64)
LO = 11
def half(vals, P):
    t = np.zeros(1, dtype=np.int64)
    for v in vals: t = np.concatenate([(t + v) % P, (t - v) % P])      # bit i set = sign - on element i; each new element is a higher bit
    return t
def count(Bn, nn, P):
    e = (P - 1) // nn; h = 2
    while True:
        g = pow(h, e, P)
        if all(pow(g, nn // q, P) != 1 for q in (2,) + PR if nn % q == 0): break
        h += 1
    bad = np.zeros(N, dtype=bool); first = {}
    for d in sorted(a * b for a in (1, 2, 4) if nn % a == 0 for b in odd):
        gd = pow(g, nn // d, P); vals = np.array([pow(gd, b % d, P) for b in Bn], dtype=np.int64)
        lo = half([int(x) for x in vals[:LO]], P); hi = half([int(x) for x in vals[LO:]], P)
        hit = (((hi[:, None] + lo[None, :]) % P) == 0).reshape(-1); new = hit & ~bad; bad |= hit
        if new.any(): first[d] = int(new.sum())
    return int(bad.sum()), first
primes = []; k = (1 << 50) // n
while len(primes) < 2:
    k += 1
    if is_prime(k * n + 1): primes.append(k * n + 1)
for nn, name in ((L, 'modulo L = %d' % L), (2 * L, 'modulo 2L = %d' % (2 * L)), (n, 'on Z_4L = Z_%d' % n)):
    Bn = [b % nn for b in B]; res = [count(Bn, nn, P) for P in primes]
    print('%s: %d bad signings of %d by the test modulo %d, %d by the test modulo %d: %s' % (name, res[0][0], N, primes[0], res[1][0], primes[1], 'EQUAL' if res[0] == res[1] else 'DIFFERENT'))
    print('   first bad at the divisor (divisor: signings): %s; %d s' % (', '.join('%d: %d' % kv for kv in sorted(res[0][1].items())), time.time() - t0), flush=True)
