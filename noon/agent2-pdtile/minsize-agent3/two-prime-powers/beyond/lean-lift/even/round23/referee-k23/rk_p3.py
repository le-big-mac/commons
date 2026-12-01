# Referee, second look: T23's Proposition 3' (the exact count on every set Pi of the primes 11, 13, 17, 19, with and
# without a live level of 23) against exact counts (rk_lib, every divisor), on multisets with (i) to (viii) and random
# overlaps; and K23's Proposition 4 as its largest value.
import sys, random, time
from itertools import combinations
from math import comb
import numpy as np
sys.path.insert(0, '.')
import rk_lib as L
import rk_test as T
M = 23
def count(B, fac):
    bad = np.zeros(1 << 22, dtype=bool)
    for d in L.divisors(fac):
        if d: bad[L.bad_at(B, d)] = True
    return 2 * int(bad.sum())
rnd = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time()
n_ms = 0; n_counts = 0; pats = {}; worst = 0
while time.time() - t0 < secs:
    o = list(range(M)); rnd.shuffle(o)
    S3 = o[:2]; S5 = o[2:6]; S7 = o[6:12]; y = o[12]; O = o[13:]
    T11 = S3 + S5 + S7 + [y]
    b = rnd.choice([0, 0, 1]); a = rnd.choice([0, 0, 1, 1, 2, 3]); a = min(a, 5 - b)
    Z = rnd.sample(S7, a) + ([y] if b else []) + rnd.sample(O, 5 - a - b); T13 = S3 + S5 + Z
    r = rnd.choice([i for i in range(M) if i not in S3 + S5]); T17 = S3 + S5 + [r]
    hh = rnd.choice([0, 0, 1, 1, 2, 3]); s3in = rnd.random() < 0.35
    got = rnd.sample(S7 + [y], hh) + (S3 if s3in and hh <= 3 else [])
    pool = [i for i in range(M) if i not in S7 + [y] + S3]
    if not (s3in and hh <= 3) and rnd.random() < 0.5: pool = pool + [S3[0]]
    T19 = got + rnd.sample(pool, 5 - len(got))
    h = len(set(T19) & set(S7 + [y])); s3 = int(set(S3) <= set(T19))
    digs = {}
    for q, Tq in ((11, T11), (13, T13), (17, T17), (19, T19)):
        digs[q] = T.digits_from_classes(rnd, q, 1, [Tq] + [[i] for i in range(M) if i not in Tq], 1)
    oo = list(range(M)); rnd.shuffle(oo); digs[23] = T.digits_from_classes(rnd, 23, 1, [[i] for i in oo], 1)
    for p, S in ((3, S3), (5, S5), (7, S7)): digs[p] = T.single_digits(rnd, p, 1, sorted(S))
    n_ms += 1; pats[(a, b, h, s3)] = pats.get((a, b, h, s3), 0) + 1
    for k in range(5):
        for Pi in combinations((11, 13, 17, 19), k):
            for t in (0, 1):
                primes = [3, 5, 7] + list(Pi) + ([23] if t else [])
                n, B = L.crt_build({p: digs[p] for p in primes}, {p: 1 for p in primes})
                c = count(B, {p: 1 for p in primes})
                i11, i13, i17, i19 = (11 in Pi), (13 in Pi), (17 in Pi), (19 in Pi)
                f = (942240 + 3774 * i11 + 994 * i13 + 76 * i17 + 20 * i19
                     - (i11 and i13) * (4 + 4 * b + 2 * comb(a + b, 3) + 2 * comb(a + b, 2))
                     - (i11 and i19) * 2 * comb(h, 2) - (i17 and i19) * 2 * s3 + 2 * t * (not i11))
                assert c == f, ("T23's Proposition 3' DIFFERS", Pi, t, (a, b, h, s3), c, f)
                k4 = 942240 + 3774 * i11 + 994 * i13 + 76 * i17 + 20 * i19 + 2 * t - 4 * (i11 and i13) - 2 * (i11 and t)
                assert c <= k4, ("K23's Proposition 4 EXCEEDED", Pi, t, c, k4)
                if a <= 1 and b == 0 and h <= 1 and s3 == 0: assert c == k4
                n_counts += 1
print("seed %s: multisets with (i) to (viii): %d; different (a, b, h, [S_3 in T_19]): %d; exact counts (one for each of the 16 sets Pi, with and without 23): %d" % (sys.argv[1], n_ms, len(pats), n_counts))
print("ASSERTED in every one: the count = the formula of T23's Proposition 3'; the count <= the number of K23's Proposition 4, with equality when a <= 1, b = 0, h <= 1 and S_3 is not inside T_19")
print("patterns:", sorted(pats.items()))
