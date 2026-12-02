"""R1266, after the reports: the evaluation of iii1266.py again, BY CASE, for the hand lines of the first referee (its
change 1), for 'who has 64096' and for the number of levels of 3.  The frame and the profiles are those of iii1266.py
(Lemma F12 with the numbers of Lemma L12).  Cases:
  both a = O(Y), O(Z) not empty, both levels v_Y, v_Z below j_X;   both b = exactly one below;   both c = none below;
  one below / one above = exactly one of O(Y), O(Z) not empty, its level below j_X / at or above j_X;   none = both empty.
usage (iii1266c.py is made from iii1266b.py by edit13.py and prints the two parts of case (c) only): iii1266b.py          (levels 1..7: the table by case with n' = 8 and n' = 0, and the ASSERTIONS)
       iii1266b.py L        (levels 1..L only: the largest value by 3-split)"""
import sys
L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
INF = 99
def six_options():
    out = [(False, INF, INF)]
    for j in range(1, L + 1):
        for v in range(j, L + 1): out.append((True, j, v))
    return out
SIX = six_options()
def total(npr, jX, alpha, ostar, Y, Z):
    hY, jY, vY = Y; hZ, jZ, vZ = Z
    qb = lambda K, v: 8 if (K[0] and v >= K[1]) else 20
    t = 0
    if hY: t += 2 * alpha(vY) * (qb(Z, vY) + (2 if (hZ and vY == vZ) else 0))
    if hZ: t += 2 * alpha(vZ) * qb(Y, vZ)
    t += sum(c * qb(Y, mu) * qb(Z, mu) for mu, c in ostar)
    ey = hY and vY < jX; ez = hZ and vZ < jX
    if ey: t += npr * 8 * qb(Z, vY)
    if ez: t += npr * 8 * qb(Y, vZ)
    if hY and hZ: case = 'both a' if (ey and ez) else ('both b' if (ey or ez) else 'both c')
    elif hY or hZ: case = 'one below' if (ey or ez) else 'one above'
    else: case = 'none'
    return t, case
CRUDE = {(11, 1): (0, 0, 0), (9, 3): (126, 0, 192), (8, 4): (48, 420, 468), (6, 6): (84, 400, 484), (10, 2): (84, 508, 508),
         (10, 1, 1): (92, 508, 0), (9, 2, 1): (0, 508, 0), (8, 3, 1): (78, 508, 0), (7, 4, 1): (70, 508, 0), (6, 5, 1): (80, 508, 0),
         (7, 3, 2): (98, 508, 112), (6, 3, 3): (126, 508, 88), (5, 5, 2): (96, 508, 128), (5, 4, 3): (140, 508, 96), (4, 4, 4): (130, 508, 216)}
ORDER = [(12,), (11, 1), (10, 2), (9, 3), (8, 4), (7, 5), (6, 6), (10, 1, 1), (9, 2, 1), (8, 3, 1), (8, 2, 2), (7, 4, 1), (7, 3, 2),
         (6, 5, 1), (6, 4, 2), (6, 3, 3), (5, 5, 2), (5, 4, 3), (4, 4, 4)]
def gen_crude(sp, npr):
    o, aII, mX = CRUDE[sp]
    for jX in range(1, L + 1):
        al = lambda v, jX=jX: (924 + npr) if v < jX else (aII if v == jX else mX)
        yield jX, al, [(jX, o)]
def gen_12(npr):
    yield INF, (lambda v: 924 + npr), []
def gen_822(npr):
    for jX in range(1, L + 1):
        al = lambda v, jX=jX: (924 + npr) if v < jX else (508 if v == jX else 280)
        yield jX, al, [(jX, 114)]
        for a1 in range(jX + 1, L + 1):
            for a2 in list(range(a1 + 1, L + 1)) + [None]:
                for c1 in range(1, 9):
                    c2 = 8 - c1
                    if a2 is None and c2 > 0: continue
                    if a2 is not None and c2 == 0: continue
                    def al(v, jX=jX, a1=a1, a2=a2, c1=c1, c2=c2):
                        if v < jX: return 924 + npr
                        if v == jX: return 508
                        if v < a1: return 280
                        return 4 * (24 + (c1 if v == a1 else 0) + (c2 if (a2 is not None and v == a2) else 0))
                    yield jX, al, [(jX, 114), (a1, 4 * c1)] + ([(a2, 4 * c2)] if a2 is not None else [])
def gen_642(npr):
    for jX in range(1, L + 1):
        al = lambda v, jX=jX: (924 + npr) if v < jX else (508 if v == jX else 240)
        yield jX, al, [(jX, 120)]
        for j6 in range(jX + 1, L + 1):
            for v6 in range(j6, L + 1):
                def al(v, jX=jX, j6=j6, v6=v6):
                    if v < jX: return 924 + npr
                    if v == jX: return 508
                    if v < j6: return 240
                    return 12 * (8 + (2 if v == v6 else 0))
                yield jX, al, [(jX, 120), (v6, 24)]
def gen_75(npr):
    for jX in range(1, L + 1):
        al = lambda v, jX=jX: (924 + npr) if v < jX else (16 if v == jX else 56)
        yield jX, al, [(jX, 16 + 56)]
        for l5 in range(jX + 1, L + 1):
            def al(v, jX=jX, l5=l5):
                if v < jX: return 924 + npr
                if v == jX: return 16
                if v < l5: return 56
                return 168 if v == l5 else 0
            for ca in (0, 56): yield jX, al, [(jX, 16 + ca), (l5, 128 - ca)]
def gens(sp, npr):
    if sp == (12,): return gen_12(npr)
    if sp == (8, 2, 2): return gen_822(npr)
    if sp == (6, 4, 2): return gen_642(npr)
    if sp == (7, 5): return gen_75(npr)
    return gen_crude(sp, npr)
CASES = ['both a', 'both b', 'both c', 'one below', 'one above', 'none']
best = {}; n64096 = 0; best2 = {}; m75 = [0]
for sp in ORDER:
    for npr in (0, 8):
        for jX, al, ostar in gens(sp, npr):
            for Y in SIX:
                for Z in SIX:
                    t, case = total(npr, jX, al, ostar, Y, Z)
                    k = (sp, npr, case)
                    if t > best.get(k, -1): best[k] = t
                    if case == 'both c':
                        k2 = (sp, npr, 'c=' if min(Y[2], Z[2]) == jX else 'c>')
                        if t > best2.get(k2, -1): best2[k2] = t
                    if sp == (7, 5) and case == 'both b' and len(ostar) > 1:
                        hi = Z if Y[2] < jX else Y          # the class of six whose level is at or above j_X
                        if ostar[1][0] >= hi[1]: m75[0] = max(m75[0], t)
                    if t == 64096:
                        n64096 += 1
                        # who has 64096 (necessary conditions, by this evaluation)
                        assert sp == (4, 4, 4) and Y[0] and Z[0] and jX < Y[1] and jX < Z[1] and (Y[2] < Z[1] or Z[2] < Y[1]), (sp, jX, Y, Z)
top = {(sp, npr): max(best.get((sp, npr, c), 0) for c in CASES) for sp in ORDER for npr in (0, 8)}
assert L == 7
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
