# referee: single multisets. (1) the multiset with |Exc| = 12 met by the family "ax"; (2) R16a's multiset of Remark E20'
# on Z_1001 lifted to Z_5005 with classes (4,4,4,4,4) modulo 5 (is 2074 of Statement 4 (1) attained?), and with (6,4,4,4,2).
import random, sys
import chk20
from chk20 import analyse, crt, KINDS, FAIL
rnd = random.Random(11)
A12 = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]
print("A_X with two copies of 3430, n = 5005:", A12, "-> (N', Exc, kinds) =", analyse(A12, 5005, "A12"))
for k, v in sorted(KINDS.items()): print("    minimal divisors, |sum|:", k, "half count", v)
KINDS.clear()
B = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
for sizes in [(4,4,4,4,4)] * 4 + [(6,4,4,4,2)] * 2 + [(8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2)]:
    r5 = []
    for c, s in enumerate(sizes): r5 += [c] * s
    rnd.shuffle(r5)
    A = [crt([r5[i], B[i]], [5, 1001]) for i in range(20)]
    print(sizes, "at 5, the multiset of Remark E20' at 1001, n = 5005:", A, "-> (N', Exc, kinds) =", analyse(A, 5005, "lift"))
for k, v in sorted(KINDS.items()): print("    minimal divisors, |sum|:", k, "half count", v)
print("failures:", [f for f in FAIL][:10])
