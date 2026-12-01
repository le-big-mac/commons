# A second count by another method (NOT exact by itself): a signing bad at d passes "sum eps_b g_d^b = 0 modulo P"
# for an element g_d of order d modulo a prime P = 1 (mod n); a signing that is not bad passes by accident with a chance
# of about 1/P.  So this count is never below the true one.  Two primes; the sets must be equal.
# usage: modtest.py N b1,b2,...
import sys
import time
import numpy as np


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prime_factors(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        f.append(n)
    return f


def divisors(n):
    ds = [1]
    m = n
    p = 2
    while m > 1:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            ds = [x * p ** k for x in ds for k in range(e + 1)]
        p += 1
    return sorted(ds)


def bad_mask(B, n, P):
    M = len(B)
    lo_n = M // 2
    pf = prime_factors(n)
    h = 2
    while True:
        g = pow(h, (P - 1) // n, P)
        if all(pow(g, n // q, P) != 1 for q in pf):
            break
        h += 1
    bad = np.zeros(1 << M, dtype=bool)
    for d in divisors(n):
        gd = pow(g, n // d, P)
        vals = [pow(gd, b % d, P) for b in B]

        def half(vs):
            t = np.zeros(1, dtype=np.int64)
            for v in vs:
                t = np.concatenate([(t + v) % P, (t - v) % P])
            return t
        lo = half(vals[:lo_n])
        hi = half(vals[lo_n:])
        # hits: hi + lo = 0 mod P  <=> lo = (P - hi) mod P ; by sorting, not by a full table
        tgt = (P - hi) % P
        order = np.argsort(lo, kind="stable")
        los = lo[order]
        left = np.searchsorted(los, tgt, side="left")
        right = np.searchsorted(los, tgt, side="right")
        for i in np.flatnonzero(right > left):
            for k in range(left[i], right[i]):
                bad[(int(i) << lo_n) | int(order[k])] = True
    return bad


if __name__ == "__main__":
    n = int(sys.argv[1])
    B = [int(x) for x in sys.argv[2].split(",")]
    t0 = time.time()
    primes = []
    k = (1 << 50) // n
    while len(primes) < 2:
        k += 1
        if is_prime(k * n + 1):
            primes.append(k * n + 1)
    m1 = bad_mask(B, n, primes[0])
    m2 = bad_mask(B, n, primes[1])
    print(f"Z_{n}, {len(B)} elements: passing the test modulo {primes[0]}: {int(m1.sum())}; modulo {primes[1]}: {int(m2.sum())}; equal sets: {bool((m1 == m2).all())}; {time.time() - t0:.0f} s")
