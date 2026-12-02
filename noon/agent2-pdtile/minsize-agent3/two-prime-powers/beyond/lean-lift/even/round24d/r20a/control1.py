"""control: my forms (rlib) against the forms of exactn (another criterion's writing) on random multisets; exact sets compared"""
import sys, random
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn, rlib
random.seed(5)
k = 0
for n in (105, 315, 525, 1155, 3465, 735, 2205):
    for m in (10, 12, 14):
        for rep in range(4):
            B = [random.randrange(n) for _ in range(m)]
            if rep % 2:      # structured: pairs
                B = [x for x in B[:m // 2] for _ in (0, 1)]
            S = exactn.Signings(m)
            for d in rlib.divisors(n):
                a = np.sort(S.bad_at(B, d)); b = np.sort(rlib.Sg(m).bad_at(B, d))
                assert len(a) == len(b) and (a == b).all(), (n, B, d)
            k += 1
print('RESULT: %d multisets, every bad set at every divisor equal by the two criteria' % k)
