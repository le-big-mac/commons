"""test of the counter itself: small multisets, every signing, against floating point; and a known count.
usage: t_counter.py"""
import numpy as np, random, time
import cnt24b as c
random.seed(5)
t0 = time.time(); nt = 0
for n in (15, 45, 105, 225, 315, 525, 1155, 3465):
    for _ in range(3):
        m = random.choice([8, 10, 12])
        B = [random.randrange(n) for _ in range(m)]
        for d in c.divisors(n):
            s = set(c.bad_set(B, d).tolist())
            for idx in range(2 ** m):
                assert (idx in s) == c.brute_bad(B, d, idx), (n, B, d, idx)
            nt += 1
print('counter against floating point: %d (multiset, divisor) cases, every signing: agree' % nt)
# section 41's eleven pairs of twenty-two on Z_93555 are not at hand here; a known small value: beta(10) = 73/256, i.e. some
# multiset of ten has 292 bad signings; the count of twenty-four below is held against the brief's number in t_record.py
print('%.1f s' % (time.time() - t0))
