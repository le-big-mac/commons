# Second look: a built multiset with two fives (no large union) and S' from the second level of 5; and Remark L's added clause.
from lib888 import analyse
from run888 import build
r5 = [[0, 5, 10, 15, 20, 1, 6, 11], [16, 21, 2, 2, 3, 3, 4, 4], [16, 21, 7, 7, 8, 8, 9, 9]]
X = [build(75, [j] * 8, r5[j], [0] * 8) for j in range(3)]
r = analyse(X, 75, name="G1 (two fives at level 1, classes of five (1^5) modulo 25)")
assert r["nfives"] == 2 and r["nlarge"] == 0
r5 = [[0, 5, 10, 15, 20, 1, 6, 11], [16, 21, 2, 2, 3, 3, 4, 4], [16, 21, 7, 7, 8, 8, 9, 9]]
r7 = [[0, 0, 1, 2, 3, 4, 5, 6]] * 3
X = [build(525, [j] * 8, r5[j], r7[j]) for j in range(3)]
r = analyse(X, 525, name="G2 (the same with every class (2,1^6) at 7)")
# Remark L, the clause added: all three classes with signings in O, on one and on two exponents
best1 = max((a + 24) * (b + 24) * (c + 24) - 24 ** 3 for a in range(1, 9) for b in range(1, 9) for c in range(1, 9))
dist = [(x, y) for x in range(9) for y in range(9 - x) if x + y >= 1]
def F2(ds):
    tot = 0
    for v in (0, 1):
        pr = 1; pz = 1
        for (x, y) in ds:
            m = 0 if x > 0 else 1
            z = 70 if v < m else 24
            pr *= (x, y)[v] + z; pz *= z
        tot += pr - pz
    return tot
best2 = max(F2((a, b, c)) for a in dist for b in dist for c in dist)
print("Remark L: every class with a signing in O: one exponent", best1, "(", 8 ** 3, "choices); two exponents", best2, "(", len(dist) ** 3, "choices)")
assert (best1, best2) == (18944, 49952)
print("one class without O, one exponent:", max((a + 24) * (b + 24) * 70 - 24 * 24 * 70 for a in range(9) for b in range(9)))
