"""Reader: a second method for the new lift with 496908 on Z_9699690 (and for the multiset on Z_19399380): a test modulo a
large prime P = 1 (mod n) (necessary for bad; so the set it gives CONTAINS the exact bad set), compared as a set with
the exact bad set of exactn.py."""
import sys, time
import numpy as np
from exactn import count, divisors, factor
t0 = time.time()
def is_prime(n):
    if n < 2: return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def modular_bad(B, n, P):
    qs = list(factor(n)); h = 2
    while True:
        g = pow(h, (P - 1) // n, P)
        if all(pow(g, n // q, P) != 1 for q in qs): break
        h += 1
    m = len(B); lo_n = 11
    bad = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        gd = pow(g, n // d, P)
        vals = [pow(gd, b % d, P) for b in B]
        def table(vs):
            t = np.zeros(1, dtype=np.int64)
            for v in vs: t = np.concatenate([(t + v) % P, (t - v) % P])
            return t
        lo = table(vals[:lo_n]); hi = table(vals[lo_n:])
        bad |= (((hi[:, None] + lo[None, :]) % P) == 0).reshape(-1)
    return bad
SETS = {
 'new': ([3731716, 2220206, 8453433, 4375359, 2966952, 4231215, 7526166, 8884776, 7345656, 6497856, 1175916, 3440646, 4788156, 646326, 2446236, 5954496, 1475196, 9474306, 8173146, 2057106, 7140786], 9699690),
 'four': ([2066064, 2802660, 3403400, 5016180, 7439640, 10253460, 12021240, 12025440, 12558546, 12874620, 13379940, 14200125, 14768040, 16257780, 16888872, 17095260, 17155380, 17272255, 17610600, 18135480, 18666648], 19399380),
}
B, n = SETS[sys.argv[1]]
k = (1 << 49) // n
while not is_prime(k * n + 1): k += 1
P = k * n + 1
cnt, first, bad = count(B, n)
mb = modular_bad(B, n, P)
print('%s on Z_%d: exact count %d; by the test modulo the prime %d: %d; the two sets equal: %s; exact set inside the other: %s; %.0f s'
      % (sys.argv[1], n, cnt, P, int(mb.sum()), bool((mb == bad).all()), bool((bad & ~mb).sum() == 0), time.time() - t0))
