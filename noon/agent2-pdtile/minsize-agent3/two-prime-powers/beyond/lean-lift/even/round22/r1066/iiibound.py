"""R1066: the evaluation in the proof of Lemma III1066, by brute force over the orders of the levels.
The frame (proved in the text): with qb_K(v) = 8 if O(K) is not empty and v >= j_K, else 20  (K = Y, Z),
  |T_A| <= 2 alpha(v_Y) (qb_Z(v_Y) + 2 [O(Z) not empty and v_Y = v_Z])       if O(Y) is not empty,
  |T_B| <= 2 alpha(v_Z) qb_Y(v_Z)                                            if O(Z) is not empty,
  |T_C| <= sum over eta in O*(X) of qb_Y(mu(eta)) qb_Z(mu(eta))
           + n' (8 qb_Z(v_Y) [O(Y) not empty, v_Y < j_X] + 8 qb_Y(v_Z) [O(Z) not empty, v_Z < j_X]),
  alpha(v) <= 252 + n' for v < j_X.
The profile of X by its 3-split: (o*, a_II, m_X) = bounds for |O*(X)|, alpha(j_X), alpha(v) for v > j_X; for (7,3) one
level j_3 > j_X carries everything; for (6,2,2) Lemma L622.  Levels are taken in 1..L; all orders occur for L = 7.
Prints the largest value for each 3-split, with N'(X) empty and with |N'(X)| = 2, and ASSERTS: at most 16992 if N'(X)
is empty; at most 17104 always; more than 16992 only for (6,2,2) with N'(X) not empty, and only if v_Y or v_Z is below j_X
(asserted inside total()); the hand numbers of the text."""
import itertools, sys
E1 = len(sys.argv) > 1 and sys.argv[1] == 'e1'      # Lemma III1066+ (the first referee's E1): with exactly one of v_Y, v_Z below j_X a signing of N'(X) has at most 2 partners kappa
SHARP = E1 or len(sys.argv) > 1 and sys.argv[1] == 'sharp'      # Remark F': when v_Y and v_Z are both below j_X the last term of T_C is counted once, for the lower of the two levels
import os
L = int(os.environ.get("R1066_L", "7"))      # after the reports: fewer levels of 3, for Remark E3 (the first referee's E3); then the four last assertions are skipped
INF = 99
PROF = {(10,): (0, 0, 0), (9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 0, 56), (6, 4): (12, 120, 132), (5, 5): (32, 4, 64),
        (8, 1, 1): (26, 110, 0), (7, 2, 1): (0, 110, 0), (6, 3, 1): (24, 110, 0), (5, 4, 1): (20, 110, 0), (6, 2, 2): (38, 110, 88),
        (5, 3, 2): (28, 110, 32), (4, 4, 2): (32, 110, 72), (4, 3, 3): (36, 110, 24)}
def six_options():
    """(hasO, j, v) for a class of six: O empty (j irrelevant for qb), or O not empty with j <= v"""
    out = [(False, INF, INF)]
    for j in range(1, L + 1):
        for v in range(j, L + 1): out.append((True, j, v))
    return out
SIX = six_options()
def total(npr, jX, alpha, ostar, Y, Z):
    """ostar: list of (mu, count); alpha: function of the level"""
    hY, jY, vY = Y; hZ, jZ, vZ = Z
    qb = lambda K, v: 8 if (K[0] and v >= K[1]) else 20
    t = 0
    if hY: t += 2 * alpha(vY) * (qb(Z, vY) + (2 if (hZ and vY == vZ) else 0))
    if hZ: t += 2 * alpha(vZ) * qb(Y, vZ)
    t += sum(c * qb(Y, mu) * qb(Z, mu) for mu, c in ostar)
    ey = hY and vY < jX; ez = hZ and vZ < jX
    if SHARP and ey and ez: t += npr * 8 * (qb(Z, vY) if vY <= vZ else qb(Y, vZ))
    else:
        if ey: t += npr * (2 if E1 else 8) * qb(Z, vY)
        if ez: t += npr * (2 if E1 else 8) * qb(Y, vZ)
    if E1 and (ey != ez): assert t <= 16832, (npr, jX, ostar, Y, Z, t)      # exactly one level below j_X
    if SHARP and ey and ez: assert t <= 16976, (npr, jX, ostar, Y, Z, t)      # both levels below j_X
    if not ((hY and vY < jX) or (hZ and vZ < jX)): assert t <= 16992, (npr, jX, ostar, Y, Z, t)      # more than 16992 needs a level v_Y or v_Z below j_X
    if not (hY and hZ): assert t <= 16992, (npr, jX, ostar, Y, Z, t)      # and both O(Y), O(Z) not empty
    return t
