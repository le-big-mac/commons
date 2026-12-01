# Referee's own evaluation of the bound of Lemma F with the numbers of Lemmas L10 and L622,
# written from the statements (not from iiibound.py).  usage: eval_frame.py [sharp]
# sharp: the last term of T_C as in Remark F' (when both O(Y), O(Z) are not empty: only the term of the lower of v_Y, v_Z).
import sys, itertools
SHARP = len(sys.argv) > 1 and sys.argv[1] == 'sharp'
L10 = {(9, 1): (0, 0, 0), (8, 2): (16, 140, 156), (7, 3): (36, 0, 56), (6, 4): (12, 120, 132), (5, 5): (32, 4, 64),
       (8, 1, 1): (26, 110, 0), (7, 2, 1): (0, 110, 0), (6, 3, 1): (24, 110, 0), (5, 4, 1): (20, 110, 0),
       (6, 2, 2): (38, 110, 88), (5, 3, 2): (28, 110, 32), (4, 4, 2): (32, 110, 72), (4, 3, 3): (36, 110, 24)}
G = 7  # levels 1..G
for _a in sys.argv[1:]:
    if _a.isdigit():
        G = int(_a)   # fewer levels: a modulus with only G levels of 3 above the first split

def qb(O, jK, v):
    return 8 if (O and v >= jK) else 20

def frame(alpha, ost, npr, jX, OY, jY, vY, OZ, jZ, vZ):
    # alpha: function of a level; ost: list of (number, mu); jX None if X has no split level
    A = 2 * alpha(vY) * (qb(OZ, jZ, vY) + (2 if (OZ and vY == vZ) else 0)) if OY else 0
    B = 2 * alpha(vZ) * qb(OY, jY, vZ) if OZ else 0
    C = sum(c * qb(OY, jY, mu) * qb(OZ, jZ, mu) for c, mu in ost)
    tY = 8 * qb(OZ, jZ, vY) if (OY and (jX is None or vY < jX)) else 0
    tZ = 8 * qb(OY, jY, vZ) if (OZ and (jX is None or vZ < jX)) else 0
    if SHARP and OY and OZ:
        if vY < vZ:
            last = tY
        elif vZ < vY:
            last = tZ
        else:
            last = min(tY, tZ)
    else:
        last = tY + tZ
    return A + B + C + npr * last

def yz_configs():
    # (OY, jY, vY, OZ, jZ, vZ); levels irrelevant when O is empty (qb = 20): one dummy
    out = []
    ys = [(False, 1, 1)] + [(True, j, v) for j in range(1, G + 1) for v in range(j, G + 1)]
    for y in ys:
        for z in ys:
            out.append(y + z)
    return out

YZ = yz_configs()
best = {}
arg = {}
viol = []

def note(split, npr, val, cfg, both_below, one_below, bothO):
    k = (split, npr)
    if val > best.get(k, -1):
        best[k] = val
        arg[k] = cfg
    lim_claim = 16992
    if val > lim_claim:
        if SHARP:
            ok = split == (6, 2, 2) and npr > 0 and one_below and not both_below
        else:
            ok = split == (6, 2, 2) and npr > 0 and bothO and (one_below or both_below)
        if not ok:
            viol.append((split, npr, val, cfg))
    if SHARP and both_below and bothO and val > 16976:
        viol.append(('both below > 16976', split, npr, val, cfg))

for npr in (0, 2):
    # no split level
    for (OY, jY, vY, OZ, jZ, vZ) in YZ:
        val = frame(lambda v: 252 + npr, [], npr, None, OY, jY, vY, OZ, jZ, vZ)
        note((10,), npr, val, (OY, jY, vY, OZ, jZ, vZ), OY and OZ, OY != OZ, OY and OZ)
    for split, (o, aII, mX) in L10.items():
        for jX in range(1, G + 1):
            for (OY, jY, vY, OZ, jZ, vZ) in YZ:
                bY = OY and vY < jX
                bZ = OZ and vZ < jX
                both_below = bY and bZ
                one_below = bY != bZ
                bothO = OY and OZ
                if split == (6, 2, 2):
                    for O6 in (False, True):
                        for j6 in range(jX + 1, G + 2):      # G+1: the class of six has no split level inside the grid
                            v6s = range(j6, G + 1) if (O6 and j6 <= G) else [None]
                            if O6 and j6 > G:
                                continue
                            for v6 in v6s:
                                def alpha(v):
                                    if v < jX:
                                        return 252 + npr
                                    if v == jX:
                                        return 110
                                    if v < j6:
                                        return 80
                                    if O6:
                                        return 40 if v == v6 else 32
                                    return 48
                                ost = [(30, jX)] + ([(8, v6)] if O6 else [])
                                val = frame(alpha, ost, npr, jX, OY, jY, vY, OZ, jZ, vZ)
                                note(split, npr, val, (jX, OY, jY, vY, OZ, jZ, vZ, O6, j6, v6), both_below, one_below, bothO)
                elif split == (7, 3):
                    for j3 in range(jX + 1, G + 1):
                        def alpha(v):
                            if v < jX:
                                return 252 + npr
                            return 56 if v == j3 else 0
                        val = frame(alpha, [(o, j3)], npr, jX, OY, jY, vY, OZ, jZ, vZ)
                        note(split, npr, val, (jX, OY, jY, vY, OZ, jZ, vZ, j3), both_below, one_below, bothO)
                else:
                    def alpha(v):
                        if v < jX:
                            return 252 + npr
                        return aII if v == jX else mX
                    for mu in range(jX, G + 1):
                        val = frame(alpha, [(o, mu)], npr, jX, OY, jY, vY, OZ, jZ, vZ)
                        note(split, npr, val, (jX, OY, jY, vY, OZ, jZ, vZ, mu), both_below, one_below, bothO)

text = {(10,): (14112, 14672), (9, 1): (14112, 14672), (8, 2): (15136, 15696), (7, 3): (16416, 16976), (6, 4): (14880, 15440),
        (5, 5): (16384, 16720), (8, 1, 1): (15776, 16336), (7, 2, 1): (14112, 14672), (6, 3, 1): (15648, 16208),
        (5, 4, 1): (15392, 15952), (6, 2, 2): (16992, 17104), (5, 3, 2): (15904, 16464), (4, 4, 2): (16832, 16832),
        (4, 3, 3): (16416, 16976)}
print('SHARP' if SHARP else 'Lemma F as stated', '; levels 1..%d' % G)
for split in [(10,)] + list(L10):
    a, b = best[(split, 0)], max(best[(split, 0)], best[(split, 2)])
    line = '%-10s N\' empty: %5d   |N\'| = 2: %5d' % (split, a, b)
    if not SHARP:
        line += '   text: %5d / %5d   %s' % (text[split] + ('SAME' if (a, b) == text[split] else 'DIFFERENT',))
    print(line, '  argmax(n\'=0):', arg[(split, 0)], ' argmax(n\'=2):', arg[(split, 2)])
print('largest with N\' empty:', max(best[k] for k in best if k[1] == 0), '; largest in all:', max(best.values()))
print('largest over the 3-splits other than (6,2,2):', max(best[k] for k in best if k[0] != (6, 2, 2)))
print('violations of the "only if" clauses:', len(viol), viol[:5])
