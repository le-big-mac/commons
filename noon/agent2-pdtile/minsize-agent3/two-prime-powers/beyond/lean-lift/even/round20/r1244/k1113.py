"""R1244: a side check of one clause of T20's Lemma N20 (a) ("the kinds 11 and 13 do not occur together").
A multiset of twenty elements on Z_1001 = 7 * 11 * 13: K = fourteen elements that are 0 modulo 7 and s_1..s_6 = 1..6 modulo 7;
modulo 13: s_1..s_6, k_1, k_2 are 0 and k_3..k_14 are 1..12 (one full group (8,1^12));
modulo 11: s_1..s_6, k_1..k_4 are 0 and k_5..k_14 are 1..10 (one full group (10,1^10)).
Printed: the number of signings outside F_0 by the set of divisors at which they are bad (fast20.bad_sets, exact),
and the total by lib20.count (the second counter)."""
import numpy as np
from collections import Counter
import fast20, lib20
def crt(res):
    x, M = 0, 1
    for q, r in res:
        t = ((r - x) * pow(M, -1, q)) % q; x += M * t; M *= q
    return x
B = []
for i in range(6): B.append(crt([(7, i + 1), (13, 0), (11, 0)]))
for j in range(14): B.append(crt([(7, 0), (13, 0 if j < 2 else j - 1), (11, 0 if j < 4 else j - 3)]))
n = 1001; assert len(B) == 20
print('B on Z_1001:', B); print('classes modulo 7, 11, 13:', lib20.classes(B, 7), lib20.classes(B, 11), lib20.classes(B, 13))
bs = fast20.bad_sets(B, n); F0 = bs[1]; keys = sorted(d for d in bs if d > 1)
pat = Counter()
M = np.array([bs[d] for d in keys])
for col in np.nonzero(M.any(axis=0) & ~F0)[0]: pat[tuple(d for d, m in zip(keys, M[:, col]) if m)] += 2
for k, v in sorted(pat.items()): print('   outside F_0, bad exactly at the divisors %s: %d signings' % (list(k), v))
tot = 2 * int((M.any(axis=0) | F0).sum()); print('bad signings: %d by fast20, %d by lib20.count' % (tot, lib20.count(B, n)))
k13 = sum(v for k, v in pat.items() if any(d % 13 == 0 for d in k) and not any(d % 13 for d in k))
k11 = sum(v for k, v in pat.items() if any(d % 11 == 0 for d in k) and not any(d % 11 for d in k) and not any(d % 13 == 0 for d in k))
print('signings outside F_0 whose bad divisors are all multiples of 13: %d; whose bad divisors are all multiples of 11 and none of 13: %d' % (k13, k11))
