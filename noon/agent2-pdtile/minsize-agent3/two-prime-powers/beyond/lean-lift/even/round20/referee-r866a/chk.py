# chk.py -- the referee's assertions for Fact 3, Lemma L6, Lemma L8 (and the lines taken from K6 and S8), on one class.
import numpy as np
import exact3 as ex

FAIL = []          # (clause, K, n, detail)
MET = {}           # constant name -> largest value met


def met(name, val):
    if val > MET.get(name, -1):
        MET[name] = val


def need(cond, clause, K, n, detail=""):
    if not cond:
        FAIL.append((clause, list(K), n, detail))
        if len(FAIL) <= 20:
            print("FAIL", clause, list(K), n, detail, flush=True)
    return cond


def analyse(K, n):
    masks, sums, divs = ex.badmasks(K, n)
    kmax = ex.v3(n)
    vmask = np.zeros(len(masks), dtype=np.int64)
    for i, d in enumerate(divs):
        vmask |= ((masks >> i) & 1) << ex.v3(d)
    j, cls = ex.split3(K, n)
    O = [int(s) for s in np.nonzero((masks != 0) & (sums != 0))[0]]
    lev = {}
    for s in O:
        vm = int(vmask[s])
        lev[s] = (vm.bit_length() - 1) if (vm & (vm - 1)) == 0 else None
    zero = sums == 0
    z = [int((zero & (((vmask >> v) & 1) == 1)).sum()) for v in range(kmax + 1)]

    def zge(v0):
        return int((zero & ((vmask >> v0) != 0)).sum())
    return dict(j=j, cls=cls, split=tuple(len(c) for c in cls), O=O, lev=lev, z=z, zge=zge, vmask=vmask,
                sums=sums, masks=masks, kmax=kmax, nbad=int((masks != 0).sum()))


def check3(T, n):
    """Fact 3: a signing of three elements that is bad at d has v_3(d) = j_T; (8.3): three equal signs, N empty."""
    a = analyse(T, n)
    bad = np.nonzero(a['masks'] != 0)[0]
    met('three: bad signings', len(bad))
    for s in bad:
        vm = int(a['vmask'][s])
        need(a['j'] is not None and vm == (1 << a['j']), 'Fact 3: bad only at v = j_T', T, n, (int(s), vm, a['j']))
        need(abs(int(a['sums'][s])) == 3, '(8.3): three equal signs', T, n)
    return a


def check6(K, n, stats=None):
    a = analyse(K, n)
    j, sp, O = a['j'], a['split'], a['O']
    # --- Lemma K6 as it stands (Given) ---
    zj = a['zge'](j) if j is not None else 0
    if sp in ((6,), (5, 1), (3, 2, 1), (4, 2)):
        need(not O, 'K6: O empty for ' + str(sp), K, n)
    if sp in ((5, 1), (3, 2, 1)):
        need(zj == 0, 'K6: Z>= empty for ' + str(sp), K, n, zj)
    if sp == (4, 2):
        need(zj <= 12, 'K6: Z>= <= 12 for (4,2)', K, n, zj); met('K6 (4,2) Z>=', zj)
    if sp == (3, 3):
        need(zj <= 2, 'K6: Z>= <= 2 for (3,3)', K, n, zj); met('K6 (3,3) Z>=', zj)
    if sp == (4, 1, 1):
        need(zj == 0, 'K6: Z>= empty for (4,1,1)', K, n, zj)
    if sp == (2, 2, 2):
        need(zj <= 8, 'K6: Z>= <= 8 for (2,2,2)', K, n, zj); met('K6 (2,2,2) Z>=', zj)
    need(len(O) <= 2, 'K6/L6: |O| <= 2', K, n, len(O))
    a['b'] = None
    if not O:
        return a
    # --- Lemma L6 ---
    met('L6 |O|', len(O))
    need(sp in ((2, 2, 2), (4, 1, 1), (3, 3)), 'L6: O nonempty only for (2,2,2),(4,1,1),(3,3)', K, n, sp)
    levs = set(a['lev'].values())
    ok = need(None not in levs and len(levs) == 1, 'L6: one common level', K, n, levs)
    if ok:
        b = levs.pop()
        a['b'] = b
        need(b >= j, 'L6: b >= j_K', K, n, (b, j))
        if sp in ((2, 2, 2), (4, 1, 1)):
            need(b == j, 'L6: b = j_K for ' + str(sp), K, n, (b, j))
        if sp == (3, 3):
            jt = [ex.split3([K[i] for i in c], n)[0] for c in a['cls']]
            need(jt[0] == jt[1] == b and b > j, 'L6: (3,3): b = common split level of the threes, > j_K', K, n, (b, j, jt))
    need(zj <= 8, 'L6: at most 8 of sum 0 bad at v >= j_K', K, n, zj)
    met('L6 sum 0 at v >= j_K (O nonempty)', zj)
    below = max([a['z'][v] for v in range(0, j)], default=0)
    met('six: sum 0 bad at one v < j_K', below)
    return a