res = {}
for sp, (o, aII, mX) in PROF.items():
    for npr in (0, 2):
        best = 0
        if sp == (10,):
            al = lambda v: 252 + npr
            for Y in SIX:
                for Z in SIX: best = max(best, total(npr, INF, al, [], Y, Z))
        elif sp == (7, 3):
            for jX in range(1, L):
                for j3 in range(jX + 1, L + 1):
                    al = lambda v: (252 + npr) if v < jX else (56 if v == j3 else 0)
                    for Y in SIX:
                        for Z in SIX: best = max(best, total(npr, jX, al, [(j3, 36)], Y, Z))
        elif sp == (6, 2, 2):
            for jX in range(1, L):
                opts6 = [(False, j6, INF) for j6 in list(range(jX + 1, L + 1)) + [INF]] + [(True, j6, v6) for j6 in range(jX + 1, L + 1) for v6 in range(j6, L + 1)]
                for h6, j6, v6 in opts6:
                    def al(v, jX=jX, h6=h6, j6=j6, v6=v6):
                        if v < jX: return 252 + npr
                        if v == jX: return 110
                        if v < j6: return 80
                        if not h6: return 48
                        return 40 if v == v6 else 32
                    ostar = [(jX, 30)] + ([(v6, 8)] if h6 else [])
                    for Y in SIX:
                        for Z in SIX: best = max(best, total(npr, jX, al, ostar, Y, Z))
        else:
            for jX in range(1, L + 1):
                al = lambda v: (252 + npr) if v < jX else (aII if v == jX else mX)
                for mu in range(jX, L + 1):
                    for Y in SIX:
                        for Z in SIX: best = max(best, total(npr, jX, al, [(mu, o)], Y, Z))
        res[(sp, npr)] = best
for sp in PROF: print('3-split %-9s: at most %5d if N\'(X) is empty, %5d if |N\'(X)| = 2' % (sp, res[(sp, 0)], res[(sp, 2)]))
if L == 7: assert max(v for (sp, npr), v in res.items() if npr == 0) == 16992 and res[((6, 2, 2), 0)] == 16992
TOP = 16992 if E1 else (17072 if SHARP else 17104)
if L == 7: assert max(res.values()) == TOP and res[((6, 2, 2), 2)] == TOP
if L == 7: assert all(v <= 16992 for (sp, npr), v in res.items() if sp != (6, 2, 2))
if L == 7: assert res[((4, 4, 2), 0)] == 16832
if L < 7:
    print("WITH THE LEVELS 1..%d ONLY (mode %s): the largest value is %d if N'(X) is empty, %d in all" % (L, "e1" if E1 else "sharp" if SHARP else "plain", max(v for (sp, npr), v in res.items() if npr == 0), max(res.values())))
    raise SystemExit
if SHARP: print('WITH THE LAST TERM OF T_C AS IN REMARK F\':')
if E1: print('AND WITH 2 IN PLACE OF 8 IN THAT TERM WHEN EXACTLY ONE LEVEL IS BELOW j_X (Lemma III1066+; then at most 16832, asserted inside):')
print('ASSERTED: the largest value is 16992 if N\'(X) is empty ((6,2,2)); ' + str(TOP) + ' in all ((6,2,2) with |N\'(X)| = 2); every other 3-split at most 16992 (largest: %d); (4,4,2) with N\'(X) empty: 16832' % max(v for (sp, npr), v in res.items() if sp != (6, 2, 2)))
