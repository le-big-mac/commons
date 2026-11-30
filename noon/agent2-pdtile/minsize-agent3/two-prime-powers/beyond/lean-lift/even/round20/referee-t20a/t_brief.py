# the brief's multiset: N' (bad at some e prime to 3, outside F_0), and the two structures
import numpy as np
from collections import Counter
from refcnt import bad_at, divisors, sums
B = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
n = 2835
out0 = sums(20) != 0
u = np.zeros(1 << 20, dtype=bool)
per = {}
for d in divisors(n):
    if d > 1 and d % 3:
        x = bad_at(B, d) & out0
        per[d] = int(x.sum())
        u |= x
print("the brief's multiset: |N'| =", int(u.sum()), "; outside F_0 by divisor prime to 3:", per)
print("classes modulo 5:", sorted(Counter(b % 5 for b in B).values(), reverse=True), " modulo 7:", sorted(Counter(b % 7 for b in B).values(), reverse=True))
