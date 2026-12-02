# Referee h24b: case C with a live level below: built multisets with signings bad at 5^j * 7 (outside Pure_i and A(B)),
# counted exactly; mylib2.analyse asserts: N' = Pure_i u A u (bad at a divisor with a lower exponent of 5), and X = 0 without a live level below.
import sys
import mycount as mc
import mylib2 as ml

def crt(res, mods):
    n = 1
    for m in mods:
        n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m
        x += r * q * pow(q, -1, m)
    return x % n

def build(groups, r7groups, mods=(25, 7), eleven=None):
    # groups: list of lists of subclass sizes (group j in the class j modulo 5, subclass t at the digit t);
    # r7groups: for each group, for each subclass, the list of residues modulo 7 of its elements
    r5 = []
    r7 = []
    for j, (g, r7g) in enumerate(zip(groups, r7groups)):
        for t, (s, rr) in enumerate(zip(g, r7g)):
            assert len(rr) == s
            r5 += [j + 5 * t] * s
            r7 += rr
    if eleven is None:
        return [crt(t, mods) for t in zip(r5, r7)]
    return [crt(t, mods) for t in zip(r5, r7, eleven)]

tests = []
# (7,1^4)+(1^5) with classes 4, 2, 2 in three groups (Tool 1: 1680); level 1: (11,5,4,2,2)
tests.append(("C: (7,1^4)+(1^5) with (4), (2), (2); the level below is (11,5,4,2,2)",
              [[7, 1, 1, 1, 1], [1, 1, 1, 1, 1], [4], [2], [2]],
              [[[0] * 7, [1], [2], [3], [4]], [[0], [1], [2], [3], [4]], [[5, 5, 5, 6]], [[5, 6]], [[5, 6]]]))
# the same with the class of four as two and two
tests.append(("C: the same, the class of four in the residues 5, 6, 0, 0",
              [[7, 1, 1, 1, 1], [1, 1, 1, 1, 1], [4], [2], [2]],
              [[[0] * 7, [1], [2], [3], [4]], [[0], [1], [2], [3], [4]], [[5, 6, 0, 0]], [[5, 6]], [[5, 6]]]))
# (7,3,1^3)+(1^5) with three classes of two (Tool 1: 1680); level 1: (13,5,2,2,2)
tests.append(("C: (7,3,1^3)+(1^5) with (2), (2), (2); the level below is (13,5,2,2,2)",
              [[7, 3, 1, 1, 1], [1, 1, 1, 1, 1], [2], [2], [2]],
              [[[0] * 7, [1] * 3, [2], [3], [4]], [[0], [1], [2], [3], [4]], [[5, 6]], [[5, 6]], [[5, 6]]]))
# (3,1^4)+(1^5) with classes 8, 2, 2: level 1: (8,7,5,2,2)
tests.append(("C: (3,1^4)+(1^5) with (8), (2), (2); the level below is (8,7,5,2,2)",
              [[3, 1, 1, 1, 1], [1, 1, 1, 1, 1], [8], [2], [2]],
              [[[0] * 3, [1], [2], [3], [4]], [[0], [1], [2], [3], [4]], [[5, 5, 5, 6, 0, 0, 1, 1]], [[5, 6]], [[5, 6]]]))
# C5 for comparison: (9,1^4)+(1^5) with three classes of two: level 1 (13,5,2,2,2): 252
tests.append(("C5: (9,1^4)+(1^5) with (2), (2), (2)",
              [[9, 1, 1, 1, 1], [1, 1, 1, 1, 1], [2], [2], [2]],
              [[[0] * 9, [1], [2], [3], [4]], [[0], [1], [2], [3], [4]], [[5, 6]], [[5, 6]], [[5, 6]]]))
for tag, groups, r7g in tests:
    B = build(groups, r7g)
    o = ml.analyse(B, 175)
    print("%s | Z_175 | case %s | level %s | S = %s | P = %s | |A| = %d | X (outside Pure_i and A) = %s | a live level below: %s | |N'| = %d | bound %s | B = %s" % (
        tag, o["case"], o.get("i"), o.get("S"), o.get("P"), o["A"], o.get("X"), o.get("lowlive"), o["N"], o["bound"], sorted(B)), flush=True)
print("done: no assertion failed")
