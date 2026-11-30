"""agent3, 30 November 2026.  A twenty-one-element multiset given on Z_(2L), L = 4849845, counted over all divisors of 2L,
and its reduction modulo L over all divisors of L, by the test modulo two primes P = 1 (mod 4L) (the functions of
count21_4.py: at each divisor d an element of order d modulo P; a signing is taken as bad at d when its signed sum of
powers is 0 modulo P; necessary for vanishing at the primitive d-th roots of unity, passed by accident with a chance of
about 1/P).  Made to count, with my own counter, the multiset with 496908 that the reader of section 37's numbers found.
usage: count21_2.py b1,b2,...,b21"""
import sys, time
import numpy as np
t0 = time.time()
L = 4849845; B = [int(x) for x in sys.argv[1].split(',')]; M = len(B); assert M == 21 and all(0 <= b < 2 * L for b in B)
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
print('the multiset on Z_%d: %s' % (2 * L, B)); print('   modulo 2: %s' % [b % 2 for b in B])
odd = [1]
for p in PR: odd = odd + [d * p for d in odd]
N = 1 << M; LO = 11
def half(vals, P):
    t = np.zeros(1, dtype=np.int64)
    for v in vals: t = np.concatenate([(t + v) % P, (t - v) % P])
    return t
def count(Bn, nn, P):
    e = (P - 1) // nn; h = 2
    while True:
        g = pow(h, e, P)
        if all(pow(g, nn // q, P) != 1 for q in (2,) + PR if nn % q == 0): break
        h += 1
    bad = np.zeros(N, dtype=bool); first = {}
    for d in sorted(a * b for a in (1, 2) if nn % a == 0 for b in odd):
        gd = pow(g, nn // d, P); vals = np.array([pow(gd, b % d, P) for b in Bn], dtype=np.int64)
        lo = half([int(x) for x in vals[:LO]], P); hi = half([int(x) for x in vals[LO:]], P)
        hit = (((hi[:, None] + lo[None, :]) % P) == 0).reshape(-1); new = hit & ~bad; bad |= hit
        if new.any(): first[d] = int(new.sum())
    return int(bad.sum()), first
n4 = 4 * L; primes = []; k = (1 << 50) // n4 + 1000
while len(primes) < 2:
    k += 1
    if is_prime(k * n4 + 1): primes.append(k * n4 + 1)
for nn, name in ((L, 'modulo L = %d' % L), (2 * L, 'on Z_2L = Z_%d' % (2 * L))):
    Bn = [b % nn for b in B]; res = [count(Bn, nn, P) for P in primes]
    print('%s: %d bad signings of %d by the test modulo %d, %d by the test modulo %d: %s' % (name, res[0][0], N, primes[0], res[1][0], primes[1], 'EQUAL' if res[0] == res[1] else 'DIFFERENT'))
    print('   first bad at the divisor (divisor: signings): %s; %d s' % (', '.join('%d: %d' % kv for kv in sorted(res[0][1].items())), time.time() - t0), flush=True)
