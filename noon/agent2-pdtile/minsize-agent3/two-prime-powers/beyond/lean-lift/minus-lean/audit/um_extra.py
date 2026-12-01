# Audit of U-minus, small extra questions (30 November 2026), with the functions of um_test.py:
#  (a) at K = 1, is T1 = 2*T3 - T2 exactly (so that the statement there only says 0 <= T4)?
#  (b) the smallest families with equality at some K >= 2 and T2 > T4 (the statement tight where it says more than U);
#  (c) positions all even or all odd: T2 = T3 = T4 (the statement is then Theorem U)?
#  (d) the largest K that changes T1, against the positions.
import itertools, random, sys
from um_test import counts, rand_family

rnd = random.Random(77)
groups = [(0,), (2,), (3,), (4,), (0, 0)]
n = a_fail = c_n = c_fail = 0
best = None
for i in range(6000):
    pos, systems, Kmax, mod = rand_family(rnd, groups)
    Kmax = max(Kmax, 3)
    T1, T2, T3, T4 = counts(pos, systems, Kmax, mod)[:4]
    n += 1
    if T1[1] != 2 * T3 - T2:
        a_fail += 1
    if len(set(p % 2 for p in pos)) <= 1:
        c_n += 1
        if not (T2 == T3 == T4):
            c_fail += 1
    for K in range(2, Kmax + 1):
        if T2 > T4 and T1[K] + T2 == 2 * T3 + T4 and T1[K] > T3:
            key = (len(pos), len(systems))
            if best is None or key < best[0]:
                best = (key, pos, systems, K, mod, T1, T2, T3, T4)
print(f"families {n}; (a) T1(1) != 2*T3 - T2 in {a_fail}; (c) positions of one parity: {c_n} families, not T2 = T3 = T4 in {c_fail}")
print("(b) smallest random family with equality at K >= 2, T2 > T4 and T1 > T3:", best)

# (b) exhaustively: Z, values -1, 0, 1, m <= 3, positions 0..3, two systems
found = None
for m in range(1, 4):
    V = list(itertools.product([(-1,), (0,), (1,)], repeat=m))
    for pos in itertools.product(range(4), repeat=m):
        for systems in itertools.combinations(V, 2):
            T1, T2, T3, T4 = counts(pos, list(systems), 2, (0,))[:4]
            if T2 > T4 and T1[2] + T2 == 2 * T3 + T4 and T1[2] > T3:
                found = (pos, systems, T1, T2, T3, T4)
                break
        if found:
            break
    if found:
        break
print("(b) first in the exhaustive order (Z, values -1,0,1, two systems, K = 2): pos, systems, T1 list, T2, T3, T4 =", found)
