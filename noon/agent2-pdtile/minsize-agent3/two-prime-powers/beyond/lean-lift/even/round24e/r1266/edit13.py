"""R1266, last replacements: makes iii1266c.py from iii1266b.py: the same evaluation, with the case 'both c' parted in
two (v_Y = j_X, the lower of the two levels at j_X; and both levels above j_X), and the case (b) of (7,5) with the level
l at or above the split level of the class of six whose level is not below j_X: for the second referee's two hand lines
and its added case for (7,5)."""
s = open('iii1266b.py').read()
old = """                    k = (sp, npr, case)
                    if t > best.get(k, -1): best[k] = t
"""
new = """                    k = (sp, npr, case)
                    if t > best.get(k, -1): best[k] = t
                    if case == 'both c':
                        k2 = (sp, npr, 'c=' if min(Y[2], Z[2]) == jX else 'c>')
                        if t > best2.get(k2, -1): best2[k2] = t
                    if sp == (7, 5) and case == 'both b' and len(ostar) > 1:
                        hi = Z if Y[2] < jX else Y          # the class of six whose level is at or above j_X
                        if ostar[1][0] >= hi[1]: m75[0] = max(m75[0], t)
"""
assert s.count(old) == 1; s = s.replace(old, new)
old = "best = {}; n64096 = 0\n"
assert s.count(old) == 1; s = s.replace(old, "best = {}; n64096 = 0; best2 = {}; m75 = [0]\n")
i = s.index('if L != 7:'); s = s[:i] + '''assert L == 7
C1 = [sp for sp in ORDER if sp in CRUDE]
assert len(C1) == 15
print("case (c) (O(Y), O(Z) not empty, no level below j_X) in two parts, n' = 8 (n' = 0): the lower level at j_X | both levels above j_X")
for sp in ORDER:
    print("%-10s | %6d (%6d) | %6d (%6d)" % (str(sp).replace(' ', ''), best2.get((sp, 8, 'c='), 0), best2.get((sp, 0, 'c='), 0), best2.get((sp, 8, 'c>'), 0), best2.get((sp, 0, 'c>'), 0)))
for sp in ORDER:
    for npr in (0, 8): assert max(best2.get((sp, npr, 'c='), 0), best2.get((sp, npr, 'c>'), 0)) == best.get((sp, npr, 'both c'), 0)
# the second referee's two hand lines for case (c) (its second report, change 1)
for sp in C1:
    o, aII, mX = CRUDE[sp]
    assert best2.get((sp, 8, 'c>'), 0) == best2.get((sp, 0, 'c>'), 0) <= 400 * o + 56 * mX, sp
assert [best2[(sp, 8, 'c>')] for sp in ((10, 2), (5, 4, 3), (9, 3), (6, 6))] == [62048, 61376, 61152, 60704]
assert [400 * CRUDE[sp][0] + 56 * CRUDE[sp][2] for sp in ((10, 2), (5, 4, 3), (9, 3), (6, 6), (4, 4, 4))] == [62048, 61376, 61152, 60704, 64096]
ten = [sp for sp in C1 if sp not in ((4, 4, 4), (10, 2), (5, 4, 3), (9, 3), (6, 6))]
assert len(ten) == 10 and max(400 * CRUDE[sp][0] + 56 * CRUDE[sp][2] for sp in ten) == 55328 == max(best2.get((sp, 8, 'c>'), 0) for sp in ten)
top_eq = max(best2.get((sp, npr, 'c='), 0) for sp in ORDER for npr in (0, 8))
assert top_eq <= 51808 == 160 * 146 + 56 * 508
# (7,5) in case (b) with l at or above the split level of the class of six whose level is not below j_X
assert 56 * 160 + 72 * 64 + 16 * 168 == 16256 and 128 * 160 == 20480 and m75[0] <= 38560 + 16 * 160 + 16256 == 57376
# the formula of case (b) for the 3-splits with clause (1) only, read for the three others
assert [38560 + 16 * m + 160 * o for (o, m) in ((146, 312), (144, 264), (144, 224))] == [66912, 65824, 65184]
print("ASSERTED: case (c) with both levels above j_X, for the fifteen 3-splits that have clause (1) only: at most 400 o* + 56 m_X, that is 62048 for (10,2), 61376 for (5,4,3), 61152 for (9,3), 60704 for (6,6), at most 55328 for the ten others (and 64096 for (4,4,4))")
print("ASSERTED: case (c) with the lower level at j_X, every 3-split: at most 51808 = 160*146 + 56*508 (the largest entry is %d)" % top_eq)
print("ASSERTED: (7,5) in case (b) with l at or above that split level: at most 57376 = 38560 + 16*160 + 16256 (the largest entry is %d); 66912, 65824, 65184 from the formula of case (b) with the numbers of clause (1) for (8,2,2), (6,4,2), (7,5)" % m75[0])
'''
open('iii1266c.py', 'w').write(s.replace('usage: iii1266b.py', 'usage (iii1266c.py is made from iii1266b.py by edit13.py and prints the two parts of case (c) only): iii1266b.py'))
