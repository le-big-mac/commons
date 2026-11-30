"""Self-test of rc_lib: the exact criterion against a third, naive exact method on small moduli (integer polynomial
remainder modulo the cyclotomic polynomial), and against the floating test.  Also the transform against a direct count."""
import sys, random, time
import numpy as np
import rc_lib as L


def cyclo(d):
    # Phi_d as an integer coefficient list (low degree first), by exact division of x^d - 1
    def polydiv(a, b):
        a = a[:]
        q = [0] * (len(a) - len(b) + 1)
        for i in range(len(q) - 1, -1, -1):
            c = a[i + len(b) - 1] // b[-1]
            q[i] = c
            for k, bk in enumerate(b):
                a[i + k] -= c * bk
        assert not any(a), 'not exact'
        return q
    p = [-1] + [0] * (d - 1) + [1]
    for e in L.divisors(d):
        if e < d:
            p = polydiv(p, cyclo(e))
    return p


def naive_bad(B, d, t):
    m = len(B)
    a = [0] * d
    for j in range(m):
        a[B[j] % d] += -1 if (t >> j) & 1 else 1
    phi = cyclo(d)
    k = len(phi) - 1
    for i in range(d - 1, k - 1, -1):
        c = a[i]
        if c:
            for u, pu in enumerate(phi):
                a[i - k + u] -= c * pu
    return not any(a)


random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
t0 = time.time()
ncase = 0
for n, m in ((12, 6), (30, 7), (36, 8), (45, 9), (60, 8), (105, 9), (90, 9), (210, 10), (72, 9), (315, 9), (100, 8)):
    for rep in range(6):
        B = [random.randrange(n) for _ in range(m)]
        if rep % 2:      # structured: few classes, so that bad signings exist at many divisors
            base = [random.randrange(n) for _ in range(3)]
            ps = L.primes_of(n)
            B = [(random.choice(base) + random.choice([0, n // random.choice(ps)])) % n for _ in range(m)]
        tot = 0
        for d in L.divisors(n):
            ex = set(L.bad_at(B, d).tolist())
            fl = set(L.bad_at_float(B, d).tolist())
            nv = set(t for t in range(1 << m) if naive_bad(B, d, t))
            assert ex == nv == fl, (n, B, d, len(ex), len(nv), len(fl))
            tot += len(ex)
        mask, per = L.bad_mask(B, n)
        ov = L.overlaps(mask)
        bad = set(np.flatnonzero(mask).tolist())
        for t in random.sample(range(1 << m), 5):
            assert ov[t] == sum(1 for e in bad if (e ^ t) in bad)
        ncase += 1
print('self-test: %d multisets on 11 moduli (even ones, ones divisible by 4 and 9 among them): the exact criterion, the naive '
      'division by the cyclotomic polynomial and the floating test give the same bad signings at every divisor; the transform '
      'equals a direct count of overlaps; %.0f s' % (ncase, time.time() - t0))
