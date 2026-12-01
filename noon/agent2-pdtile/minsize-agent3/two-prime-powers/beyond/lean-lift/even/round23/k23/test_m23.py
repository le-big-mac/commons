"""Role K23.  Test of the description of the bad signings in the setting M for twenty-three elements, of Lemma Z23,
Theorems 1 and 2 and Proposition T3: random multisets of twenty-three elements with the single structure at 3, 5 and 7
(at random levels), structures at 11, 13, 17, 19, 23 by the mode; the exact set of bad signings (lib23, by slices,
EVERY divisor of the modulus) against the set that the description predicts from the multiset (setm23.predict).
   usage: test_m23.py SEED SECONDS [top|special|xr|mid]
   mid: as top, but 13 never at its largest value ((v) holds mostly, (vi) fails): the middle case of Theorem 1
   xr: 13 with a class of ten or eleven elements and 11 full on that class with one single element of 13 (where a
       signing can need 13 and 11 together: Proposition X), everything else at random
   (no mode): random structures of zq23.structures at 11, 13, 17, 19; 23 live or not;
   top: the structures near the top, with random overlaps of the classes;
   special: what is new at twenty-three: two full groups of 11 at one level, a full group of 11 without a single
            element, 11 live on a piece of 13 with one more element (the two configurations of Proposition X and
            near misses of them).
(The plan of the test is that of K21's test_m21.py, read; the assertions are for twenty-three.)"""
import sys, time, random
from math import comb
import numpy as np
import lib23, setm23, zq23
from setm23 import PR, QS, shape, one_full
M = 23
def is_live(B, p, e):
    for g in lib23.classes(B, p ** (e - 1)).values():
        if len({B[t] % p ** e for t in g}) == p: return True
    return False
TOPV = {11: 3774, 13: 994, 17: 76, 19: 20, 23: 2}; SECV = {11: 3684, 13: 944, 17: 70, 19: 18}; LOOSE = {11: 3774, 13: 1020, 17: 76, 19: 20, 23: 2}
W1 = 938808; E357 = 3432; MAXC = 947100; assert W1 + E357 + sum(TOPV.values()) - 6 == MAXC; MAXND = 943702
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); MODE = sys.argv[3] if len(sys.argv) > 3 else ''
N = lib23.nsign(M)
st = dict(n_all=0, n_disj=0, n_div=0, n_deep=0, n_two_levels=0, n_23live=0, n_two_full=0, n_two_full4=0, n_nosingle=0, n_nosingle2050=0, n_u1=0, n_F=0, n_Fpos=0, n_X=0, n_XinW=0, n_13with11=0, n_13with11_pos=0, n_max=0, n_m2=0, n_topfam=0, n_far=0, mx_far=0, mx_nd=0, n_later=0, n_HP_odd=0)
n_dropped = 0; x1p = {'multisets with such a signing': 0, 'such divisors with a bad signing': 0, 'of the multisets, in a configuration': 0}; mid = {'(v) or (vi) fails': [0, 0], '(v) holds, (vi) fails': [0, 0], '(v) fails': [0, 0]}; kinds = {}; pens = {}; hist = {}; zmax = {q: 0 for q in QS}; zmax_nd = {q: 0 for q in QS}; tops = {q: 0 for q in QS}; xkinds = {}; spec_kinds = {}; pairs_met = {}; byPi = {}
def rand_plans(Ss, exps):
    qp = {}
    for q in QS:
        a = exps.get(q, 0)
        if not a: continue
        if q == 23:
            if rng.random() < 0.7: qp[23] = (rng.randint(1, a), [[[x] for x in range(M)]], False)
            continue
        level = 2 if (a >= 2 and rng.random() < 0.5) else 1
        k, Ts, Us = setm23.random_structure(rng, q, M, level == 2)
        npc = len(Ts) + len(Us)
        want = tuple(rng.randrange(npc) if (npc and rng.random() < 0.6) else None for _ in range(3))
        if npc and rng.random() < 0.5: j0 = rng.randrange(npc); want = tuple(j0 if rng.random() < 0.8 else w for w in want)
        pT, pU, singles = setm23.choose_elements(rng, M, Ts, Us, k, Ss, want)
        qp[q] = (level, setm23.std_groups(rng, q, pT, pU, singles), rng.random() < 0.5)
    return qp
