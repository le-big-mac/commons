# referee: the list of case (C2b) recomputed from the definitions of the text; the sub-cases of (7,3) and (6,2,2) by enumeration of the levels.
import itertools
def parts(n, k):      # partitions of n into at most k parts
    out = []
    def rec(rem, mx, cur):
        if rem == 0: out.append(tuple(cur)); return
        if len(cur) == k: return
        for p in range(min(rem, mx), 0, -1): rec(rem - p, p, cur + [p])
    rec(n, n, []); return out
P10 = parts(10, 3); P6 = parts(6, 3)
print('3-splits of ten:', len(P10), P10); print('3-splits of six:', len(P6), P6)
BAD = {1: 0, 2: 2, 3: 2, 4: 6, 5: 8, 6: 22, 7: 28, 8: 78, 9: 96}          # beta(r) 2^r
O10 = {(10,):0,(9,1):0,(7,2,1):0,(8,2):16,(8,1,1):26,(7,3):36,(6,4):12,(6,3,1):24,(6,2,2):38,(5,5):32,(5,4,1):20,(5,3,2):28,(4,4,2):32,(4,3,3):36}
assert set(O10) == set(P10)
plain = {}
for sp in P10:
    if sp == (10,): continue
    m = 1
    for p in sp: m *= BAD[p]
    plain[sp] = (2 * m, 20 * O10[sp], 2 * m + 20 * O10[sp])
print('plain sums 2 m_X + 20 |O*(X)|:', sorted(plain.items(), key=lambda t: -t[1][2]))
# types of a class of six: name -> (|O|, |Z>=|, kind of level: 'j' v=j, '>' v>j, None no O)
T6 = {'(2,2,2)': (2, 8, 'j'), '(4,1,1)': (2, 0, 'j'), '(3,3)': (2, 2, '>'), '(4,2)': (0, 12, None), 'other split': (0, 0, None), '(6)': (0, 0, 'nosplit')}
L = range(1, 7); INF = 99
def levels6(kind):      # (j, v) pairs
    if kind == 'j': return [(j, j) for j in L]
    if kind == '>': return [(j, v) for j in L for v in L if v > j]
    if kind is None: return [(j, None) for j in L]
    return [(INF, None)]
best73 = 0
for ty, (oy, zy, ky) in T6.items():
    if oy == 0: continue
    for jy, vy in levels6(ky):
        for jx in L:
            if not vy > jx: continue
            for j3 in list(L) + [INF]:
                if j3 != INF and j3 <= jx: continue
                # all pairs have v = j3
                tb = 36 * (20 if (j3 == INF or j3 < jy) else zy) if j3 != INF else 0
                ta = 2 * 56 if vy == j3 else 0
                if j3 != INF and vy == j3: tb = 36 * zy
                best73 = max(best73, ta + tb)
print('(7,3): largest number over all level orders:', best73)
best = {}; arg = {}
for ty, (oy, zy, ky) in T6.items():
    if oy == 0: continue
    for jy, vy in levels6(ky):
        for jx in L:
            if not vy > jx: continue
            for t6, (o6, z6, k6) in T6.items():
                for j6, v6 in levels6(k6):
                    if j6 <= jx: continue
                    # type B
                    tb = 30 * (20 if jx < jy else zy)
                    if o6: tb += 2 * 4 * (zy if v6 >= jy else 20)
                    # type A, v = vy
                    if vy < j6: a6 = 20
                    else: a6 = z6 + (o6 if (o6 and vy == v6) else 0)
                    ta = oy * 4 * a6
                    tot = ta + tb
                    lv = sorted(set(x for x in (jx, jy, vy, j6, v6) if x not in (None, INF)))
                    key = len(lv)
                    if tot > best.get(key, 0): best[key] = tot; arg[key] = (ty, t6, dict(jx=jx, jy=jy, vy=vy, j6=j6, v6=v6), ta, tb)
                    if tot == 824: arg.setdefault('824', set()).add((ty, t6, tuple(sorted(set((a, b, (x > y) - (x < y)) for (a, x), (b, y) in itertools.combinations([('jx', jx), ('jy', jy), ('vy', vy), ('j6', j6 if j6 != INF else 50), ('v6', v6 if v6 else 60)], 2))))))
print('(6,2,2): largest number by the number of different levels among j_X, j_Y, v_Y, j_6, v_6:', best)
for k in sorted(k for k in arg if k != '824'): print('   ', k, 'levels:', arg[k])
print('(6,2,2): configurations with 824 (types of Y and of X_6):', sorted(set((a, b) for a, b, c in arg['824'])))
c2b = {sp: v[2] for sp, v in plain.items()}; c2b[(7,3)] = best73; c2b[(6,2,2)] = max(best.values())
print('case (C2b):', sorted(c2b.items(), key=lambda t: -t[1]))
TEXT = {(6,2,2):824,(4,4,2):784,(5,5):768,(4,3,3):768,(7,3):720,(8,2):632,(5,3,2):624,(8,1,1):520,(6,4):504,(6,3,1):480,(5,4,1):400,(9,1):0,(7,2,1):0}
print('equal to the list of the text:', c2b == TEXT)
print('(C2a): 2*254 + 8*40 =', 2 * 254 + 8 * 40, '; (4,1,1):', 2 * 254, '; (3,3):', 2 * 254 + 2 * 40, '; A+:', 2 * 254 + 8 * 38 + 2 * 2, '; (C1):', 20 * 38, '; 6*828 =', 6 * 828, '; 6*824 =', 6 * 824, '; 6*816 =', 6 * 816)
# Fact II10 by hand numbers
print('Fact II10, three classes:', dict(a811=2 * 13, a721=0, a631=2 * 4 * 3, a541=2 * 10 * 1, a622=20 * 2 * 2 + 2 * 15, a442=6 * 6 * 2 + 2 * 4 * 4, a532=2 * 5, a433=8 * 3))
