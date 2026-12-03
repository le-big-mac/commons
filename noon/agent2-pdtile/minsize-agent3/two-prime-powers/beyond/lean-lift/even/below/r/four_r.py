# Role R, Remark F4 (a signing of four elements bad at an odd d has sum 0): every multiset of four elements
# containing 0 (badness does not change under translation) on some odd moduli, every signing, every divisor.
import itertools
import numpy as np
from count_r import bad_at, divisors, sum_array
tot4 = sum_array(4, {0, 1, 2, 3})
for n in (9, 15, 21, 25, 27, 35, 45, 49, 63, 75, 105):
    cnt = 0; nbad = 0; viol = 0; pairs_ok = 0
    for rest in itertools.combinations_with_replacement(range(n), 3):
        B = [0] + list(rest); cnt += 1
        bad = np.zeros(16, dtype=bool)
        for d in divisors(n): bad |= bad_at(B, d)
        k = int(bad.sum()); nbad += k
        if (bad & (tot4 != 0)).any(): viol += 1
    print(f"Z_{n}: {cnt} multisets of four elements containing 0; bad signings in all: {nbad}; multisets with a bad signing of a sum other than 0: {viol}")