def top_plans(Ss, exps):
    S3, S5, S7 = map(list, Ss); used = set(S3) | set(S5) | set(S7); K = [x for x in range(M) if x not in used]; rng.shuffle(K)
    qp = {}
    def lvl(q): return 2 if (exps[q] >= 2 and rng.random() < 0.3) else 1
    def full(T, size=None):
        T = list(dict.fromkeys(T))               # no element twice; filled up to the size of the class if it came out short
        if size is not None:
            more = [x for x in range(M) if x not in T]; rng.shuffle(more); T = (T + more)[:size]
        return [[list(T)] + [[x] for x in range(M) if x not in T]]
    disj = len(used) == 12
    k0 = K[0]; T11 = list(dict.fromkeys(S3 + S5 + S7 + [k0]))
    if exps.get(11):
        if not disj or rng.random() < 0.1:
            want = rng.choice([(0, 0, None), (0, None, 0), (None, 0, 0), (0, 0, 0)])
            pT, pU, s = setm23.choose_elements(rng, M, [13], [], 10, Ss, want); T11 = pT[0]; k0 = None
        qp[11] = (lvl(11), full(T11, 13), rng.random() < 0.3)
    free11 = [x for x in T11 if x not in S3 and x not in S5]; other = [x for x in range(M) if x not in T11]
    if exps.get(13):
        if not disj or rng.random() < (1.0 if MODE == 'mid' else 0.1):
            pT, pU, s = setm23.choose_elements(rng, M, [11], [], 12, Ss, rng.choice([(0, None, 0), (0, None, None), (None, None, None)] if MODE == 'mid' else [(0, 0, None), (0, None, 0), (0, None, None)])); T13 = pT[0]
        else:
            j = rng.choice([0, 0, 0, 1, 1, 1, 2, 3]); pool = list(S7); rng.shuffle(pool)
            if k0 is not None and rng.random() < 0.15: pool = [k0] + pool
            Z = pool[:j]; rest = [x for x in other if x not in Z]; rng.shuffle(rest); Z += rest[:5 - len(Z)]
            T13 = S3 + S5 + Z
        qp[13] = (lvl(13), full(T13, 11), False)
    if exps.get(17):
        if not disj or rng.random() < 0.1:
            pT, pU, s = setm23.choose_elements(rng, M, [7], [], 16, Ss, rng.choice([(0, 0, None), (0, None, None), (None, None, None)])); T17 = pT[0]
        else: T17 = S3 + S5 + [rng.choice([x for x in range(M) if x not in S3 and x not in S5])]
        qp[17] = (lvl(17), full(T17, 7), False)
    if exps.get(19):
        r = rng.random(); pool = list(free11); rng.shuffle(pool); h = rng.choice([0, 0, 1, 1, 1, 2, 3])
        T = pool[:h]
        if rng.random() < 0.15: T += [x for x in S3 if x not in T]
        T = list(dict.fromkeys(T))
        rest = [x for x in range(M) if x not in T and (x in other or x in S5 or (x in S3 and rng.random() < 0.3))]; rng.shuffle(rest)
        if r < 0.6:
            T = (T + rest)[:5]; qp[19] = (lvl(19), full(T, 5), False)
        elif r < 0.85:
            T = (T + rest)[:6]; rng.shuffle(T); qp[19] = (lvl(19), [[T[:3], T[3:]] + [[x] for x in range(M) if x not in T]], False)
        else:
            k, Ts, Us = setm23.random_structure(rng, 19, M, exps[19] >= 2)
            pT, pU, s = setm23.choose_elements(rng, M, Ts, Us, k, Ss, (None, None, None))
            qp[19] = (2 if Us else lvl(19), setm23.std_groups(rng, 19, pT, pU, s), False)
    if exps.get(23) and rng.random() < 0.75: qp[23] = (rng.randint(1, exps[23]), [[[x] for x in range(M)]], False)
    return qp
