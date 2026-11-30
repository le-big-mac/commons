"""Role K21.  Test of Propositions M1, M2, M3, Lemma Z21, Theorems 1 and 2 and Proposition T3 in the setting M:
random multisets of twenty-one elements with the single structure at 3, 5 and 7 (at random levels), random
structures at 11, 13, 17, 19; the exact set of bad signings (lib21, by slices, EVERY divisor of the modulus) against
the set that the description predicts from the multiset.   usage: test_m21.py SEED SECONDS [top|mod|k1]
   top: mostly the structures near the top; mod: as top, with 11, 13, 17, 19 present or absent;
   k1: the full group of 11 has one or two single elements (structures ((2^10,1); 0), ((3,2^8,1,1); 0), ((2^9,1,1); 1)).
(The plan of the test is that of the nineteen-element text's test_m19r.py, read; the assertions are for twenty-one.)"""
import sys, time, random
import numpy as np
import lib21, setm21, zq21
def is_live(B, p, e):
    for g in lib21.classes(B, p ** (e - 1)).values():
        if len({B[t] % p ** e for t in g}) == p: return True
    return False
TOPV = {11: 994, 13: 272, 17: 20, 19: 6}; SECV = {11: 944, 13: 258, 17: 18, 19: 4}; LOOSE = {11: 1020, 13: 278, 17: 20, 19: 6}
W1 = 246246; E357 = 924; MAXC = W1 + E357 + sum(TOPV.values()); assert MAXC == 248462
QS = (11, 13, 17, 19)
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); MODE = sys.argv[3] if len(sys.argv) > 3 else ''; TOP = MODE in ('top', 'mod')
N = lib21.nsign(21)
n_all = n_disj = n_notdisj = n_deep = n_two11 = n_k1 = n_k2 = n_u1 = n_max = 0; near = {}; n_far = 0; mx_far = 0; n_23 = 0; hist = {}; tops = {q: 0 for q in QS}; zmaxseen = {q: 0 for q in QS}; zmax_nd = {q: 0 for q in QS}
kinds = {}; mx_nd = 0; n_c = n_c_pos = n_eq = 0; n_top4 = 0; ccs = {}; fam = {'A': 0, 'B': 0, 'C': 0}; byPi = {}; maxPi = {}; n56 = 0; pairs_met = {}; n_div = 0
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 1, 2]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 1, 2]), 11: rng.choice([1, 2, 2, 3]), 13: rng.choice([1, 1, 2]), 17: rng.choice([0, 1, 1, 2]), 19: rng.choice([0, 1, 1, 2])}
    disjoint = rng.random() < 0.7; plans = None
    if TOP:
        exps = {3: rng.choice([1, 1, 1, 2]), 5: rng.choice([1, 1, 1, 2]), 7: rng.choice([1, 1, 1, 2]), 11: rng.choice([1, 1, 2]), 13: rng.choice([1, 1, 1, 2]), 17: rng.choice([1, 1, 1, 2]), 19: rng.choice([1, 2])}
        if MODE == 'mod': exps.update({11: rng.choice([0, 1, 1]), 13: rng.choice([0, 1, 1]), 17: rng.choice([0, 1]), 19: rng.choice([0, 1, 2])})
        disjoint = rng.random() < 0.92; plans = {}
        def lvl(q): return 2 if (exps[q] >= 2 and rng.random() < 0.3) else 1
        if exps[11] and rng.random() < 0.9: plans[11] = (lvl(11), 10, (11,), (), rng.choice([(0, 0, None)] * 8 + [(0, None, 0), (None, 0, 0)]), rng.random() < 0.5)
        if exps[13] and rng.random() < 0.9: plans[13] = (lvl(13), 12, (9,), (), rng.choice([(0, 0, None)] * 6 + [(0, None, 0)]), False) + (('avoid11',) if rng.random() < 0.6 else ())
        if exps[17]:
            r = rng.random()
            if r < 0.6: plans[17] = (lvl(17), 16, (5,), (), (None, None, None), False)
            elif r < 0.85: plans[17] = (lvl(17), 15, (3, 3), (), rng.choice([(None, None, None), (0, None, None)]), False)
        if exps[19]:
            r = rng.random(); av = ('avoid11',) if rng.random() < 0.6 else ()
            if r < 0.6: plans[19] = (lvl(19), 18, (3,), (), rng.choice([(None, None, None), (0, None, None)]), False) + av
            elif r < 0.85 and exps[19] >= 2: plans[19] = (2, 19, (), (2,), rng.choice([(None, None, None), (0, None, None)]), False) + av
    if MODE == 'k1':
        exps.update({11: rng.choice([1, 2]), 13: rng.choice([0, 1, 1]), 17: rng.choice([0, 1]), 19: rng.choice([0, 1])})
        lv = 2 if (exps[11] == 2 and rng.random() < 0.5) else 1
        st = [(1, (2,) * 10, ()), (2, (3,) + (2,) * 8, ())] + ([(2, (2,) * 9, (1,))] if lv == 2 else [])
        k1, Ts1, Us1 = rng.choice(st); npc = len(Ts1) + len(Us1)
        plans = {11: (lv, k1, Ts1, Us1, tuple(rng.randrange(npc) if rng.random() < 0.7 else None for _ in range(3)), False)}
    B, n = setm21.build(rng, exps, disjoint=disjoint, plans=plans)
    if MODE == '' and rng.random() < 0.15:          # a further prime, 23, which has no live level for twenty-one elements
        pool = rng.sample(range(23), rng.choice([2, 3, 12, 21])); rr = [rng.choice(pool) for _ in range(21)]
        B = [lib21.crt([b, r], [n, 23]) for b, r in zip(B, rr)]; n *= 23; n_23 += 1
    pr = setm21.predict(B, n); assert pr is not None, (B, n)
    L = pr['live']
    # the exact sets, divisor by divisor: W (divisors built from 3, 5, 7) and Z_q (largest prime q, all levels live)
    exact = np.zeros(N, bool); Wx = exact.copy(); Zx = {q: exact.copy() for q in QS}; later11 = 0
    divs = lib21.divisors(n); n_div += len(divs)
    for d in divs:
        ix = lib21.bad_at(B, d)
        if ix.size == 0: continue
        assert d > 1
        exact[ix] = True; fd = lib21.factor(d)
        if max(fd) <= 7: Wx[ix] = True
        elif all(is_live(B, p, e) for p, e in fd.items()):
            Zx[max(fd)][ix] = True
            for q in QS:
                if q in fd and fd[q] != L[q][0]: later11 += ix.size      # a live level of q that is not its first
    assert later11 == 0, ('a signing bad at a divisor with a later live level', B, n)
    assert (exact == pr['all']).all(), ('description fails', B, n)
    assert (Wx == pr['W']).all(), ('Proposition M1', B, n)
    for q in Zx: assert (Zx[q] == pr['Z'][q]).all(), ('Proposition M2 (b)', q, B, n)
    assert (exact == (Wx | Zx[11] | Zx[13] | Zx[17] | Zx[19])).all(), ('Proposition M2 (a)', B, n)
    cnt = 2 * int(exact.sum()); n_all += 1
    w = 2 * int(pr['W'].sum()); assert w == W1 + E357 * pr['disjoint'], (B, n)
    assert pr['esz'] == {3: 184756, 5: 48620, 7: 12870} and pr['Wparts_disjoint'], (B, n)
    assert 2 * int(pr['E357'].sum()) == E357 * pr['disjoint']
    z = {q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}
    c = pr['disjoint']
    for q in QS:
        assert z[q] <= (TOPV[q] if c else LOOSE[q]), (B, n, z)
        zmaxseen[q] = max(zmaxseen[q], z[q])
        if not c: zmax_nd[q] = max(zmax_nd[q], z[q])
    zu = pr['Z'][11] | pr['Z'][13] | pr['Z'][17] | pr['Z'][19]
    Pi = tuple(q for q in QS if n % q == 0)
    assert cnt <= (W1 + E357 + sum(TOPV[q] for q in Pi) if c else W1 + sum(LOOSE[q] for q in Pi)), ('by modulus', Pi, B, n, cnt)
    assert cnt <= MAXC and (c or cnt <= 247570), (B, n, cnt)
    byPi[Pi] = byPi.get(Pi, 0) + 1; maxPi[Pi] = max(maxPi.get(Pi, 0), cnt)
    if not c: mx_nd = max(mx_nd, cnt)
    # the conditions of Theorem 2, read from the multiset
    S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]
    def shape(q): return (sorted((len(t) for t in L[q][2]), reverse=True), sorted((len(u) for u in L[q][3]), reverse=True)) if q in L else None
    c5 = shape(11) == ([11], []) and (S3 | S5) <= set(L[11][2][0])
    c6 = shape(13) == ([9], []) and (S3 | S5) <= set(L[13][2][0])
    c7 = shape(17) == ([5], [])
    c8 = shape(19) == ([3], [])
    # Lemma Z21: who has the largest values, and the second values
    if c:
        assert (z[11] == 994) == bool(c5) and (z[11] == 994 or z[11] <= 944), ('(Z11)', B, n)
        assert (z[13] == 272) == bool(c6) and (z[13] == 272 or z[13] <= 258), ('(Z13)', B, n)
    assert (z[17] == 20) == bool(c7) and (z[17] == 20 or z[17] <= 18), ('(Z17)', B, n)
    assert (z[17] == 18) == (shape(17) == ([3, 3], [])) and z[17] in (20, 18, 12, 8, 2, 0), ('(Z17), 18', B, n)
    assert (z[19] == 6) == bool(c8) and (z[19] == 6 or z[19] <= 4), ('(Z19)', B, n)
    assert (z[19] == 4) == (shape(19) == ([], [2])) and z[19] in (6, 4, 0), ('(Z19), 4', B, n)
    cc = cp = None
    if c and c5 and c6:
        T11 = set(L[11][2][0]); T13 = set(L[13][2][0]); free11 = T11 - S3 - S5
        cc = len(T11 & T13) - 6; assert 0 <= cc <= 3
        assert 2 * int((pr['Z'][11] | pr['Z'][13]).sum()) == 1266 - cc * (cc + 1), ('Z_11 u Z_13', B, n); n56 += 1
        assert not (pr['W'] & (pr['Z'][11] | pr['Z'][13])).any(), ('W against Z_11 u Z_13', B, n)
        if c8: cp = len(set(L[19][2][0]) & free11)
        elif shape(19) == ([], [2]): cp = len(set(L[19][3][0]) & free11)
    allc = bool(c and c5 and c6 and c7 and c8 and cc == 0 and cp == 0)
    assert (cnt == MAXC) == allc, ('Theorem 2', B, n, cnt)
    if c and c5 and c6 and c7 and c8:
        assert cnt == MAXC - cc * (cc + 1) - 2 * cp, ('the formula under (iv) to (viii)', B, n, cnt); n_top4 += 1
        ccs[(cc, cp)] = ccs.get((cc, cp), 0) + 1
    famA = bool(c and c5 and c6 and c7 and c8 and cc * (cc + 1) + 2 * cp == 2)
    famB = bool(c and c5 and c6 and c8 and shape(17) == ([3, 3], []) and cc == 0 and cp == 0)
    famC = bool(c and c5 and c6 and c7 and shape(19) == ([], [2]) and cc == 0 and cp == 0)
    assert (cnt == MAXC - 2) == (famA or famB or famC), ('who has 248460', B, n, cnt)
    assert cnt in (MAXC, MAXC - 2) or cnt <= MAXC - 4
    fam['A'] += famA; fam['B'] += famB; fam['C'] += famC
    # Proposition T3 (1), (2): the formula at the two largest structures of 17 and of 19; 248456 for every other multiset
    d17 = 0 if c7 else (1 if shape(17) == ([3, 3], []) else None); d19 = 0 if c8 else (1 if shape(19) == ([], [2]) else None)
    if c and c5 and c6 and d17 is not None and d19 is not None:
        assert cnt == MAXC - 2 * d17 - 2 * d19 - cc * (cc + 1) - 2 * cp, ('T3 (1)', B, n, cnt)
        near[(d17, d19, cc, cp)] = near.get((d17, d19, cc, cp), 0) + 1
    else:
        assert cnt <= MAXC - 6, ('T3 (2)', B, n, cnt); n_far += 1; mx_far = max(mx_far, cnt)
    # Proposition M3 (a): the admissible F_q(P; v, e) of one q are pairwise disjoint: |Z_q| = the sum of their sizes; M2 (c): the sizes
    for q, (lv, S, Ts, Us, nlive) in L.items():
        assert z[q] == sum(sz for sz, hm in pr['sizes'][q].values()), ('Z_q = the sum', q, B, n); n_eq += 1
        if any(len(u) == 1 for u in Us): assert z[q] == 0; n_u1 += 1
        for P, (size, homes) in pr['sizes'][q].items():
            if any(len(u) == 1 for u in Us): assert size == 0; continue
            assert size == zq21.F(q, [len(x) for x in Ts], [len(x) for x in Us], homes, P), ('M2 (c)', q, P, B, n)
            n_c += 1; n_c_pos += size > 0 and len(P) == 2
            if size > 0 and len(P) == 2: pairs_met[(q, P)] = pairs_met.get((q, P), 0) + 1
        key = (q, tuple(sorted((len(t) for t in Ts), reverse=True)), tuple(sorted((len(u) for u in Us), reverse=True)))
        kinds[key] = kinds.get(key, 0) + 1
    # Proposition M3 (b): every bad signing is bad at some D(P), |P| = 1 or 3, or at some q^(a_q) D(P), |P| = 0 or 2
    lev = pr['lev']
    def DP(P):
        d = 1
        for p in P: d *= p ** lev[p]
        return d
    spec = [DP(P) for P in ((3,), (5,), (7,), (3, 5, 7))]
    for q in L:
        for P in ((), (3, 5), (3, 7), (5, 7)): spec.append(q ** L[q][0] * DP(P))
    sp = np.zeros(N, bool)
    for d in spec: sp[lib21.bad_at(B, d)] = True
    assert (sp == exact).all(), ('the divisors', B, n)
    n_disj += c; n_notdisj += not c
    if any(v[0] >= 2 for v in L.values()): n_deep += 1
    if 11 in L and L[11][4] == 2:
        n_two11 += 1; assert shape(11) == ([11], []), ('(A3): the structure', B, n)
    if 11 in L and len(L[11][1]) == 2: n_k2 += 1
    assert all(v[4] == 1 for q, v in L.items() if q != 11) and all(v[4] <= 2 for v in L.values())
    if 11 in L and len(L[11][1]) == 1: n_k1 += 1
    for q in QS: tops[q] += z[q] == TOPV[q]
    n_max += cnt == MAXC
    hist[cnt // 100 * 100] = hist.get(cnt // 100 * 100, 0) + 1
print('seed %s%s, %d s: multisets of twenty-one elements in the setting M: %d (single elements of 3, 5, 7 pairwise disjoint: %d; not: %d); divisors gone through: %d; some first live level of a prime >= 11 at level 2 or 3: %d' % (sys.argv[1], (' (' + MODE + ')') if MODE else '', int(time.time() - t0), n_all, n_disj, n_notdisj, n_div, n_deep))
print('  ASSERTED in every one, divisor by divisor: the exact W = the predicted W (Proposition M1), |E_3|, |E_5|, |E_7| = 184756, 48620, 12870, the four sets disjoint, |W| = 246246 + 924 [disjoint]; the exact Z_q = the union of the admissible F_q(P; v, e) at the first live level, q = 11, 13, 17, 19 (Proposition M2 (b)); Bad = W u Z_11 u Z_13 u Z_17 u Z_19 (M2 (a)); no signing bad at a divisor (all levels live, largest prime >= 11) with a live level of a prime >= 11 that is not its first')
print('  two live levels of 11: %d multisets (then the first has structure ((11,1^10); 0): ASSERTED); one single element in the full group of 11 (structure ((2^10,1); 0)): %d multisets; two single elements there: %d; a U-piece of one element (then Z_q empty: asserted): %d cases' % (n_two11, n_k1, n_k2, n_u1))
print('  ASSERTED: |Z_q| = the sum of the sizes of the admissible F_q(P) (M3 (a); %d cases of a q with a live level); M2 (c): |F_q(P)| = the formula for %d admissible (q, P), of them %d with a pair P and a nonempty set, by (q, pair): %s; M3 (b): every bad signing is bad at some D(P), |P| = 1 or 3, or at some q^(a_q) D(P), |P| = 0 or 2' % (n_eq, n_c, n_c_pos, sorted(pairs_met.items())))
print('  ASSERTED (Lemma Z21): pairwise disjoint: |Z_11| <= 994 with equality exactly at ((11,1^10); 0) with S_3, S_5 in T_11, otherwise <= 944; |Z_13| <= 272 with equality exactly at ((9,1^12); 0) with S_3, S_5 in T_13, otherwise <= 258; always: |Z_17| = 20 exactly at ((5,1^16); 0), = 18 exactly at ((3,3,1^15); 0), otherwise one of 12, 8, 2, 0; |Z_19| = 6 exactly at ((3,1^18); 0), = 4 exactly at ((1^19); 2) with one outside class of two, otherwise 0; not disjoint: |Z_11| <= 1020, |Z_13| <= 278')
print('  how often |Z_11| = 994: %d, |Z_13| = 272: %d, |Z_17| = 20: %d, |Z_19| = 6: %d; the largest |Z_q| met: %s; when not disjoint: %s' % (tops[11], tops[13], tops[17], tops[19], zmaxseen, zmax_nd))
print('  ASSERTED (Theorem 1): count <= 248462; not disjoint: count <= 247570 (the largest met: %d); by the primes of 11, 13, 17, 19 in the modulus: count <= 247170 + the sum of 994, 272, 20, 6 over those present (not disjoint: 246246 + the sum of 1020, 278, 20, 6): (Pi, multisets, largest count met): %s' % (mx_nd, sorted((k, byPi[k], maxPi[k]) for k in byPi)))
print('  ASSERTED (Theorem 2): count = 248462 exactly when (iv) to (x) hold: met %d times; (iv), (v), (vi) together: %d times (then |Z_11 u Z_13| = 1266 - c(c+1) and W disjoint from it: asserted); (iv) to (viii): %d times (then count = 248462 - c(c+1) - 2c\': asserted), by (c, c\'): %s' % (n_max, n56, n_top4, sorted(ccs.items())))
print('  ASSERTED (Proposition T3): count = 248460 exactly in the families A, B, C (met: %s); otherwise 248462 or at most 248458' % sorted(fam.items()))
print('  ASSERTED (Proposition T3 (1), (2)): with (iv), (v), (vi), 17 at ((5,1^16); 0) or ((3,3,1^15); 0) (d17 = 0 or 1) and 19 at ((3,1^18); 0) or ((1^19); 2) in one outside class (d19 = 0 or 1): count = 248462 - 2 d17 - 2 d19 - c(c+1) - 2c\': %d multisets, by (d17, d19, c, c\'): %s; every other multiset: count <= 248456: %d multisets, the largest count met among them: %d' % (sum(near.values()), sorted(near.items()), n_far, mx_far))
print('  moduli with the further prime 23 (random residues in 2 to 21 classes; every divisor with 23 gone through as well): %d multisets' % n_23)
print('  different (prime, sizes of the larger subclasses, sizes of the outside subclasses) met at first live levels: %d' % len(kinds))
print('  counts by hundreds:', sorted(hist.items()))
