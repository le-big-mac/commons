# Referee: built multisets of sixteen elements on Z_5005 = Z_(5*7*11*13), N' counted exactly (all 65536 signings, every divisor).
import numpy as np
from rcount import *
n = 5005; MODS = [5, 7, 11, 13]
def crt(res):
    x = 0
    for r, q in zip(res, MODS):
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x
def report(name, r5, r7, r11, r13):
    A = [crt([r5[i], r7[i], r11[i], r13[i]]) for i in range(16)]
    m = 16
    sums = all_sums(np.ones(m, dtype=np.int64), m); nz = sums != 0
    tot = np.zeros(1 << m, dtype=bool); by = {}
    for d in divisors(n):
        if d == 1: continue
        mk = np.zeros(1 << m, dtype=bool); mk[bad_at(A, d)] = True
        mk &= nz
        if mk.any(): by[d] = int(mk.sum())
        tot |= mk
    i1, st = first_live_level(A, 5, n)
    n5 = by.get(5 ** i1, 0) if i1 else 0
    print("%s: %s on Z_%d: |N'| = %d, |N_5| = %d, large: %s; outside sum 0 by divisor: %s; 5: %s, 7: %s, 11: %s, 13: %s" % (
        name, sorted(A), n, int(tot.sum()), n5, is_large(A, n), by, tree_structure(A, 5, n)[1], tree_structure(A, 7, n)[1], tree_structure(A, 11, n)[1], tree_structure(A, 13, n)[1]))
    return int(tot.sum()), n5
# indices: T1 = 0..6 (seven), S7 = 7..11 (five single elements of 7), T2 = 12..15 (four)
r5 = [0] * 12 + [1, 2, 3, 4]
r7 = [0] * 7 + [2, 3, 4, 5, 6] + [1] * 4
z = [0] * 16
a = report("(7,4,1^5) at 7, (12,1,1,1,1) at 5", r5, r7, z, z)
r11 = [0, 0] + list(range(1, 11)) + [0] * 4
b = report("the same with (6,1^10) at 11", r5, r7, r11, z)
r13 = list(range(1, 13)) + [0] * 4
c = report("the same with (6,1^10) at 11 and (4,1^12) at 13", r5, r7, r11, r13)
assert c[1] == 0 and c[0] <= 96
# (10,1^6) at 7 with the eleven (7,1,1,1,1) at 5, then 11 and 13 on top
r5b = [1] * 7 + [2, 3, 4] + [0] * 6
r7b = [0] * 10 + [1, 2, 3, 4, 5, 6]
d = report("(10,1^6) at 7, (7,6,1,1,1) at 5", r5b, r7b, z, z)
