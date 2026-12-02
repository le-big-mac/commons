# Referee's own evaluation of the three bounds of Lemma F12 with the numbers of Lemma L12,
# written from the two statements (not from the author's iii1266.py).
# For each 3-split of X, each choice "O(Y), O(Z) empty or not", each weak order of the levels,
# and n' in {0, 8}: the largest value of bound(T_A) + bound(T_B) + bound(T_C).
import itertools, sys

TAB = {  # (o*, a_II, m_X) of Lemma L12 (1)
 (11,1):(0,0,0), (10,2):(84,508,508), (9,3):(126,0,192), (8,4):(48,420,468), (7,5):(144,16,224), (6,6):(84,400,484),
 (10,1,1):(92,508,0), (9,2,1):(0,508,0), (8,3,1):(78,508,0), (8,2,2):(146,508,312), (7,4,1):(70,508,0),
 (7,3,2):(98,508,112), (6,5,1):(80,508,0), (6,4,2):(144,508,264), (6,3,3):(126,508,88), (5,5,2):(96,508,128),
 (5,4,3):(140,508,96), (4,4,4):(130,508,216)}
INF = 99
L = int(sys.argv[1]) if len(sys.argv) > 1 else 7   # number of level values
LV = list(range(1, L + 1))

def frame(alpha, mus, npr, jX, OY, jY, vY, OZ, jZ, vZ):
    """alpha: function v -> bound of alpha(v); mus: list of (count, level) for O*(X).
    returns the sum of the three bounds of Lemma F12"""
    def qbY(v): return 8 if (OY and v >= jY) else 20
    def qbZ(v): return 8 if (OZ and v >= jZ) else 20
    tot = 0
    if OY:
        tot += 2 * alpha(vY) * (qbZ(vY) + (2 if (OZ and vY == vZ) else 0))
    if OZ:
        tot += 2 * alpha(vZ) * qbY(vZ)
    for c, mu in mus:
        tot += c * qbY(mu) * qbZ(mu)
    if OY and vY < jX:
        tot += npr * 8 * qbZ(vY)
    if OZ and vZ < jX:
        tot += npr * 8 * qbY(vZ)
    return tot

def yz_choices():
    # (OY, jY, vY, OZ, jZ, vZ); for O empty only j matters for nothing (qb = 20), so one dummy choice
    ys = [(False, INF, INF)] + [(True, j, v) for j in LV for v in LV if j <= v]
    return [(a + b) for a in ys for b in ys]

YZ = [(oy, jy, vy, oz, jz, vz) for (oy, jy, vy) in ([(False, INF, INF)] + [(True, j, v) for j in LV for v in LV if j <= v])
      for (oz, jz, vz) in ([(False, INF, INF)] + [(True, j, v) for j in LV for v in LV if j <= v])]

