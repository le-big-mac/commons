# Referee's evaluation of the three bounds of Lemma F86 with the numbers of the quoted lemmas,
# written from the statements (R1066's Lemmas L10, L622; R866's Lemma L8; T16's Lemma S8; Fact W8; Lemma K6).
# frame86o.py: THE SAME WITH THE TWO BRACKETS COUNTED ONCE when j_Y <= v_Z < j_X (my remark, the like of R1066 Remark F-prime)
# usage: frame86o.py NPRIME
# Without the text's reductions: O*(X) is put at the level mu >= j_X with the largest value (not at j_X),
# and for the kind Y1 one signing of O(Y) stands at m_Y and the seven others at the best level >= m_Y.
import sys
from itertools import product

NP = int(sys.argv[1])
SHARP = len(sys.argv) > 2 and sys.argv[2] == 'sharp'
NONE = 99
L = range(1, 8)

GEN = {'(9,1)': (0, 0, 0), '(8,2)': (16, 140, 156), '(6,4)': (12, 120, 132), '(5,5)': (32, 4, 64),
       '(8,1,1)': (26, 110, 0), '(7,2,1)': (0, 110, 0), '(6,3,1)': (24, 110, 0), '(5,4,1)': (20, 110, 0),
       '(5,3,2)': (28, 110, 32), '(4,4,2)': (32, 110, 72), '(4,3,3)': (36, 110, 24)}


def xconfigs():
    # yields (name, jX, alpha function, list of (number, mu or None for "any level >= jX"))
    yield ('(10)', NONE, (lambda v: 252 + NP), [], 'none')
    for name, (o, a2, mx) in GEN.items():
        for jX in L:
            def al(v, jX=jX, a2=a2, mx=mx):
                return 252 + NP if v < jX else (a2 if v == jX else mx)
            yield (name, jX, al, [(o, None)], 'jX=%d' % jX)
    for jX in L:
        for j3 in list(L) + [NONE]:
            if j3 <= jX:
                continue
            def al(v, jX=jX, j3=j3):
                return 252 + NP if v < jX else (56 if v == j3 else 0)
            yield ('(7,3)', jX, al, ([(36, j3)] if j3 != NONE else []), 'jX=%d j3=%d' % (jX, j3))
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
                os_ = [(30, jX)] + ([(8, v6)] if v6 != NONE else [])
                yield ('(6,2,2)', jX, al, os_, 'jX=%d j6=%d v6=%d' % (jX, j6, v6))


def yconfigs():
    # yields (kind, jY, list of levels of O(Y) as (count, level or 'best>=m'), ZB function, wY, description)
    for jY in list(L) + [NONE]:
        yield ('Y0', jY, None, None, (lambda w: 70), (0 if jY == NONE else 40), 'jY=%d' % jY)
    for jY in L:
        for mY in L:
            if mY < jY:
                continue
            def zb(w, mY=mY):
                return 24 if w >= mY else 70
            yield ('Y1', jY, mY, 8, zb, 24, 'jY=%d mY=%d' % (jY, mY))
    for jY in L:
        for b in L:
            if b <= jY:
                continue
            if SHARP:
                def zb(w, b=b, jY=jY):
                    return 16 if w >= b else (40 if w >= jY else 70)
            else:
                def zb(w, b=b):
                    return 24 if w >= b else 70
            yield ('Y2', jY, b, 4, zb, 40, 'jY=%d b=%d' % (jY, b))


best = {}
allv = []
ncfg = 0
for (xn, jX, al, os_, xd) in xconfigs():
    for (yk, jY, mY, nO, zb, wY, yd) in yconfigs():
        for vZ in list(L) + [NONE]:
            ncfg += 1
            oz = vZ != NONE

            def zeta(w):
                return 8 if (oz and w >= vZ) else 20

            def c(v):
                return al(v) * (zeta(v) + (2 if (oz and v == vZ) else 0))
            # T_A
            if yk == 'Y0':
                TA = 0
            elif yk == 'Y1':
                TA = c(mY) + (nO - 1) * max(c(v) for v in range(mY, 8))
            else:
                TA = nO * c(mY)
            # T_B
            TB = 2 * al(vZ) * zb(vZ) if oz else 0
            # T_C
            TC1 = 0
            for (num, mu) in os_:
                if mu is None:
                    TC1 += num * max(zb(w) * zeta(w) for w in range(jX, 8))
                else:
                    TC1 += num * zb(mu) * zeta(mu)
            t2 = NP * 8 * zb(vZ) if (oz and vZ < jX) else 0
            t3 = NP * 20 * wY if (jY != NONE and jY < jX) else 0
            if oz and jY != NONE and jY <= vZ < jX:
                t2 = 0      # the two brackets counted once: kappa is one of the w_Y signings in both cases
            tot = TA + TB + TC1 + t2 + t3
            key = (xn, yk)
            rec = (tot, xd, yd, 'vZ=%d' % vZ, TA, TB, TC1, t2, t3)
            if key not in best or tot > best[key][0]:
                best[key] = rec
            allv.append((tot, xn, yk, xd, yd, 'vZ=%d' % vZ, TA, TB, TC1, t2, t3))

print("n' = %d%s: %d configurations (levels 1..7, 99 = no such level)" % (NP, ' (sharp ZB for Y2)' if SHARP else '', ncfg))
for key in sorted(best, key=lambda k: -best[k][0])[:12]:
    print(' ', key, best[key])
for key in sorted(best):
    print('PAIR %s %s %d' % (key[0], key[1], best[key][0]))
bykind = {}
for key, rec in best.items():
    bykind[key[1]] = max(bykind.get(key[1], 0), rec[0])
print('largest by the kind of Y:', bykind)
byx = {}
for key, rec in best.items():
    byx[key[0]] = max(byx.get(key[0], 0), rec[0])
print('largest by the 3-split of X:', sorted(byx.items(), key=lambda t: -t[1]))
allv.sort(reverse=True)
seen = []
for r in allv:
    if r[0] not in seen:
        seen.append(r[0])
        print('value', r)
    if len(seen) >= 6:
        break
print('LARGEST VALUE:', allv[0][0])
