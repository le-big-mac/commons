"""R1266, after the reports: the evaluation of iii1266.py again, BY CASE, for the hand lines of the first referee (its
change 1), for 'who has 64096' and for the number of levels of 3.  The frame and the profiles are those of iii1266.py
(Lemma F12 with the numbers of Lemma L12).  Cases:
  both a = O(Y), O(Z) not empty, both levels v_Y, v_Z below j_X;   both b = exactly one below;   both c = none below;
  one below / one above = exactly one of O(Y), O(Z) not empty, its level below j_X / at or above j_X;   none = both empty.
usage: iii1266b.py          (levels 1..7: the table by case with n' = 8 and n' = 0, and the ASSERTIONS)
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
best = {}; n64096 = 0
for sp in ORDER:
    for npr in (0, 8):
        for jX, al, ostar in gens(sp, npr):
            for Y in SIX:
                for Z in SIX:
                    t, case = total(npr, jX, al, ostar, Y, Z)
                    k = (sp, npr, case)
                    if t > best.get(k, -1): best[k] = t
                    if t == 64096:
                        n64096 += 1
                        # who has 64096 (necessary conditions, by this evaluation)
                        assert sp == (4, 4, 4) and Y[0] and Z[0] and jX < Y[1] and jX < Z[1] and (Y[2] < Z[1] or Z[2] < Y[1]), (sp, jX, Y, Z)
top = {(sp, npr): max(best.get((sp, npr, c), 0) for c in CASES) for sp in ORDER for npr in (0, 8)}
if L != 7:
    print("levels 1..%d only: largest value %d; by 3-split (n' = 8): %s" % (L, max(top.values()), ", ".join("%s %d" % (str(sp).replace(' ', ''), top[(sp, 8)]) for sp in ORDER)))
    print("   largest value of a 3-split other than (4,4,4): %d" % max(v for (sp, npr), v in top.items() if sp != (4, 4, 4)))
    raise SystemExit
print("the evaluation by case, levels 1..7; each entry: n' = 8 (n' = 0)")
print("3-split    | " + " | ".join("%-15s" % c for c in CASES))
for sp in ORDER:
    print("%-10s | " % str(sp).replace(' ', '') + " | ".join("%6d (%6d)" % (best.get((sp, 8, c), 0), best.get((sp, 0, c), 0)) for c in CASES))
B = lambda sp, c, npr=8: best.get((sp, npr, c), 0)
# the first referee's hand lines (its change 1), held against this evaluation, case by case
assert 40 * 932 + 160 * 8 == 38560
assert B((4, 4, 4), 'both b') == 62816 == 38560 + 16 * 216 + 160 * 130
assert max(B(sp, 'both b') for sp in ORDER if sp not in ((8, 2, 2), (6, 4, 2), (7, 5))) == 62816          # the 3-splits of Lemma L12 (1): largest for (4,4,4)
assert all(B(sp, 'both b') <= 38560 + 16 * max(CRUDE[sp][1], CRUDE[sp][2]) + 160 * CRUDE[sp][0] for sp in CRUDE)
assert B((8, 2, 2), 'both b') == 63456 == 38560 + 114 * 160 + max(32 * 160 + 16 * 96, 32 * 64 + 16 * 280)
assert B((6, 4, 2), 'both b') == 63136 == 38560 + 120 * 160 + 5376 and 5376 == 24 * 160 + 16 * 96 == 24 * 64 + 16 * 240
assert B((7, 5), 'both b') == 61600 == 38560 + 16 * 160 + 128 * 160
assert B((6, 4, 2), 'both c') == 62976 == 120 * 400 + 14976 and 14976 == 56 * 96 + 24 * 400 == 40 * 240 + 16 * 96 + 24 * 160 == 56 * 240 + 24 * 64
assert B((7, 5), 'both c') == 57600 == 144 * 400
assert B((8, 2, 2), 'both c') == 63776 and B((4, 4, 4), 'both c') == 64096
assert max(B(sp, 'both a') for sp in ORDER) == 63328 == B((8, 2, 2), 'both a')
assert max(B(sp, 'one below') for sp in ORDER) == 61920 == 38560 + 160 * 146
assert max(B(sp, 'one above') for sp in ORDER) == 62240 == 114 * 400 + 32 * 400 + 40 * 96 == B((8, 2, 2), 'one above')
assert max(B(sp, 'none') for sp in ORDER) == 58400 == 400 * 146
assert max(max(B(sp, c), B(sp, c, 0)) for sp in ORDER for c in ('one below', 'one above')) == 62240          # O(Y) or O(Z) empty: at most 62240
assert n64096 > 0 and max(top.values()) == 64096
print("ASSERTED: the hand lines for case (b) (62816 for (4,4,4), the largest of the 3-splits of Lemma L12 (1); 63456 for (8,2,2); 63136 for (6,4,2); 61600 for (7,5)), for case (c) (62976 for (6,4,2); 57600 for (7,5); 63776; 64096), case (a) at most 63328, 'only one of O(Y), O(Z) not empty' at most 61920 below j_X and 62240 at or above, both empty at most 58400")
print("ASSERTED: who has 64096 (%d evaluations have it): X is (4,4,4), O(Y) and O(Z) are not empty, j_X < j_Y, j_X < j_Z, and v_Y < j_Z or v_Z < j_Y" % n64096)
