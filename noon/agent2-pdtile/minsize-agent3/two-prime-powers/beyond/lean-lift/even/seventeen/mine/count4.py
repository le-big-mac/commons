"""agent3, 29 November 2026.  A seventeen-element multiset on Z_(4L), L = 255255, built from a kind of T17's Theorem 2
and two patterns (chi: which elements are odd; tau: the binary digit before the last), counted over ALL divisors of 4L
by a test that shares nothing with the Walsh computations of even_all17d.py: for a prime P = 1 (mod 4L) and, for each
divisor d of 4L, an element g_d of order d modulo P, a signing is taken as bad at d when sum eps_b g_d^b = 0 modulo P.
That is a necessary condition for the signed sum to vanish at the primitive d-th roots of unity (reduce the
cyclotomic polynomial modulo P); a signing that is not bad at d passes it by accident with a chance of about 1/P.
Done with two primes near 2^50; the two counts must agree.  All signings with first sign +, doubled.
Also counted the same way: the multiset reduced modulo L and modulo 2L.
usage: count4.py"""
import sys, time
from math import prod
import numpy as np
from even_all17 import M, Z5, U, S5, S7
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
def crt(res, mods):
    L = prod(mods); x = 0
    for r, m in zip(res, mods):
        Mm = L // m; x += r * Mm * pow(Mm, -1, m)
    return x % L
def numbered(inside):
    r = [0] * M; k = 1
    for i in range(M):
        if i not in inside: r[i] = k; k += 1
    return r
def build(z, T13, chi, tau):
    mods = [3, 5, 7, 11, 13, 17]; L = prod(mods)
    r3 = numbered([i for i in range(M) if i not in U]); r5 = numbered([i for i in range(M) if i not in S5]); r7 = numbered([i for i in range(M) if i not in S7])
    r11 = numbered(U + S5 + [z]); r13 = numbered(T13); r17 = list(range(M))
    B = []
    for i in range(M):
        r4 = (1 if chi[i] == '-' else 0) + (2 if tau[i] == '-' else 0)       # last digit from chi, the digit before it from tau
        B.append(crt([r3[i], r5[i], r7[i], r11[i], r13[i], r17[i], r4], mods + [4]))
    return B, L
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0] if n < 10 ** 5 else sorted({a * b for a in (1, 2, 4) if n % a == 0 for b in divisors_odd(n)})
def divisors_odd(n):
    while n % 2 == 0: n //= 2
    ds = [1]
    for p in (3, 5, 7, 11, 13, 17):
        if n % p == 0: ds = ds + [d * p for d in ds]
    return ds
def count(B, n, P):
    idx = np.arange(1 << (M - 1), dtype=np.int64)
    A = np.ones((len(idx), M), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(M - 1)[None, :]) & 1)
    # a generator-like element: find g of order exactly n modulo P
    e = (P - 1) // n; h = 2
    while True:
        g = pow(h, e, P)
        if all(pow(g, n // q, P) != 1 for q in (2, 3, 5, 7, 11, 13, 17) if n % q == 0): break
        h += 1
    bad = np.zeros(len(idx), dtype=bool); byd = {}
    for d in divisors(n):
        gd = pow(g, n // d, P); vals = np.array([pow(gd, b % d, P) for b in B], dtype=np.int64)
        s = (A @ vals) % P; hit = s == 0; new = hit & ~bad; bad |= hit
        if new.any(): byd[d] = 2 * int(new.sum())
    return 2 * int(bad.sum()), byd
if __name__ == '__main__':
    z, T13 = 0, (5, 7, 8, 9, 10); chi, tau = '+++++-+++++-+++++', '-++++++-+++++++++'
    B, L = build(z, T13, chi, tau); n = 4 * L
    print('the multiset on Z_%d: %s' % (n, sorted(B)))
    print('   modulo 4: %s; modulo %d: %s' % (sorted(b % 4 for b in B), L, sorted(b % L for b in B)))
    primes = []; k = (1 << 50) // n
    while len(primes) < 2:
        k += 1
        if is_prime(k * n + 1): primes.append(k * n + 1)
    for nn, name in ((L, 'modulo L'), (2 * L, 'modulo 2L'), (n, 'on Z_4L')):
        Bn = [b % nn for b in B]; res = []
        for P in primes:
            t0 = time.time(); c, byd = count(Bn, nn, P); res.append(c)
        print('%s = %d: %d bad signings of %d by the test modulo %d, %d by the test modulo %d: %s' % (name, nn, res[0], 1 << M, primes[0], res[1], primes[1], 'EQUAL' if res[0] == res[1] else 'DIFFERENT'))
        print('   first bad at the divisor (divisor: signings): %s' % ', '.join('%d: %d' % (d, v) for d, v in sorted(byd.items())), flush=True)
