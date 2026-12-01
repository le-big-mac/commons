# Second look: the multiset with twenty-two different values once more, in floating point from the definition.
import numpy as np
import reflib as L
n = 93555
B = [46170, 6075, 35559, 62289, 1134, 54594, 32322, 59052, 75360, 61995, 36264, 89724, 21147, 47877, 67326, 27231, 28941, 42306, 31348, 48358, 18713, 1703]
assert len(set(B)) == 22
bad = np.zeros(1 << 22, dtype=bool)
for d in L.divisors(n):
    bad[L.float_bad(B, n, d)] = True
tot = int(bad.sum())
f0 = int(len(L.float_bad(B, n, 1)))
print("Z_%d %s: %d different values; bad signings by floating point: %d = %d + %d; 3-split %s" % (n, B, len(set(B)), tot, f0, tot - f0, [len(c) for c in L.split3(B)[1]]))
assert tot == 836930 and f0 == 705432