def special_plans(Ss, exps):
    """returns (plans, name)"""
    S3, S5, S7 = map(list, Ss); qp = rand_plans(Ss, exps)
    els = list(range(M)); rng.shuffle(els); notS3 = [x for x in els if x not in S3]
    kind = rng.choice(['two-full', 'two-full', 'two-full-plus-one', 'no-single', 'no-single', 'no-single-plus-one', 'Xi1', 'Xi1', 'Xi2', 'Xi2', 'near-a', 'near-b', 'near-c', 'near-d', 'near-e', 'near-f', 'near-g'])
    lv11 = rng.randint(1, exps[11]); lv13 = rng.randint(1, exps[13])
    if MODE == 'xr': kind = 'xr'
    if kind == 'two-full':
        pair = S3 if rng.random() < 0.6 else els[:2]; rest = [x for x in els if x not in pair]
        qp[11] = (2, [[[x] for x in rest[:11]], [list(pair)] + [[x] for x in rest[11:]]], False)
    elif kind == 'two-full-plus-one':
        qp[11] = (2, [[[x] for x in els[:11]], [[x] for x in els[11:22]], [[els[22]]]], False)
    elif kind == 'no-single':
        r = rng.random()
        if r < 0.5: tr = S3 + [notS3[0]]; rest = notS3[1:]
        elif r < 0.7: tr = notS3[:3]; rest = S3 + notS3[3:]          # S_3 is one of the classes of two
        else: tr = els[:3]; rest = els[3:]
        qp[11] = (lv11, [[tr] + [rest[2 * i:2 * i + 2] for i in range(10)]], False)
    elif kind == 'no-single-plus-one':
        qp[11] = (2, [[els[2 * i:2 * i + 2] for i in range(11)], [[els[22]]]], False)
    elif kind in ('Xi1', 'near-b', 'near-d'):
        pair = S3 if kind != 'near-b' else notS3[:2]
        rest = [x for x in els if x not in pair]; S13 = rest[:11]; T = rest[11:]
        qp[13] = (lv13, [[T, list(pair)] + [[x] for x in S13]], False)
        if kind == 'near-d':                    # the pair of 13 not in the class of S^13 modulo the level of 11
            if rng.random() < 0.5: qp[11] = (lv11, [[S13, list(pair)] + [[x] for x in T[:9]]] if False else [[S13 + [pair[0]], [pair[1], T[0]]] + [[x] for x in T[1:]]], False)
            else: qp[11] = (lv11, [[S13, [pair[0], T[0]], [pair[1], T[1]]] + [[x] for x in T[2:]]], False)
        else: qp[11] = (lv11, [[S13 + list(pair)] + [[x] for x in T]], False)
    elif kind in ('Xi2', 'near-c'):
        if kind == 'Xi2': pair = S3; T13 = S3 + notS3[:9]
        elif rng.random() < 0.5: pair = notS3[:2]; T13 = pair + S3 + notS3[2:9]        # the pair of 11 is not S_3
        else: pair = [S3[0], notS3[0]]; T13 = pair + notS3[1:10]                         # S_3 not inside T_13
        S13 = [x for x in els if x not in T13]
        qp[13] = (lv13, [[T13] + [[x] for x in S13]], False)
        qp[11] = (lv11, [[S13, list(pair)] + [[x] for x in T13 if x not in pair]], False)
    elif kind == 'near-a':                      # 13 at ((11,1^12); 0), 11 at ((13,1^10); 0), the two large classes share one element
        T13 = els[:11]; S13 = els[11:]
        qp[13] = (lv13, [[T13] + [[x] for x in S13]], False)
        qp[11] = (lv11, [[S13 + [T13[0]]] + [[x] for x in T13[1:]]], False)
    elif kind == 'near-e':                      # 13 at ((10,1^12); 1): an outside element
        T = els[:10]; S13 = els[10:22]
        qp[13] = (2, [[T] + [[x] for x in S13], [[els[22]]]], False)
        qp[11] = (lv11, [[S13 + [els[22]]] + [[x] for x in T]], False)
    elif kind == 'near-f':                      # 13 at ((11,1^12); 0); 11 live at level 2 on T_13 alone (eleven single classes), S^13 one class outside that group
        T13 = els[:11]; S13 = els[11:]
        qp[13] = (lv13, [[T13] + [[x] for x in S13]], False)
        qp[11] = (2, [[[x] for x in T13], [S13]], False)
    elif kind == 'near-g':                      # 13 at ((10,2,1^11); 0) with the class of two S_3; 11 live at level 2 on the class of ten and one single element of 13; the rest outside
        rest = [x for x in els if x not in S3]; S13 = rest[:11]; T = rest[11:]
        qp[13] = (lv13, [[T, list(S3)] + [[x] for x in S13]], False)
        qp[11] = (2, [[[x] for x in T] + [[S13[0]]], [S13[1:] + list(S3)]], False)
    elif kind == 'xr':                          # 13 with a class of ten or eleven; 11 full on that class with one single element of 13; all else at random
        s13 = rng.choice('AABBC'); S3l = list(S3); pool = [x for x in els if x not in S3l]
        if s13 == 'A':                          # 13 at ((11,1^12); 0)
            T = (S3l + pool[:9]) if rng.random() < 0.6 else els[:11]
            Tp = []; out13 = []
        elif s13 == 'B':                        # 13 at ((10,2,1^11); 0)
            if rng.random() < 0.6: Tp = S3l; T = pool[:10]
            else: Tp = els[:2]; T = els[2:12]
            out13 = []
        else:                                   # 13 at ((10,1^12); 1)
            T = els[:10]; Tp = []; out13 = [els[10]]
        S13 = [x for x in els if x not in T and x not in Tp and x not in out13]
        qp[13] = (2 if out13 else lv13, [[T] + ([Tp] if Tp else []) + [[x] for x in S13]] + ([[out13]] if out13 else []), False)
        b0 = S13[0]; AT = T + [b0]; rng.shuffle(AT)
        if len(AT) == 12:
            pair = S3l if (set(S3l) <= set(AT) and rng.random() < 0.6) else AT[:2]
            cl = [list(pair)] + [[x] for x in AT if x not in pair]
        else: cl = [[x] for x in AT]
        assert len(cl) == 11
        ib0 = [i for i, c in enumerate(cl) if b0 in c][0]
        others = [x for x in range(M) if x not in AT]; outside = []; mo = rng.random()
        for x in others:
            if mo < 0.55 or (mo < 0.8 and x in S13): cl[ib0].append(x)                 # into the class of b_0
            elif lv11 == 2 and rng.random() < 0.3: outside.append(x)
            else: cl[rng.randrange(11)].append(x)
        if mo < 0.55 and Tp and rng.random() < 0.3:                                    # the class of two of 13 away from the class of b_0
            for x in Tp:
                if x in cl[ib0] and x not in AT: cl[ib0].remove(x); cl[rng.randrange(11)].append(x)
        g11 = [cl] + (([[outside]] if rng.random() < 0.5 else [[[x] for x in outside]]) if outside else [])
        qp[11] = (2 if outside else lv11, g11, False)
    return qp, kind
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 1, 2]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 1, 2]), 11: rng.choice([1, 1, 2]), 13: rng.choice([1, 1, 2]), 17: rng.choice([0, 1, 1]), 19: rng.choice([0, 1, 1, 2]), 23: rng.choice([0, 1, 1, 2])}
    disjoint = rng.random() < 0.7; sk = None
    if MODE in ('top', 'mid'):
        exps = {3: rng.choice([1, 1, 1, 2]), 5: rng.choice([1, 1, 1, 2]), 7: 1, 11: rng.choice([1, 1, 1, 2]), 13: rng.choice([1, 1, 1, 2]), 17: 1, 19: rng.choice([1, 1, 2]), 23: rng.choice([0, 1, 1])}
        if rng.random() < 0.12: exps[rng.choice([11, 13, 17, 19])] = 0
        disjoint = rng.random() < 0.92
    if MODE in ('special', 'xr'):
        exps.update({3: rng.choice([1, 1, 2]), 5: 1, 7: 1, 11: 2, 13: 2, 17: rng.choice([0, 1]), 19: rng.choice([0, 1]), 23: rng.choice([0, 0, 1])})
    Ss = setm23.pick_S(rng, M, disjoint)
    try:                                         # only the BUILDER is inside this try: a plan that cannot be built is dropped and counted
        if MODE in ('top', 'mid'): qp = top_plans(Ss, exps)
        elif MODE in ('special', 'xr'): qp, sk = special_plans(Ss, exps)
        else: qp = rand_plans(Ss, exps)
        B, n = setm23.assemble(rng, M, exps, Ss, qp)
    except AssertionError:
        n_dropped += 1; continue
    if sk is not None: spec_kinds[sk] = spec_kinds.get(sk, 0) + 1
    pr = setm23.predict(B, n); assert pr is not None, (B, n)
    L = pr['live']; S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]; c = pr['disjoint']
    # the exact sets, divisor by divisor
    exact = np.zeros(N, bool); Wx = exact.copy(); Zx = {q: exact.copy() for q in QS}; Z13a = exact.copy(); Z13b = exact.copy(); Qonly = {q: exact.copy() for q in QS}; multi = exact.copy(); ndiv2 = 0
    divs = lib23.divisors(n); st['n_div'] += len(divs); later = 0
    for d in divs:
        ix = lib23.bad_at(B, d)
        if ix.size == 0: continue
        assert d > 1
        exact[ix] = True; fd = lib23.factor(d)
        if max(fd) <= 7: Wx[ix] = True
        elif all(is_live(B, p, e) for p, e in fd.items()):
            q = max(fd); Zx[q][ix] = True
            for q2 in QS:
                if q2 in fd and fd[q2] != L[q2][0]: later += ix.size
            if q == 13: (Z13b if 11 in fd else Z13a)[ix] = True
            if sum(1 for p in fd if p >= 11) == 1: Qonly[q][ix] = True
            else: multi[ix] = True; ndiv2 += 1      # a divisor, all levels live, with at least two primes from 11 on, that has a bad signing
    assert not (multi & ~pr['X']).any(), ("(X1'): a signing bad at a divisor, all levels live, with two primes from 11 on, outside X", B, n)
    if pr['configX'] is not None: assert (multi == pr['X']).all(), ("(X1'): in a configuration the signings at such divisors are X", B, n)
    x1p['multisets with such a signing'] += bool(multi.any()); x1p['such divisors with a bad signing'] += ndiv2; x1p['of the multisets, in a configuration'] += bool(multi.any()) and pr['configX'] is not None
    assert later == 0, ('a signing bad at a divisor (all levels live) with a live level of a prime >= 11 that is not its first', B, n)
    assert (exact == pr['all']).all(), ('the description fails', B, n)
    assert (Wx == pr['W']).all(), ('Proposition M1', B, n)
    for q in (11, 17, 19, 23): assert (Zx[q] == pr['H'][q]).all(), ('Z_q = the union of the H_q(P)', q, B, n)
    for q in QS: assert (Qonly[q] == pr['H'][q]).all(), ('divisors with one prime >= 11', q, B, n)
    assert (Z13a == pr['H'][13]).all(), ('Z_13^0', B, n)
    assert (Zx[13] == (pr['H'][13] | pr['X'])).all(), ('Z_13 = Z_13^0 u X', B, n)
    assert not (pr['X'] & pr['H'][13]).any() and not (pr['X'] & pr['H'][11]).any(), ('X against Z_13^0 and Z_11', B, n)
    if pr['configX'] is not None:
        st['n_X'] += 1; xkinds[pr['configX'][0]] = xkinds.get(pr['configX'][0], 0) + 1
        assert int(pr['X'].sum()) == 1 and (pr['X'] & Z13b).sum() == 1, ('Proposition X: the two signings', B, n)
        inW = bool((pr['X'] & pr['W']).any()); st['n_XinW'] += inW
        neg = set(pr['configX'][1]); S13 = set(one_full(L[13])[0]); S11 = set(one_full(L[11])[0])
        if pr['configX'][0] == 'Xi1': assert inW == (c and S5 <= S11 and S7 <= S13), ('X in W, Xi1', B, n)
        else:
            assert inW == ((S5 <= (S13 | S3)) or (c and S5 <= S11 and S7 <= S13)), ('X in W, Xi2', B, n)
        assert not (pr['X'] & (pr['H'][17] | pr['H'][19] | pr['H'][23])).any()
    if 11 in L and 13 in L:
        st['n_13with11'] += 1; st['n_13with11_pos'] += bool(Z13b.any())
    cnt = 2 * int(exact.sum()); st['n_all'] += 1; st['n_disj'] += c
    w = 2 * int(pr['W'].sum()); assert w == W1 + E357 * c, (B, n)
    assert pr['esz'] == {3: 705432, 5: 184756, 7: 48620} and pr['Wparts_disjoint'], (B, n)
    assert 2 * int(pr['E357'].sum()) == E357 * c
    z = {q: 2 * int(pr['H'][q].sum()) for q in QS}
    # the form of each Z_q
    sh = {q: shape(L[q]) for q in L}
    for q in L:
        of = one_full(L[q]); key = (q, tuple(sh[q][0]), tuple(sh[q][1])); kinds[key] = kinds.get(key, 0) + 1
        if pr['nlive'][q] >= 2: st['n_two_levels'] += 1; assert q == 11
        if L[q][0] >= 2: st['n_deep'] += 1
        if q == 23:
            assert sh[23] == ([(1,) * 23], []) and z[23] == 2 and pr['H'][23][0] and pr['Hsizes'][23] == {(): 1}, ('23', B, n); st['n_23live'] += 1
            continue
        if of is None:                          # two full groups: only 11
            assert q == 11 and len(sh[11][0]) == 2; st['n_two_full'] += 1
            ok4 = sh[11] == ([(2,) + (1,) * 10, (1,) * 11], []) and sorted(S3) in [sorted(cl) for full, ss in L[11][1] for cl in ss]
            assert z[11] == (4 if ok4 else 0), ('two full groups of 11', B, n); st['n_two_full4'] += ok4
            if ok4: assert 2 * int((pr['H'][11] & ~pr['W']).sum()) == 2 and set(k for k, v in pr['Hsizes'][11].items() if v) == {(3,)}
        elif not of[0]:                         # one full group without a single element: only 11, sizes (3,2^10) or (2^11) and one outside
            assert q == 11; st['n_nosingle'] += 1
            tr = [cl for cl in of[1] if len(cl) == 3]
            ok = sh[11] == ([(3,) + (2,) * 10], []) and S3 <= set(tr[0])
            assert z[11] == (2050 if ok else 0), ('a full group of 11 without a single element', B, n); st['n_nosingle2050'] += ok
            if ok: assert 2 * int((pr['H'][11] & ~pr['W']).sum()) == 2 and set(k for k, v in pr['Hsizes'][11].items() if v) == {(3,)}
        else:                                   # one full group with a single element: the admissible F_q(P; v, e), P empty or a pair
            assert (pr['H'][q] == pr['F'][q]).all(), ('Z_q = the union of the admissible F_q(P; v, e)', q, B, n)
            assert all(v == 0 for P, v in pr['Hsizes'][q].items() if len(P) % 2), ('a set with an odd number of primes', q, B, n); st['n_HP_odd'] += sum(1 for P in pr['Hsizes'][q] if len(P) % 2)
            S, Ts, Us = of
            assert z[q] == sum(sz for sz, hm in pr['Fsizes'][q].values()), ('Z_q = the sum', q, B, n)
            if any(len(u) == 1 for u in Us): assert z[q] == 0; st['n_u1'] += 1
            for P, (size, homes) in pr['Fsizes'][q].items():
                if any(len(u) == 1 for u in Us): assert size == 0; continue
                assert size == zq23.F(q, [len(x) for x in Ts], [len(x) for x in Us], homes, P), ('the sizes', q, P, B, n)
                st['n_F'] += 1
                if size > 0 and len(P) == 2: st['n_Fpos'] += 1; pairs_met[(q, P)] = pairs_met.get((q, P), 0) + 1
    # Lemma Z23
    def top_at(q, size, need):
        if q not in L: return False
        of = one_full(L[q])
        return bool(of is not None and of[0] and not of[2] and [len(t) for t in of[1]] == [size] and need <= set(of[1][0]))
    c11 = top_at(11, 13, S3 | S5 | S7); c13 = top_at(13, 11, S3 | S5); c17 = top_at(17, 7, S3 | S5); c19 = top_at(19, 5, set())
    c19b = 19 in L and sh[19] == ([(3, 3) + (1,) * 17], [])
    for q in QS:
        assert z[q] <= (TOPV[q] if c else LOOSE[q]), (B, n, z); zmax[q] = max(zmax[q], z[q])
        if not c: zmax_nd[q] = max(zmax_nd[q], z[q])
    if c:
        assert (z[11] == 3774) == c11 and (z[11] == 3774 or z[11] <= 3684), ('(Z11)', B, n)
        assert (z[13] == 994) == c13 and (z[13] == 994 or z[13] <= 944), ('(Z13)', B, n)
        assert (z[17] == 76) == c17 and (z[17] == 76 or z[17] <= 70), ('(Z17)', B, n)
    assert (z[19] == 20) == c19 and (z[19] == 18) == c19b and (z[19] in (20, 18) or z[19] <= 12), ('(Z19)', B, n)
    for q in QS: tops[q] += z[q] == TOPV[q]
    # Theorem 1
    assert cnt <= MAXC and (c or cnt <= MAXND), ('Theorem 1', B, n, cnt)
    if not c: st['mx_nd'] = max(st['mx_nd'], cnt)
    Pi = tuple(q for q in QS if q in L)
    bound = W1 + E357 + sum(TOPV[q] for q in Pi) - 4 * (11 in Pi and 13 in Pi) - 2 * (11 in Pi and 23 in Pi)
    assert cnt <= bound, ('by the primes with a live level', Pi, B, n, cnt)
    byPi[Pi] = max(byPi.get(Pi, 0), cnt)
    if c and not (c11 and c13):                  # the middle case of Theorem 1: the referee's 947054, and 947018 without (v)
        assert cnt <= 947054, ('the middle bound 947054', B, n, cnt)
        if not c11: assert cnt <= 947018, ('the bound 947018 without (v)', B, n, cnt)
        for key, ok in (('(v) or (vi) fails', True), ('(v) holds, (vi) fails', c11), ('(v) fails', not c11)):
            if ok: mid[key][0] += 1; mid[key][1] = max(mid[key][1], cnt)
    # Theorem 2 and Proposition T3: the count near the top
    pen = None; base = None
    if c and c11 and c13 and c17 and (c19 or c19b):
        T11 = set(one_full(L[11])[1][0]); T13 = set(one_full(L[13])[1][0]); k0 = (T11 - S3 - S5 - S7).pop()
        Y = T11 - S3 - S5; Zs = T13 - S3 - S5; j = len(Zs & Y); kz = k0 in Zs
        assert 2 * int((pr['H'][11] | pr['H'][13]).sum()) == 3774 + 994 - 4 - 2 * (comb(j, 2) + comb(j, 3) + 2 * kz), ('Z_11 u Z_13', B, n)
        if c19:
            T19 = set(one_full(L[19])[1][0]); h = len(T19 & Y)
            pen = comb(j, 2) + comb(j, 3) + 2 * kz + (S3 <= T19) + comb(h, 2); base = MAXC
            pens[('19 at (5,1^18)', j, int(kz), int(S3 <= T19), h)] = pens.get(('19 at (5,1^18)', j, int(kz), int(S3 <= T19), h), 0) + 1
        else:
            Ta, Tb = [set(t) for t in one_full(L[19])[1]]; ha, hb = len(Ta & Y), len(Tb & Y); split = len(S3 & Ta) == 1 and len(S3 & Tb) == 1
            pen = comb(j, 2) + comb(j, 3) + 2 * kz + split + ha * hb; base = MAXC - 2
            pens[('19 at (3,3,1^17)', j, int(kz), int(split), ha * hb)] = pens.get(('19 at (3,3,1^17)', j, int(kz), int(split), ha * hb), 0) + 1
        assert cnt == base - 2 * pen, ('the formula near the top', B, n, cnt, base, pen); st['n_topfam'] += 1
        assert not (pr['W'] & (pr['H'][11] | pr['H'][13] | pr['H'][17] | pr['H'][19] | pr['H'][23])).any(), ('W against the Z_q at the top', B, n)
    else:
        assert cnt <= MAXC - 6, ('every other multiset', B, n, cnt); st['n_far'] += 1; st['mx_far'] = max(st['mx_far'], cnt)
    assert (cnt == MAXC) == (base == MAXC and pen == 0), ('Theorem 2', B, n, cnt); st['n_max'] += cnt == MAXC
    assert (cnt == MAXC - 2) == ((base == MAXC and pen == 1) or (base == MAXC - 2 and pen == 0)), ('who has 947098', B, n, cnt); st['n_m2'] += cnt == MAXC - 2
    assert cnt in (MAXC, MAXC - 2) or cnt <= MAXC - 4
    hist[cnt // 1000 * 1000] = hist.get(cnt // 1000 * 1000, 0) + 1
print('seed %s%s, %d s: multisets of twenty-three elements in the setting M: %d (single elements of 3, 5, 7 pairwise disjoint: %d; not: %d); divisors gone through: %d' % (sys.argv[1], (' (' + MODE + ')') if MODE else '', int(time.time() - t0), st['n_all'], st['n_disj'], st['n_all'] - st['n_disj'], st['n_div']))
print('  ASSERTED in every one, divisor by divisor: exact W = predicted W, |E_3|, |E_5|, |E_7| = 705432, 184756, 48620, the four sets disjoint, |W| = 938808 + 3432 [disjoint] (Proposition M1); Bad = W u Z_11 u Z_13^0 u Z_17 u Z_19 u Z_23 u X (Proposition M2 (a)); for q = 11, 17, 19, 23 the exact Z_q (largest prime q, all levels live, EVERY cofactor) = the union of the sets of Lemma H at the first live level, and for every q the signings bad at divisors with q alone of the primes from 11 on are the same set; the exact Z_13 = Z_13^0 u X; X disjoint from Z_13^0 and from Z_11; no signing bad at a divisor (all levels live) with a live level of a prime >= 11 that is not its first')
print('  first live levels at level 2 or more: %d cases; two live levels of a prime: %d cases (only 11: asserted); 23 live: %d multisets (then Z_23 = the two constant signings: asserted)' % (st['n_deep'], st['n_two_levels'], st['n_23live']))
print('  11 with two full groups at its first live level: %d multisets (|Z_11| = 4 exactly at (1^11) with (2,1^10), the class of two being S_3, else 0: asserted; 4 met %d times; then 2 of the 4 outside W and P = {3} alone: asserted)' % (st['n_two_full'], st['n_two_full4']))
print('  11 with one full group without a single element: %d multisets (|Z_11| = 2050 exactly at ((3,2^10); 0) with S_3 inside the class of three, else 0: asserted; 2050 met %d times; then 2 of them outside W and P = {3} alone: asserted)' % (st['n_nosingle'], st['n_nosingle2050']))
print('  one full group with a single element: Z_q = the union of the admissible F_q(P; v, e), P empty or a pair, and the sets of Lemma H with one or three primes are empty (%d cases of a (q, P) with an odd P whose sets lie in classes): ASSERTED; |Z_q| = the sum of the sizes; the sizes = the formula for %d admissible (q, P), of them %d a pair with a nonempty set, by (q, pair): %s; a U-piece of one element (Z_q empty: asserted): %d cases' % (st['n_HP_odd'], st['n_F'], st['n_Fpos'], sorted(pairs_met.items()), st['n_u1']))
print('  Proposition X: multisets with 11 and 13 both live: %d; with a signing bad at a divisor with 13 and 11 (all levels live): %d; in a configuration of Proposition X: %d %s (then exactly its two signings beyond Z_13^0: asserted); of these with the two signings in W: %d (exactly when the proposition says: asserted)' % (st['n_13with11'], st['n_13with11_pos'], st['n_X'], sorted(xkinds.items()), st['n_XinW']))
if spec_kinds: print('  the kinds built (special mode): %s' % sorted(spec_kinds.items()))
print('  ASSERTED (Lemma Z23): pairwise disjoint: |Z_11| <= 3774 with equality exactly at ((13,1^10); 0) with S_3, S_5, S_7 in T_11, otherwise <= 3684; |Z_13^0| <= 994 with equality exactly at ((11,1^12); 0) with S_3, S_5 in T_13, otherwise <= 944; |Z_17| <= 76 with equality exactly at ((7,1^16); 0) with S_3, S_5 in T_17, otherwise <= 70; always: |Z_19| = 20 exactly at ((5,1^18); 0), 18 exactly at ((3,3,1^17); 0), otherwise <= 12; not disjoint: <= 3774, 1020, 76, 20')
print('  how often at the largest value: %s; the largest |Z_q| met: %s; when not disjoint: %s' % (sorted(tops.items()), sorted(zmax.items()), sorted(zmax_nd.items())))
print('  ASSERTED (Theorem 1): count <= 947100; not disjoint: count <= 943702 (the largest met: %d); by the primes of 11, 13, 17, 19, 23 with a live level: count <= 942240 + the sum of 3774, 994, 76, 20, 2 over them - 4 [11 and 13] - 2 [11 and 23]: (primes, largest count met): %s' % (st['mx_nd'], sorted(byPi.items())))
print('  ASSERTED (Theorem 2, Proposition T3): with (iv) to (vii) and 19 at ((5,1^18); 0): count = 947100 - 2 (C(j,2) + C(j,3) + 2 [k_0 in T_13] + [S_3 in T_19] + C(h,2)); with 19 at ((3,3,1^17); 0): count = 947098 - 2 (C(j,2) + C(j,3) + 2 [k_0 in T_13] + [S_3 split by the two classes of three] + h_a h_b); then also |Z_11 u Z_13| = 4764 - 2 (C(j,2) + C(j,3) + 2 [k_0 in T_13]) and W disjoint from every Z_q: %d multisets; by (19, j, [k_0 in T_13], [S_3], h or h_a h_b): %s' % (st['n_topfam'], sorted(pens.items())))
print('  every other multiset: count <= 947094: %d multisets, the largest count met among them: %d; count = 947100: %d multisets (exactly when the conditions hold: asserted); count = 947098: %d (exactly in the four families: asserted)' % (st['n_far'], st['mx_far'], st['n_max'], st['n_m2']))
print("  ASSERTED ((X1'), the referee's): every signing bad at a divisor, all levels live, with at least two primes from 11 on, lies in X, and in a configuration these signings are X: %s" % sorted(x1p.items()))
print('  ASSERTED (the middle case of Theorem 1, pairwise disjoint): count <= 947054 when (v) or (vi) fails, count <= 947018 when (v) fails: (case, [multisets, largest count met]): %s' % sorted(mid.items()))
print('  plans that the builder could not build (dropped before any count): %d' % n_dropped)
print('  different (prime, sizes of the full groups, sizes of the other classes) met at first live levels: %d' % len(kinds))
print('  counts by thousands:', sorted(hist.items()))