def profiles(split, npr):
    """generator of (jX, alpha function, mus) allowed by Lemma L12 for this split (the extreme ones)"""
    if split in ((12,),):
        yield (INF, (lambda v: 924 + npr), [])
        return
    o, aII, mX = TAB[split]
    for jX in LV:
        def base(v, jX=jX, aII=aII, mX=mX):
            if v < jX: return 924 + npr
            if v == jX: return aII
            return mX
        if split == (8, 2, 2):
            # O(X_8) empty: all of O* at j_X, at most 114 (and at most o*); alpha above j_X at most 280
            def al0(v, jX=jX, base=base):
                return min(base(v), 280) if v > jX else base(v)
            yield (jX, al0, [(114, jX)])
            # O(X_8) not empty: one or two levels a1 < a2 above jX, c1 + c2 <= 8, c1 >= 1
            for a1 in LV:
                if a1 <= jX: continue
                for a2 in [None] + [a for a in LV if a > a1]:
                    for c1 in range(1, 9):
                        c2s = [0] if a2 is None else range(1, 9 - c1)
                        for c2 in c2s:
                            def al(v, jX=jX, a1=a1, a2=a2, c1=c1, c2=c2, base=base):
                                if v <= jX: return base(v)
                                if v < a1: return min(base(v), 280)
                                c = c1 if v == a1 else (c2 if (a2 is not None and v == a2) else 0)
                                return min(base(v), 4 * (24 + c))
                            mus = [(114, jX), (4 * c1, a1)]
                            if a2 is not None: mus.append((4 * c2, a2))
                            yield (jX, al, mus)
        elif split == (6, 4, 2):
            def al0(v, jX=jX, base=base):
                return min(base(v), 240) if v > jX else base(v)
            yield (jX, al0, [(120, jX)])
            for j6 in LV:
                if j6 <= jX: continue
                for v6 in LV:
                    if v6 < j6: continue
                    def al(v, jX=jX, j6=j6, v6=v6, base=base):
                        if v <= jX: return base(v)
                        b = min(base(v), 240)
                        if v >= j6: b = min(b, 96 + (24 if v == v6 else 0))
                        return b
                    yield (jX, al, [(120, jX), (24, v6)])
        elif split == (7, 5):
            # no kind (S): alpha above <= 56; at most 16 at j_X, at most 56 above (put at the least level above, or at j_X as an upper bound)
            def al0(v, jX=jX, base=base):
                return min(base(v), 56) if v > jX else base(v)
            for m1 in [jX] + [v for v in LV if v > jX]:   # level of the "above" signings; jX stands for an upper bound
                yield (jX, al0, [(16, jX), (56, m1)])
            for l in LV:
                if l <= jX: continue
                def al(v, jX=jX, l=l, base=base):
                    if v <= jX: return base(v)
                    if v < l: return min(base(v), 56)
                    if v == l: return min(base(v), 168)
                    return 0
                for c in (0, 56):
                    for m1 in [jX] + [v for v in LV if jX < v < l]:
                        yield (jX, al, [(16, jX), (c, m1), (128 - c, l)])
        else:
            yield (jX, base, [(o, jX)])

def best(split, npr, strict75=False):
    bestv, bestc = -1, None
    for (jX, al, mus) in profiles(split, npr):
        if strict75 and split == (7, 5):
            # only profiles in which the signings between are at a true level between
            if any(c > 0 and mu == jX and k > 0 for k, (c, mu) in enumerate(mus)):
                continue
        for (oy, jy, vy, oz, jz, vz) in YZ:
            val = frame(al, mus, npr, jX, oy, jy, vy, oz, jz, vz)
            if val > bestv:
                bestv, bestc = val, (jX, mus, oy, jy, vy, oz, jz, vz)
    return bestv, bestc

SPL = [(12,), (11,1), (10,2), (9,3), (8,4), (7,5), (6,6), (10,1,1), (9,2,1), (8,3,1), (8,2,2), (7,4,1), (7,3,2), (6,5,1),
       (6,4,2), (6,3,3), (5,5,2), (5,4,3), (4,4,4)]
AUTH = {(12,):(51744,53984),(11,1):(51744,53984),(10,2):(62048,62048),(9,3):(61152,62048),(8,4):(54816,57056),(7,5):(60960,63200),
 (6,6):(60704,60704),(10,1,1):(57632,59872),(9,2,1):(51744,53984),(8,3,1):(56736,58976),(8,2,2):(63776,63776),(7,4,1):(56224,58464),
 (7,3,2):(58016,60256),(6,5,1):(56864,59104),(6,4,2):(62976,63200),(6,3,3):(59808,62048),(5,5,2):(57888,60128),(5,4,3):(61376,62944),
 (4,4,4):(64096,64096)}
print("levels 1..%d" % L)
diff = 0
allmax = {}
for s in SPL:
    r0, c0 = best(s, 0)
    r8, c8 = best(s, 8)
    allmax[s] = max(r0, r8)
    flag = "" if (r0, r8) == AUTH[s] else "   DIFFERS from the text's list %s" % (AUTH[s],)
    if flag: diff += 1
    print("%-10s n'=0: %6d   n'=8: %6d%s" % (s, r0, r8, flag))
    print("      where (n'=0): jX=%s mus=%s OY=%s jY=%s vY=%s OZ=%s jZ=%s vZ=%s" % c0)
    print("      where (n'=8): jX=%s mus=%s OY=%s jY=%s vY=%s OZ=%s jZ=%s vZ=%s" % c8)
