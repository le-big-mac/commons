"""R1266: the evaluation in the proof of Lemma III1266, by brute force over the orders of the levels.
The frame (Lemma F12, proved in the text; R1066's Lemma F with twelve for ten), with qb_K(v) = 8 if O(K) is not empty
and v >= j_K, else 20 (K = Y, Z):
  |T_A| <= 2 alpha(v_Y) (qb_Z(v_Y) + 2 [O(Z) not empty and v_Y = v_Z])       if O(Y) is not empty,
  |T_B| <= 2 alpha(v_Z) qb_Y(v_Z)                                            if O(Z) is not empty,
  |T_C| <= sum over eta in O*(X) of qb_Y(mu(eta)) qb_Z(mu(eta))
           + n' (8 qb_Z(v_Y) [O(Y) not empty, v_Y < j_X] + 8 qb_Y(v_Z) [O(Z) not empty, v_Z < j_X]),
  alpha(v) <= 924 + n' for v < j_X.
The profile of X by its 3-split is Lemma L12 of the text.  Levels are taken in 1..L (L = 7: all orders of the at most
seven levels j_X, j', a_1, a_2, (j_Y <= v_Y), (j_Z <= v_Z) that a bound depends on occur, ties included).
Prints the largest value for each 3-split with |N'(X)| = 0 and = 8, the case (a/b/c) in which it occurs, and ASSERTS:
at most 64096 always; 64096 only for (4,4,4); every other 3-split at most 63776."""
import itertools, sys, os
L = int(os.environ.get("R1266_L", "7"))
INF = 99
NPR = (0, 8)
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
    case = 'a' if (ey and ez) else ('b' if (ey or ez) else 'c')
    return t, case
# crude profiles: (o_II + o_III, a_II, m_X)
CRUDE = {(11, 1): (0, 0, 0), (9, 3): (126, 0, 192), (8, 4): (48, 420, 468), (6, 6): (84, 400, 484), (10, 2): (84, 508, 508),
         (10, 1, 1): (92, 508, 0), (9, 2, 1): (0, 508, 0), (8, 3, 1): (78, 508, 0), (7, 4, 1): (70, 508, 0), (6, 5, 1): (80, 508, 0),
         (7, 3, 2): (98, 508, 112), (6, 3, 3): (126, 508, 88), (5, 5, 2): (96, 508, 128), (5, 4, 3): (140, 508, 96), (4, 4, 4): (130, 508, 216)}
ORDER = [(12,), (11, 1), (10, 2), (9, 3), (8, 4), (7, 5), (6, 6), (10, 1, 1), (9, 2, 1), (8, 3, 1), (8, 2, 2), (7, 4, 1), (7, 3, 2),
         (6, 5, 1), (6, 4, 2), (6, 3, 3), (5, 5, 2), (5, 4, 3), (4, 4, 4)]
assert len(ORDER) == 19 and all(sum(s) == 12 for s in ORDER)
res = {}
def run(sp, npr, gen):
    best = (-1, None)
    for jX, al, ostar in gen:
        for Y in SIX:
            for Z in SIX:
                t, case = total(npr, jX, al, ostar, Y, Z)
                if t > best[0]: best = (t, case)
    res[(sp, npr)] = best
def gen_crude(sp, npr):
    o, aII, mX = CRUDE[sp]
    for jX in range(1, L + 1):
        al = lambda v, jX=jX: (924 + npr) if v < jX else (aII if v == jX else mX)
        yield jX, al, [(jX, o)]          # all of O*(X) at the level j_X: the largest value of the sum (qb does not grow with the level)
def gen_12(npr):
    yield INF, (lambda v: 924 + npr), []
def gen_822(npr):
    for jX in range(1, L + 1):
        # O(X_8) empty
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
                    ostar = [(jX, 114), (a1, 4 * c1)] + ([(a2, 4 * c2)] if a2 is not None else [])
                    yield jX, al, ostar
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
            # at most 128 in all above j_X (T12's row (7,5)); at most 56 of them below the level l5; the sum is linear in the number below
            for ca in (0, 56): yield jX, al, [(jX, 16 + ca), (l5, 128 - ca)]
for sp in ORDER:
    for npr in NPR:
        if sp == (12,): run(sp, npr, gen_12(npr))
        elif sp == (8, 2, 2): run(sp, npr, gen_822(npr))
        elif sp == (6, 4, 2): run(sp, npr, gen_642(npr))
        elif sp == (7, 5): run(sp, npr, gen_75(npr))
        else: run(sp, npr, gen_crude(sp, npr))
for sp in ORDER:
    print("3-split %-10s: at most %5d (case %s) if N'(X) is empty, %5d (case %s) if |N'(X)| = 8" % (sp, res[(sp, 0)][0], res[(sp, 0)][1], res[(sp, 8)][0], res[(sp, 8)][1]))
top = max(v[0] for v in res.values())
print("largest value: %d; levels 1..%d" % (top, L))
if L == 7:
    assert top == 64096
    assert res[((4, 4, 4), 0)][0] == 64096 and res[((4, 4, 4), 8)][0] == 64096
    oth = max(v[0] for (sp, npr), v in res.items() if sp != (4, 4, 4))
    assert oth == 63776, oth
    print("ASSERTED: at most 64096 for every 3-split; 64096 only for (4,4,4); every other 3-split at most 63776")
