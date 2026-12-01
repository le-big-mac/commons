# Referee: Proposition 3 on systems of the kind OTHER than the brief's multiset, and the count on every set of primes
# that follows from the table of coincidences in the proof of Theorem 2 (each coincidence is between two named sets):
#   942240 + 3774[11] + 994[13] + 76[17] + 20[19] - [11,13](4 + 4b + 2C(a+b,3) + 2C(a+b,2)) - [11,19] 2C(h,2)
#          - [17,19] 2[S_3 in T_19] + 2[23 in the modulus and 11 not]
# for systems with (iv) and the containments of (v) to (vii) at the primes that are there.
import sys, random, time
from math import comb
from rf_exact import Counter
from rf_tests import top_sets, level1, general, M

C = Counter(M)
rnd = random.Random(int(sys.argv[1]))
t0 = time.time()
n_done = 0
n_eq = 0
for bits in range(16):
    Pi = [q for j, q in enumerate((11, 13, 17, 19)) if (bits >> j) & 1]
    for w23 in (0, 1):
        for rep in range(5):
            a = rnd.randrange(0, 6); b = rnd.choice([0, 1])
            if a + b > 5:
                a = 5 - b
            s3in = rnd.random() < 0.4
            h = rnd.randrange(0, (3 if s3in else 5) + 1)
            if rep == 0:
                a, b, h, s3in = rnd.choice([0, 1]), 0, rnd.choice([0, 1]), False
            ts = top_sets(rnd, a, b, h, s3in)
            res = {p: level1(rnd, p, ts[p]) for p in [3, 5, 7] + Pi}
            if w23:
                res[23] = rnd.sample(range(23), 23)
            B, n = general(res)
            got = C.count(B, n)
            i11, i13, i17, i19 = (11 in Pi), (13 in Pi), (17 in Pi), (19 in Pi)
            bound = 942240 + 3774 * i11 + 994 * i13 + 76 * i17 + 20 * i19 - 4 * (i11 and i13) + 2 * ((not i11) and w23)
            want = (942240 + 3774 * i11 + 994 * i13 + 76 * i17 + 20 * i19
                    - (i11 and i13) * (4 + 4 * b + 2 * comb(a + b, 3) + 2 * comb(a + b, 2))
                    - (i11 and i19) * 2 * comb(h, 2) - (i17 and i19) * 2 * (1 if s3in else 0) + 2 * ((not i11) and w23))
            assert got <= bound, ('Proposition 3 broken', got, bound, B, n)
            assert got == want, ('count by set of primes', got, want, Pi, w23, a, b, h, s3in, B, n)
            n_done += 1
            n_eq += (got == bound)
print('systems of the kind on 105 * prod(Pi) [* 23], all 16 sets Pi, with and without 23, random (a, b, h, S_3 in T_19): %d counted; ASSERTED: at most the bound of Proposition 3 (equal in %d), and equal to the count by set of primes named in the head of this program; seconds %.0f' % (n_done, n_eq, time.time() - t0))
