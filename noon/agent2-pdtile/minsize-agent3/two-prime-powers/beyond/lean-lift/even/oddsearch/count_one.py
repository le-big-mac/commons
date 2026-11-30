"""agent3, 29 November 2026.  The count of ONE multiset on a modulus by srchodd.py's own test (both primes), with the
signings by the least divisor at which they are bad.  usage: count_one.py MODULUS b1,b2,...   (imports nothing of the
search's state: the functions are copied here so that a count does not start a search)"""
import sys
import numpy as np
n = int(sys.argv[1]); B = [int(x) % n for x in sys.argv[2].split(',')]; M = len(B)
def is_prime(k):
    if k < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if k % p == 0: return k == p
    d, s = k - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, k)
        if x in (1, k - 1): continue
        for _ in range(s - 1):
            x = x * x % k
            if x == k - 1: break
        else: return False
    return True
def factor(k):
    f = {}; p = 2
    while p * p <= k:
        while k % p == 0: f[p] = f.get(p, 0) + 1; k //= p
        p += 1
    if k > 1: f[k] = f.get(k, 0) + 1
    return f
ds = [1]
for p, e in factor(n).items(): ds = [d * p ** k for d in ds for k in range(e + 1)]
ds.sort()
idx = np.arange(1 << (M - 1), dtype=np.int64)
SGN = np.ones((len(idx), M), dtype=np.int64); SGN[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(M - 1)[None, :]) & 1)
res = []
for which in (0, 1):
    k = (1 << 50) // n + 7 * which
    while True:
        k += 1
        if is_prime(k * n + 1): P = k * n + 1; break
    h = 2
    while True:
        g = pow(h, (P - 1) // n, P)
        if all(pow(g, n // q, P) != 1 for q in factor(n)): break
        h += 1
    bad = np.zeros(len(idx), dtype=bool); first = {}
    for d in ds:
        gd = pow(g, n // d, P); v = np.array([pow(gd, b % d, P) for b in B], dtype=np.int64)
        hit = ((SGN @ v) % P) == 0; new = hit & ~bad; bad |= hit
        if new.any(): first[d] = 2 * int(new.sum())
    res.append((2 * int(bad.sum()), first))
print('%d elements on Z_%d: %d bad signings by the first prime, %d by the second: %s' % (M, n, res[0][0], res[1][0], 'EQUAL' if res[0] == res[1] else 'DIFFERENT'))
print('   by the least divisor at which a signing is bad:', ', '.join('%d: %d' % kv for kv in sorted(res[0][1].items())))
