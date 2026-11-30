# The criterion on moduli 2n', n' odd, held against counts from the definition: bad(B on Z_2n') = A union (A twisted by the parities),
# A = bad(B reduced modulo n').  Random multisets on several moduli; the whole sets are compared.
import random
import numpy as np
from rn_core import bad_set
random.seed(41)
rng = np.random.default_rng(41)
cases = 0
for n1 in (15, 45, 105, 135, 315, 405, 945, 2835):
    for m in (9, 12, 14):
        for rep in range(4):
            if rep % 2:
                half = [random.randrange(2 * n1) for _ in range(m // 2)]
                B = half + half + ([random.randrange(2 * n1)] if m % 2 else [])
            else:
                g = random.choice([1, 3, 5, 9, 15])
                B = [(random.randrange(2 * n1 // g) * g + random.randrange(2)) % (2 * n1) for _ in range(m)]
            big, _ = bad_set(B, 2 * n1, rng)
            A, _ = bad_set([b % n1 for b in B], n1, rng)
            mask = sum(1 << i for i, b in enumerate(B) if b % 2)
            idx = np.arange(1 << m, dtype=np.int64)
            tw = A[idx ^ mask]
            assert (big == (A | tw)).all(), (n1, B)
            assert int(big.sum()) == 2 * int(A.sum()) - int((A & tw).sum())
            cases += 1
print("multisets for which the bad set modulo 2n' equals A union its twist, as sets of signings:", cases)