top = max(allmax.values())
print("largest over all: %d, at %s" % (top, [s for s in SPL if allmax[s] == top]))
print("largest over the splits other than (4,4,4): %d, at %s" % (max(v for s, v in allmax.items() if s != (4,4,4)),
      [s for s in SPL if s != (4,4,4) and allmax[s] == max(v for t, v in allmax.items() if t != (4,4,4))]))
print("lines that differ from the text's list: %d" % diff)
# (7,5) with the signings "between" at a true level between j_X and l
r0, c0 = best((7,5), 0, True); r8, c8 = best((7,5), 8, True)
print("(7,5) with the 'between' signings at a true level between: n'=0: %d, n'=8: %d" % (r0, r8))
# by case, for n' = 8: (none) O(Y), O(Z) empty; (one) only one not empty; (a) both levels below j_X; (b) one below, one not; (c) both at or above j_X
def case_of(jX, oy, vy, oz, vz):
    if not oy and not oz: return "none"
    if oy != oz:
        v = vy if oy else vz
        return "one,below" if v < jX else "one,at/above"
    lo, hi = min(vy, vz), max(vy, vz)
    if hi < jX: return "a"
    if lo < jX: return "b"
    return "c"
print("by case (n' = 8), the refined profile; and with the plain profile of Lemma L12 (1) alone for (8,2,2), (6,4,2), (7,5):")
for s in SPL:
    bycase = {}
    for (jX, al, mus) in profiles(s, 8):
        for (oy, jy, vy, oz, jz, vz) in YZ:
            val = frame(al, mus, 8, jX, oy, jy, vy, oz, jz, vz)
            c = case_of(jX, oy, vy, oz, vz)
            if val > bycase.get(c, -1): bycase[c] = val
    line = "   %-10s %s" % (s, ", ".join("%s: %d" % kv for kv in sorted(bycase.items())))
    if s in ((8,2,2), (6,4,2), (7,5)):
        o, aII, mX = TAB[s]
        plain = {}
        for jX in LV:
            def base(v, jX=jX, aII=aII, mX=mX):
                if v < jX: return 932
                if v == jX: return aII
                return mX
            for (oy, jy, vy, oz, jz, vz) in YZ:
                val = frame(base, [(o, jX)], 8, jX, oy, jy, vy, oz, jz, vz)
                c = case_of(jX, oy, vy, oz, vz)
                if val > plain.get(c, -1): plain[c] = val
        line += "\n   %-10s PLAIN: %s" % ("", ", ".join("%s: %d" % kv for kv in sorted(plain.items())))
    print(line)
# who has 64096: all orders for (4,4,4)
tops = set()
for (jX, al, mus) in profiles((4,4,4), 8):
    for (oy, jy, vy, oz, jz, vz) in YZ:
        if frame(al, mus, 8, jX, oy, jy, vy, oz, jz, vz) == 64096:
            rel = (oy, oz, jX < jy, jX < jz, jy <= vy, (vy < jz), (vz < jy), vy == vz)
            tops.add(rel)
print("(4,4,4) at 64096: the orders, as (O(Y) not empty, O(Z) not empty, j_X < j_Y, j_X < j_Z, j_Y <= v_Y, v_Y < j_Z, v_Z < j_Y, v_Y = v_Z): %s" % sorted(tops))
# every n' from 0 to 8, largest
for s in (SPL if L <= 4 else []):
    vals = [best(s, k)[0] for k in range(9)]
    assert vals == sorted(vals), (s, vals)
print("for every split the value does not fall as n' goes from 0 to 8: checked" if L <= 4 else "(n' from 0 to 8 step by step: only run with at most 4 levels)")