def check8(C, n, stats=None):
    a = analyse(C, n)
    j, sp, O = a['j'], a['split'], a['O']
    M = a['zge'](j) if j is not None else 0
    # --- Lemma S8 as it stands (Given) ---
    need(len(O) <= 8, 'S8: |O| <= 8', C, n, len(O))
    for s in O:
        vm = int(a['vmask'][s])
        need(j is not None and vm % (1 << j) == 0, 'S8: O bad only at d with 3^j | d', C, n, (s, vm, j))
    if sp in ((8,), (7, 1), (4, 4), (5, 2, 1)):
        need(not O, 'S8: O empty for ' + str(sp), C, n)
    if sp == (6, 2):
        need(len(O) <= 4 and M <= 40, 'S8 (6,2): |O| <= 4, M <= 40', C, n, (len(O), M)); met('S8 (6,2) M', M); met('S8 (6,2) |O|', len(O))
    if sp == (5, 3):
        need(M <= 6, 'S8 (5,3): M <= 6', C, n, M); met('S8 (5,3) M', M); met('S8 (5,3) |O|', len(O))
    if sp == (6, 1, 1):
        need(len(O) + M <= 8, 'S8 (6,1,1): |O| + M <= 8', C, n, (len(O), M)); met('S8 (6,1,1) |O|+M', len(O) + M)
        met('(6,1,1) |O|', len(O)); met('(6,1,1) M', M)
    if sp == (4, 3, 1):
        need(len(O) <= 6 and M == 0, 'S8 (4,3,1): |O| <= 6, M = 0', C, n, (len(O), M)); met('S8 (4,3,1) |O|', len(O))
    if sp == (4, 2, 2):
        need(M <= 24, 'S8 (4,2,2): M <= 24', C, n, M); met('S8 (4,2,2) M', M); met('(4,2,2) |O|', len(O))
    if sp == (3, 3, 2):
        need(len(O) <= 6 and M <= 4, 'S8 (3,3,2): |O| <= 6, M <= 4', C, n, (len(O), M)); met('S8 (3,3,2) |O|', len(O)); met('S8 (3,3,2) M', M)
    a['m'] = None
    if not O:
        return a
    # --- Lemma L8, general clauses ---
    met('L8 |O|', len(O))
    levs = list(a['lev'].values())
    ok = need(None not in levs, 'L8: every signing of O has ONE level', C, n, levs)
    if not ok:
        return a
    need(min(levs) >= j, 'L8: level >= j_C', C, n, (levs, j))
    m = min(levs)
    a['m'] = m
    zfrom = max(a['z'][m:])
    need(zfrom <= 24, 'L8: at most 24 of sum 0 at each v >= m_C', C, n, (a['z'], m))
    met('L8 sum 0 at one v >= m_C', zfrom)
    nlev = len(set(levs))
    met('L8 number of levels in one class', nlev)
    if nlev > 1:
        need(sp == (3, 3, 2), 'L8: two levels only for (3,3,2)', C, n, (sp, levs))
    # --- Lemma L8, by the 3-split ---
    need(sp in ((4, 2, 2), (6, 2), (5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2)), 'L8: the six 3-splits', C, n, sp)
    if sp == (4, 2, 2):
        need(set(levs) == {j}, 'L8 (4,2,2): all at j_C', C, n, (levs, j))
        need(M <= 24, 'L8 (4,2,2): at most 24', C, n, M)
    if sp == (6, 2):
        K6 = [C[i] for i in a['cls'][0]]
        a6 = check6(K6, n)
        b = a6['b']
        need(len(O) <= 4, 'L8 (6,2): |O| <= 4', C, n, len(O))
        need(b is not None and set(levs) == {b} and b > j, 'L8 (6,2): all at the level of O of the six, above j_C', C, n, (levs, b, j))
        if b is not None:
            zb = a['zge'](b)
            need(zb <= 16, 'L8 (6,2): at most 16 of sum 0 from the level of O on', C, n, zb)
            met('L8 (6,2) sum 0 at v >= b', zb)
            met('(6,2) sum 0 at one v with j_C <= v < b', max(a['z'][j:b], default=0))
            met('(6,2) sum 0 at some v with j_C <= v < b', int(((a['sums'] == 0) & (((a['vmask'] >> j) & ((1 << (b - j)) - 1)) != 0)).sum()) if b > j else 0)
    if sp == (5, 3):
        T = [C[i] for i in a['cls'][1]]
        jT = ex.split3(T, n)[0]
        need(set(levs) == {jT}, 'L8 (5,3): all at the split level of the three', C, n, (levs, jT))
        need(M <= 6, 'L8 (5,3): at most 6', C, n, M)
    if sp == (6, 1, 1):
        need(set(levs) == {j}, 'L8 (6,1,1): all at j_C', C, n, (levs, j))
        need(M <= 8, 'L8 (6,1,1): at most 8', C, n, M)
    if sp == (4, 3, 1):
        need(set(levs) == {j}, 'L8 (4,3,1): all at j_C', C, n, (levs, j))
        need(M == 0, 'L8 (4,3,1): 0', C, n, M)
    if sp == (3, 3, 2):
        jt = [ex.split3([C[i] for i in c], n)[0] for c in a['cls'][:2]]
        nj = sum(1 for l in levs if l == j)
        rest = [l for l in levs if l != j]
        need(nj <= 2, 'L8 (3,3,2): at most 2 at j_C', C, n, nj)
        need(len(rest) <= 4 and (not rest or (jt[0] == jt[1] and set(rest) == {jt[0]})),
             'L8 (3,3,2): at most 4 at the common split level of the threes', C, n, (levs, j, jt))
        need(M <= 4, 'L8 (3,3,2): at most 4 of sum 0', C, n, M)
        met('L8 (3,3,2) at j_C', nj); met('L8 (3,3,2) above', len(rest))
    return a
