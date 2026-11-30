# Referee's search for the open rows: multisets of ten pairs with the numbers of pairs in the three classes
# modulo 3 held fixed.  A TEST BY HASHING (values at roots of unity modulo one prime p = 1 mod n near 2^58;
# a zero of the cyclotomic sum is a zero modulo p, so nothing bad is missed; a false zero has chance about 2^-58);
# every record is recounted from the definition by cnt20c.count_bad (exact).
# usage: srch_open.py N SEED SECONDS
import sys, time, random, math
import numpy as np
import cnt20c as C

def is_prime(n):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0: return n == q
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def setup(n):
    p = (2 ** 58 // n) * n + 1
    while not is_prime(p): p += n
    qs = list(C.factorize(n))
    a = 2
    while True:
        g = pow(a, (p - 1) // n, p)
        if all(pow(g, n // q, p) != 1 for q in qs): break
        a += 1
    G = np.empty(n, dtype=np.int64); v = 1
    for t in range(n): G[t] = v; v = v * g % p
    mult = np.array([n // d for d in C.divisors(n)], dtype=np.int64)
    return p, G, mult

T5 = np.array([[(i // 3 ** t) % 3 - 1 for t in range(5)] for i in range(243)], dtype=np.int64)
W5 = np.array([2 ** int((row == 0).sum()) for row in T5], dtype=np.int64)
WW = W5[:, None] * W5[None, :]

def count(bs, n, p, G, mult):
    b = np.array(bs, dtype=np.int64)
    P = G[(b[:, None] * mult[None, :]) % n]            # (10, D)
    A = (T5 @ P[:5]) % p; Bn = (-(T5 @ P[5:])) % p
    mark = (A[:, None, :] == Bn[None, :, :]).any(axis=2)
    return int((mark * WW).sum())

ROWS = {(10, 6, 4): (5, 3, 2), (8, 6, 6): (4, 3, 3), (12, 4, 4): (6, 2, 2), (8, 8, 4): (4, 4, 2), (16, 2, 2): (8, 1, 1)}

def main():
    n, seed, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    rows = [tuple(int(v) for v in s.split(',')) for s in sys.argv[4:]] or list(ROWS)
    rnd = random.Random(seed); p, G, mult = setup(n)
    k = C.v3(n); q3 = 3 ** k; m = n // q3
    def crt(a, r):
        inv = pow(q3, -1, m)
        return (a + q3 * (((r - a) * inv) % m)) % n
    # self-test of the hash count against the exact count
    brief = [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598]
    if n == 2835: assert count(brief, n, p, G, mult) == 219190
    for _ in range(3):
        bs = [rnd.randrange(n) for _ in range(10)]
        Bfull = sorted(bs + bs)
        assert count(bs, n, p, G, mult) == C.count_bad(Bfull, n), 'hash count differs from the exact count'
    print('Z_%d, prime %d, seed %d: self-test passed (three random multisets of ten pairs: hash count = exact count)' % (n, p, seed), flush=True)
    t0 = time.time(); per = secs / len(rows); total = 0
    for rw in rows:
        pc = ROWS[rw]; tr = time.time(); best = (0, None); starts = 0; counts = 0; bests = []
        while time.time() - tr < per:
            cls = [c for c, k_ in enumerate(pc) for _ in range(k_)]
            a = [c + 3 * rnd.randrange(q3 // 3) for c in cls]
            pal = [rnd.randrange(m) for _ in range(rnd.choice([2, 3, 4, 6]))]
            r = [rnd.choice(pal) for _ in range(10)]
            bs = [crt(a[t], r[t]) for t in range(10)]
            order = list(range(10)); rnd.shuffle(order); bs = [bs[t] for t in order]; a = [a[t] for t in order]; r = [r[t] for t in order]
            cur = count(bs, n, p, G, mult); counts += 1; starts += 1; sbest = cur
            steps = 2500
            for st in range(steps):
                if time.time() - tr > per: break
                temp = 120.0 * (1 - st / steps) + 4.0
                t = rnd.randrange(10); a2, r2 = a[t], r[t]; u = rnd.random()
                if u < 0.3: a2 = a[t] % 3 + 3 * rnd.randrange(q3 // 3)
                elif u < 0.45:
                    same = [a[s] for s in range(10) if a[s] % 3 == a[t] % 3]; a2 = rnd.choice(same)
                elif u < 0.55:
                    lev = rnd.randrange(1, k); a2 = (a[t] + rnd.choice([1, 2]) * 3 ** lev) % q3
                elif u < 0.75: r2 = rnd.randrange(m)
                else: r2 = r[rnd.randrange(10)]
                if (a2, r2) == (a[t], r[t]): continue
                b2 = list(bs); b2[t] = crt(a2, r2)
                c2 = count(b2, n, p, G, mult); counts += 1
                if c2 >= cur or rnd.random() < math.exp((c2 - cur) / temp):
                    bs, cur = b2, c2; a[t], r[t] = a2, r2
                    if cur > sbest: sbest = cur
                    if cur > best[0]: best = (cur, sorted(bs + bs))
            bests.append(sbest)
        ex = C.count_bad(best[1], n); j0, classes = C.split(best[1], n)
        total += counts
        print('row %s on Z_%d: starts %d, counts %d, seconds %d; best %d (exact recount %d %s; first split %s at level %s) %s; the best of each start, largest five: %s%s'
              % (rw, n, starts, counts, time.time() - tr, best[0], ex, 'EQUAL' if ex == best[0] else 'DIFFERENT', tuple(len(c) for c in classes), j0, best[1],
                 sorted(bests, reverse=True)[:5], '   ABOVE 219190' if ex > 219190 else ''), flush=True)
    print('done: %d counts in %d seconds' % (total, time.time() - t0))

main()
