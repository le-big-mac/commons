# Referee's second evaluation of the frame of Lemma F86, with the numbers of T16's Lemma S8 and R866's Lemma L8
# BY THE 3-SPLIT of the class of eight (sharper than the three kinds of the text; used only to see where the
# frame can still exceed a given number).  usage: frame86s.py NPRIME THRESHOLD
#   (4,2,2): 8 signings of O at j_Y; at most 24 of sum 0 from j_Y on; w_Y <= 24
#   (5,3):   8 at j_T > j_Y; at most 6 of sum 0 from j_Y on; w_Y <= 6
#   (6,1,1): 8 at j_Y; none of sum 0 from j_Y on (R866's Remark L5)
#   (4,3,1): 6 at j_Y; none of sum 0 from j_Y on
#   (3,3,2): 2 at j_Y and 4 at j_T > j_Y; at most 4 of sum 0 from j_Y on
#   (6,2) with O: 4 at b > j_Y; at most 40 of sum 0 from j_Y on, 16 from b on
#   without O: (6,2): 40; (4,4): 36; (5,3): 6; (3,3,2): 4; others 0 of sum 0 from j_Y on  (taken together: 40)
import sys
NP = int(sys.argv[1])
TH = int(sys.argv[2])
NONE = 99
L = range(1, 8)
GEN = {'(9,1)': (0, 0, 0), '(8,2)': (16, 140, 156), '(6,4)': (12, 120, 132), '(5,5)': (32, 4, 64),
       '(8,1,1)': (26, 110, 0), '(7,2,1)': (0, 110, 0), '(6,3,1)': (24, 110, 0), '(5,4,1)': (20, 110, 0),
       '(5,3,2)': (28, 110, 32), '(4,4,2)': (32, 110, 72), '(4,3,3)': (36, 110, 24)}


def xconfigs():
    yield ('(10)', NONE, (lambda v: 252 + NP), [], (NONE, NONE, NONE))
    for name, (o, a2, mx) in GEN.items():
        for jX in L:
            def al(v, jX=jX, a2=a2, mx=mx):
                return 252 + NP if v < jX else (a2 if v == jX else mx)
            yield (name, jX, al, [(o, None)], (jX, NONE, NONE))
    for jX in L:
        for j3 in L:
            if j3 > jX:
                def al(v, jX=jX, j3=j3):
                    return 252 + NP if v < jX else (56 if v == j3 else 0)
                yield ('(7,3)', jX, al, [(36, j3)], (jX, j3, NONE))
    for jX in L:
        for j6 in list(L) + [NONE]:
            if j6 <= jX:
                continue
            for v6 in list(L) + [NONE]:
                if v6 != NONE and (j6 == NONE or v6 < j6):
                    continue
                def al(v, jX=jX, j6=j6, v6=v6):
                    if v < jX:
                        return 252 + NP
                    if v == jX:
                        return 110
                    if v < j6:
                        return 80
                    if v6 == NONE:
                        return 48
                    return 40 if v == v6 else 32
                yield ('(6,2,2)', jX, al, [(30, jX)] + ([(8, v6)] if v6 != NONE else []), (jX, j6, v6))


def yconfigs():
    # (name, jY, list of (number of O, level), ZB function, wY, raw levels)
    for jY in list(L) + [NONE]:
        yield ('no O', jY, [], (lambda w, jY=jY: 40 if w >= jY else 70), (0 if jY == NONE else 40), (jY, NONE))
    for jY in L:
        yield ('(4,2,2)', jY, [(8, jY)], (lambda w, jY=jY: 24 if w >= jY else 70), 24, (jY, NONE))
        yield ('(6,1,1)', jY, [(8, jY)], (lambda w, jY=jY: 0 if w >= jY else 70), 0, (jY, NONE))
        yield ('(4,3,1)', jY, [(6, jY)], (lambda w, jY=jY: 0 if w >= jY else 70), 0, (jY, NONE))
        for jT in L:
            if jT > jY:
                yield ('(5,3)', jY, [(8, jT)], (lambda w, jY=jY: 6 if w >= jY else 70), 6, (jY, jT))
                yield ('(3,3,2)', jY, [(2, jY), (4, jT)], (lambda w, jY=jY: 4 if w >= jY else 70), 4, (jY, jT))
                yield ('(6,2)', jY, [(4, jT)], (lambda w, jY=jY, jT=jT: 16 if w >= jT else (40 if w >= jY else 70)), 40, (jY, jT))


def ranks(levels):
    vals = sorted(set(l for l in levels if l != NONE))
    return tuple('-' if l == NONE else str(vals.index(l) + 1) for l in levels)


best = {}
over = {}
for (xn, jX, al, os_, xl) in xconfigs():
    for (yn, jY, oy, zb, wY, yl) in yconfigs():
        for vZ in list(L) + [NONE]:
            oz = vZ != NONE

            def zeta(w):
                return 8 if (oz and w >= vZ) else 20
            TA = sum(c * al(a) * (zeta(a) + (2 if (oz and a == vZ) else 0)) for (c, a) in oy)
            TB = 2 * al(vZ) * zb(vZ) if oz else 0
            TC1 = 0
            for (num, mu) in os_:
                if mu is None:
                    TC1 += num * max(zb(w) * zeta(w) for w in range(jX, 8))
                else:
                    TC1 += num * zb(mu) * zeta(mu)
            t2 = NP * 8 * zb(vZ) if (oz and vZ < jX) else 0
            t3 = NP * 20 * wY if (jY != NONE and jY < jX) else 0
            tot = TA + TB + TC1 + t2 + t3
            key = (xn, yn)
            if key not in best or tot > best[key]:
                best[key] = tot
            if tot > TH:
                pat = (xn, yn) + ranks(xl + yl + (vZ,))
                if pat not in over or tot > over[pat][0]:
                    over[pat] = (tot, TA, TB, TC1, t2, t3)
print("n' = %d, the numbers of the class of eight by its 3-split: largest value %d" % (NP, max(best.values())))
for key in sorted(best, key=lambda k: -best[k])[:10]:
    print('   ', key, best[key])
print('orders of the levels (ranks of j_X, j_6 or j_3, v_6, j_Y, j_T or b, v_Z; - = no such level) with a value above %d: %d' % (TH, len(over)))
for pat in sorted(over, key=lambda p: -over[p][0]):
    print('   ', pat, 'value, T_A, T_B, first term of T_C, the two brackets:', over[pat])
