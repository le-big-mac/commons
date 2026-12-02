# Evaluation of the frame of Lemma F86 (a class of ten X, of eight Y, of six Z) over all orders of the levels.
# Every number used is a number of Lemma L10 / L622 (R1066), of Lemma L8 (R866), of T16's Lemma S8 and Fact W8 (w_Y),
# of Lemma K6 / Fact K.  Asserts what Lemma III1086 says: 60176 for n' = 0, 61472 for n' = 2.
# usage: iiibound86.py NPRIME [full] [spread] [once]     (the flags are explained where they are read)
import itertools, sys
L = 7          # levels 1..L ; INF = L+1 stands for "no such level"
INF = L + 1
NP = int(sys.argv[1]) if len(sys.argv) > 1 else 2   # n' = |N'(X)|
FLAGS = sys.argv[2:]
FULL = 'full' in FLAGS        # (Y1): all j_Y <= m_Y <= a_Y, the eight signings of O(Y) on the one level a_Y, 24 for 70 from m_Y on
SPREAD = 'spread' in FLAGS    # (Y1): ONE signing of O(Y) on m_Y and seven on a_Y (all j_Y <= m_Y <= a_Y): signings on two levels
ONCE = 'once' in FLAGS        # clause (once) of Lemma F86 (referee r1086a's): if O(Z) is not empty and j_Y <= v_Z < j_X,
                              # the two brackets of T_C together read n' * 20 * w_Y
# (o*, a_II, m_X) of Lemma L10 by the 3-split of X
L10 = {'(9,1)': (0, 0, 0), '(8,2)': (16, 140, 156), '(6,4)': (12, 120, 132), '(5,5)': (32, 4, 64),
       '(8,1,1)': (26, 110, 0), '(7,2,1)': (0, 110, 0), '(6,3,1)': (24, 110, 0), '(5,4,1)': (20, 110, 0),
       '(5,3,2)': (28, 110, 32), '(4,4,2)': (32, 110, 72), '(4,3,3)': (36, 110, 24)}

def zetaY(v, kind, mY):
    # bound for the number of signings of Y of sum 0 bad at level v (also: bad at some level >= v)
    if kind == 'Y0': return 70
    return 70 if v < mY else 24
def zetaZ(v, vZ):
    return 20 if v < vZ else 8          # vZ = INF if O(Z) is empty

def evalX(xt, jX, j6, v6, o6):
    """alpha(v) as a function, and the list of (count, mu) of O*(X)."""
    if xt == '(10)':
        return (lambda v: 252 + NP), []
    if xt == '(7,3)':
        j3 = j6
        def al(v):
            if v < jX: return 252 + NP
            return 56 if v == j3 else 0
        return al, [(36, j3)]
    if xt == '(6,2,2)':
        def al(v):
            if v < jX: return 252 + NP
            if v == jX: return 110
            if v < j6: return 80
            if o6: return 40 if v == v6 else 32
            return 48
        ost = [(30, jX)] + ([(8, v6)] if o6 else [])
        return al, ost
    o, a2, m = L10[xt]
    def al(v):
        if v < jX: return 252 + NP
        return a2 if v == jX else m
    return al, [(o, jX)]

best = {}
top = []
ncfg = 0
lev = range(1, L + 1)
xtypes = ['(10)', '(7,3)', '(6,2,2)'] + list(L10)
for xt in xtypes:
    if xt == '(10)':
        xpars = [(INF, INF, INF, 0)]
    elif xt == '(7,3)':
        xpars = [(jX, j3, INF, 0) for jX in lev for j3 in lev if j3 > jX]
    elif xt == '(6,2,2)':
        xpars = [(jX, j6, v6, 1) for jX in lev for j6 in lev for v6 in lev if jX < j6 <= v6]
        xpars += [(jX, j6, INF, 0) for jX in lev for j6 in lev if jX < j6]
        xpars += [(jX, INF, INF, 0) for jX in lev]          # the class of six without a split level
    else:
        xpars = [(jX, INF, INF, 0) for jX in lev]
    for (jX, j6, v6, o6) in xpars:
        al, ost = evalX(xt, jX, j6, v6, o6)
        for ykind, oY, wY in (('Y0', 0, 40), ('Y1', 8, 24), ('Y2', 4, 40)):
            if ykind == 'Y0':
                ypars = [(jY, INF, INF) for jY in list(lev) + [INF]]
            elif ykind == 'Y1':
                if FULL or SPREAD: ypars = [(jY, mY, aY) for jY in lev for mY in lev for aY in lev if jY <= mY <= aY]
                else: ypars = [(jY, aY, aY) for jY in lev for aY in lev if jY <= aY]
            else:
                ypars = [(jY, aY, aY) for jY in lev for aY in lev if jY < aY]
            for (jY, mY, aY) in ypars:
                for vZ in list(lev) + [INF]:
                    ncfg += 1
                    oZ = 2 if vZ != INF else 0
                    cA = lambda v: al(v) * (zetaZ(v, vZ) + (2 if v == vZ else 0))
                    if oY and SPREAD and ykind == 'Y1': TA = cA(mY) + 7 * cA(aY)
                    else: TA = oY * cA(aY) if oY else 0
                    TB = 2 * al(vZ) * zetaY(vZ, ykind, mY) if oZ else 0
                    TC = sum(c * zetaY(mu, ykind, mY) * zetaZ(mu, vZ) for (c, mu) in ost)
                    t2 = NP * 8 * zetaY(vZ, ykind, mY) if (oZ and vZ < jX) else 0
                    t3 = NP * wY * 20 if jY < jX else 0
                    if ONCE and oZ and jY <= vZ < jX: t2 = 0
                    tot = TA + TB + TC + t2 + t3
                    key = (xt, ykind)
                    if tot > best.get(key, (-1,))[0]:
                        best[key] = (tot, dict(jX=jX, j6=j6, v6=v6, o6=o6, jY=jY, mY=mY, aY=aY, vZ=vZ, TA=TA, TB=TB, TC=TC, t2=t2, t3=t3))
                    top.append((tot, xt, ykind, jX, j6, v6, o6, jY, aY, vZ, TA, TB, TC, t2, t3))
print("n' = %d, levels 1..%d, %d configurations%s%s%s" % (NP, L, ncfg, " (Y1: all j_Y <= m_Y <= a_Y, the signings of O(Y) on a_Y: the second step of the reduction only)" if FULL else "",
      " (Y1: one signing of O(Y) on m_Y, seven on a_Y: signings on two levels)" if SPREAD else "", " (the two brackets counted once: clause (once))" if ONCE else ""))
for key in sorted(best, key=lambda k: -best[k][0]):
    print(key, best[key][0], best[key][1])
mx = max(b[0] for b in best.values())
top.sort(reverse=True)
seen = set(); k = 0
for t in top:
    if t[0] in seen: continue
    seen.add(t[0]); k += 1
    print("value", t)
    if k >= 12: break
print("largest value of the frame:", mx)
if NP == 0:
    assert mx == 60176, mx
    print("ASSERTED: with n' = 0 the largest value is 60176")
if NP == 2:
    want = 61376 if ONCE else 61472
    assert mx == want, mx
    print("ASSERTED: with n' = 2 the largest value is %d" % want)
