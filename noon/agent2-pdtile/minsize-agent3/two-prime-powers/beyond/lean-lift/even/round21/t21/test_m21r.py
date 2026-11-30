"""Role T21.  Test of Propositions M1, M2, M3 (a), Lemma Z21 and Theorems 1, 2 in the setting M: random multisets of
twenty-one elements with the single structure at 3, 5 and 7 (at random levels), random structures at 11, 13, 17, 19;
the exact set of bad signings (lib21, by slices, every divisor of the modulus) against the set that the description
predicts (setm21.predict, which reads the multiset).  After the nineteen-element text's test_m19r.py, with the
numbers and conditions for twenty-one; new: the structure ((2^10,1); 0) of 11 and a second live level of 11.
usage: test_m21.py SEED SECONDS [top]   (top: mostly the single structures at 11, 13, 17, 19 with S_3 and S_5 in one piece)"""
import sys, time, random
import numpy as np
import lib21, setm21, zq21
from itertools import product
M = 21
def is_live(B, p, e):
    for g in lib21.classes(B, p ** (e - 1)).values():
        if len({B[t] % p ** e for t in g}) == p: return True
    return False
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); MODE = sys.argv[3] if len(sys.argv) > 3 else ''; TOP = MODE in ('top', 'over')
n_all = n_disj = n_notdisj = n_deep = n_max = n_eq = n_c = n_c_pos = n_210 = n_two11 = n_two11_live = n_struct = n_form = 0
hist = {}; zmaxseen = {11: 0, 13: 0, 17: 0, 19: 0}; tops = {11: 0, 13: 0, 17: 0, 19: 0}; kinds = {}; mx_nd = 0; jh = {}; zmax_nd = {11: 0, 13: 0}
rngx = random.Random(777); n_above = n_sets = n_fc = n_fd = n_p3 = n_1014 = n_278 = mx_over = mx_zz = 0; fam = {'a': 0, 'b': 0, 'c': 0, 'd': 0}; byPi = {}
def over_system(rng):
    """the setting M on Z_4849845 with S_5 and S_7 sharing s elements and S_3 disjoint from both; the single
    structures at 11, 13, 17, 19, mostly with the sets placed first"""
    perm = list(range(M)); rng.shuffle(perm); s = rng.choice([1, 1, 2, 3, 3, 4])
    S3 = perm[0:2]; S5 = perm[2:6]; S7 = S5[:s] + perm[6:12 - s]; un = list(dict.fromkeys(S3 + S5 + S7)); res = {}
    for p, S in ((3, S3), (5, S5), (7, S7)):
        digs = rng.sample(range(p), p); res[p] = {t: digs[0] for t in range(M)}
        for d, x in zip(digs[1:], S): res[p][x] = d
    for q in (11, 13, 17, 19):
        size = M + 1 - q; r = rng.random()
        front = un if (len(un) <= size and r < 0.7) else (S3 + S5 if (size >= 6 and r < 0.9) else [])
        pool = [x for x in perm if x not in front]; rng.shuffle(pool); T = (front + pool)[:size]
        digs = rng.sample(range(q), q); res[q] = {t: digs[0] for t in T}; k = 1
        for t in range(M):
            if t not in T: res[q][t] = digs[k]; k += 1
    ps = (3, 5, 7, 11, 13, 17, 19)
    return [lib21.crt([res[p][t] for p in ps], ps) for t in range(M)], 4849845
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 1, 2]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 1, 2]), 11: rng.choice([1, 1, 2]), 13: rng.choice([1, 1, 1, 2]), 17: rng.choice([0, 1, 1, 2]), 19: rng.choice([0, 1, 1, 1])}
    if TOP: exps = {3: 1, 5: 1, 7: 1, 11: rng.choice([1, 1, 1, 2]), 13: 1, 17: rng.choice([1, 1, 1, 0]), 19: rng.choice([1, 1, 1, 0])}
    plans = {}
    if TOP:
        disjoint = rng.random() < 0.9; plans = {q: (1, q - 1, (M + 1 - q,), ()) for q in (11, 13, 17, 19) if rng.random() < 0.85}
        if rng.random() < 0.2: plans[17] = (1, 15, (3, 3), ())
        if rng.random() < 0.2: exps[19] = 2; plans[19] = (2, 19, (), (2,))
    else:
        disjoint = rng.random() < 0.7
        if rng.random() < 0.08: plans[11] = (1, 1, (2,) * 10, ()); n_210 += 1
    B, n = setm21.build(rng, exps, disjoint=disjoint, bias=0.95 if TOP else 0.6, plans=plans, m=M)
    if MODE == 'over' and rng.random() < 0.85: B, n = over_system(rng); exps = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: 1, 19: 1}
    if exps[11] == 2 and lib21.sizes(B, 11)[0] == 11 and len(lib21.sizes(B, 11)) == 11 and rng.random() < 0.7:
        # a second live level of 11: the class of eleven modulo 11 gets eleven different second digits
        big = [t for t in range(M) if sum(1 for u in range(M) if B[u] % 11 == B[t] % 11) == 11]
        digs = list(range(11)); rng.shuffle(digs); B = list(B)
        for t, dg in zip(big, digs): B[t] = lib21.crt([B[t] % (n // 121), B[t] % 11 + 11 * dg], [n // 121, 121])
        n_two11 += 1; n_two11_live += is_live(B, 11, 1) and is_live(B, 11, 2)
    pr = setm21.predict(B, n); assert pr is not None, (B, n)
    A = lib21.signs(M); exact = np.zeros(A.shape[0], bool); Wx = exact.copy(); Zx = {q: exact.copy() for q in (11, 13, 17, 19)}
    maxexp = {}
    for d in lib21.divisors(n):
        ix = lib21.bad_at(B, d, A)
        if ix.size == 0: continue
        exact[ix] = True; fd = lib21.factor(d)
        for qq, ee in fd.items(): maxexp[qq] = max(maxexp.get(qq, 0), ee)
        if max(fd) <= 7: Wx[ix] = True
        elif all(is_live(B, p, e) for p, e in fd.items()): Zx[max(fd)][ix] = True
    assert (exact == pr['all']).all(), ('description fails', B, n)
    assert (Wx == pr['W']).all(), ('Proposition M1', B, n)
    for q in Zx: assert (Zx[q] == pr['Z'][q]).all(), ('Proposition M2 (b)', q, B, n)
    assert (exact == (Wx | Zx[11] | Zx[13] | Zx[17] | Zx[19])).all(), ('Proposition M2 (a)', B, n)
    cnt = 2 * int(exact.sum()); n_all += 1; c = pr['disjoint']
    w = 2 * int(pr['W'].sum()); assert w == 246246 + 924 * c, (B, n)
    z = {q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}
    assert z[11] <= (994 if c else 1020) and z[13] <= (272 if c else 278) and z[17] <= 20 and z[19] <= 6, (B, n, z)
    for q in z: zmaxseen[q] = max(zmaxseen[q], z[q])
    assert cnt <= 248462 and (c or cnt <= 247570), (B, n, cnt)
    if not c:
        mx_nd = max(mx_nd, cnt)
        for q in (11, 13): zmax_nd[q] = max(zmax_nd[q], z[q])
    S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]; L = pr['live']
    def single(q): return q in L and [len(t) for t in L[q][2]] == [M + 1 - q] and not L[q][3]
    c5 = single(11) and (S3 | S5) <= set(L[11][2][0])
    c6 = single(13) and (S3 | S5) <= set(L[13][2][0])
    c7 = single(17); c8 = single(19)
    j = h = None
    if c and c5 and c6:
        Y = set(L[11][2][0]) - S3 - S5; Zs = set(L[13][2][0]) - S3 - S5; j = len(Zs & Y)
        assert 2 * int((pr['Z'][11] | pr['Z'][13]).sum()) == 1266 - j * (j + 1), ('Z_11 u Z_13', B, n)
        if c7 and c8:
            h = len(set(L[19][2][0]) & Y)
            assert cnt == 248462 - j * (j + 1) - 2 * h, ('the formula of Theorem 2', B, n, cnt, j, h)
            jh[(j, h)] = jh.get((j, h), 0) + 1; n_form += 1
    allc = bool(c and c5 and c6 and c7 and c8 and j == 0 and h == 0)
    assert (cnt == 248462) == allc, ('Theorem 2', B, n, cnt)
    if c:
        assert (z[11] == 994) == bool(c5) and (z[11] == 994 or z[11] <= 944), ('(Z11)', B, n)
        assert (z[13] == 272) == bool(c6) and (z[13] == 272 or z[13] <= 258), ('(Z13)', B, n)
    assert (z[17] == 20) == bool(c7) and (z[17] == 20 or z[17] <= 18), ('(Z17)', B, n)
    assert (z[19] == 6) == bool(c8) and (z[19] == 6 or z[19] <= 4), ('(Z19)', B, n)
    for q in L:
        assert z[q] == sum(sz for sz, hm in pr.get('sizes', {}).get(q, {}).values()), ('Z_q = the sum', q, B, n)
        n_eq += 1
    lev = {p: setm21.first_split(B, n, p)[0] for p in (3, 5, 7)}
    def DP(P):
        d = 1
        for p in P: d *= p ** lev[p]
        return d
    spec = [DP(P) for P in ((3,), (5,), (7,), (3, 5, 7))]
    for q in L:
        for P in ((), (3, 5), (3, 7), (5, 7)): spec.append(q ** L[q][0] * DP(P))
    sp = np.zeros(A.shape[0], bool)
    for d in spec: sp[lib21.bad_at(B, d, A)] = True
    assert (sp == exact).all(), ('the divisors', B, n)
    for q, (lv, S, Ts, Us) in L.items():
        for P, (size, homes) in pr.get('sizes', {}).get(q, {}).items():
            assert size == zq21.F(q, [len(x) for x in Ts], [len(x) for x in Us], homes, P), ('M2 (c)', q, P, B, n)
            n_c += 1; n_c_pos += size > 0 and len(P) == 2
        if q == 11 and len(S) == 1: assert z[11] == 0, ('(2^10,1)', B, n); n_struct += 1
    # ---- added after the referees' reports
    for q in L: assert maxexp.get(q, 0) <= L[q][0], ('a signing above a_q', q, B, n)
    n_above += len(L)
    for q, (lv, S, Ts, Us) in (L.items() if rngx.random() < 0.3 else []):
        if any(len(u) == 1 for u in Us): continue
        pcs = [(t, 1) for t in Ts] + [(u, 0) for u in Us]
        for P, (size, homes) in pr.get('sizes', {}).get(q, {}).items():
            if size == 0: continue
            bset = np.zeros(A.shape[0], bool); bset[lib21.bad_at(B, q ** lv * DP(P), A)] = True
            for v in (1, -1):
                for es in product((1, -1), repeat=len(P)):
                    ok = np.ones(A.shape[0], bool)
                    for x in S: ok &= A[:, x] == v
                    for p, e in zip(P, es):
                        for x in pr['S'][p]: ok &= A[:, x] == e
                    for jj, (pc, isT) in enumerate(pcs): ok &= A[:, pc].sum(axis=1) == v * isT + sum(e * p for p, e in zip(P, es) if homes[p] == jj)
                    if ok.any(): assert not (ok & ~bset).any(), ('set by set', q, P, B, n); n_sets += 1
    assert cnt >= 246246, ('at least |W|', B, n)
    zz = 2 * int((pr['Z'][11] | pr['Z'][13]).sum())
    if not c:
        assert z[11] == 1014 or z[11] <= 1000, ('1014', B, n, z)
        assert z[13] in (278, 272) or z[13] <= 258, ('278', B, n, z)
        assert zz <= 1284 and cnt <= 247556, ('the fourth case', B, n, zz, cnt)
        mx_over = max(mx_over, cnt); mx_zz = max(mx_zz, zz); n_1014 += z[11] == 1014; n_278 += z[13] == 278
    Yq = (set(L[11][2][0]) - S3 - S5) if (c and c5) else None
    jq = len((set(L[13][2][0]) - S3 - S5) & Yq) if (c and c5 and c6) else None
    hq = len(set(L[19][2][0]) & Yq) if (c and c5 and c8) else None
    s17 = (17 in L and sorted(len(t) for t in L[17][2]) == [3, 3] and not L[17][3])
    s19 = (19 in L and not L[19][2] and [len(u) for u in L[19][3]] == [2])
    f_a = bool(c and c5 and c6 and c7 and c8 and (jq, hq) == (1, 0)); f_b = bool(c and c5 and c6 and c7 and c8 and (jq, hq) == (0, 1))
    f_c = bool(c and c5 and c6 and c8 and s17 and jq == 0 and hq == 0)
    f_d = bool(c and c5 and c6 and c7 and s19 and jq == 0 and not (set(L[19][3][0]) & Yq))
    assert (cnt == 248460) == (f_a or f_b or f_c or f_d), ('who has 248460', B, n, cnt)
    assert cnt in (248462, 248460) or cnt <= 248458, (B, n, cnt)
    fam['a'] += f_a; fam['b'] += f_b; fam['c'] += f_c; fam['d'] += f_d
    if c and c5 and c6 and c8 and s17: assert cnt == 248460 - jq * (jq + 1) - 2 * hq, ('family (c)', B, n, cnt); n_fc += 1
    if c and c5 and c6 and c7 and s19: assert cnt == 248460 - jq * (jq + 1) - 2 * len(set(L[19][3][0]) & Yq), ('family (d)', B, n, cnt); n_fd += 1
    Pi = tuple(q for q in (11, 13, 17, 19) if n % q == 0); conds = {11: c5, 13: c6, 17: c7, 19: c8}
    if c and all(conds[q] for q in Pi):
        want = 247170 + sum({11: 994, 13: 272, 17: 20, 19: 6}[q] for q in Pi) - (jq * (jq + 1) if (11 in Pi and 13 in Pi) else 0) - (2 * hq if (11 in Pi and 19 in Pi) else 0)
        assert cnt == want, ('Proposition 3 prime', Pi, B, n, cnt, want); n_p3 += 1; byPi[Pi] = byPi.get(Pi, 0) + 1
    n_disj += c; n_notdisj += not c
    if any(v[0] >= 2 for v in L.values()): n_deep += 1
    for q, v in L.items():
        key = (q, tuple(sorted((len(t) for t in v[2]), reverse=True)), tuple(sorted((len(u) for u in v[3]), reverse=True)))
        kinds[key] = kinds.get(key, 0) + 1
    tops[11] += z[11] == 994; tops[13] += z[13] == 272; tops[17] += z[17] == 20; tops[19] += z[19] == 6
    n_max += cnt == 248462
    hist[cnt // 500 * 500] = hist.get(cnt // 500 * 500, 0) + 1
print('seed %s%s, %d s: multisets of twenty-one elements in the setting M: %d (single elements of 3, 5, 7 pairwise disjoint: %d; not: %d); some structure of a prime >= 11 at level 2: %d' % (sys.argv[1], (' (' + MODE + ')') if MODE else '', int(time.time() - t0), n_all, n_disj, n_notdisj, n_deep))
print('  asserted in every one, divisor by divisor: the exact W = the predicted W (Proposition M1); the exact Z_q = the union of the admissible F_q(P; v, e) for q = 11, 13, 17, 19 (Proposition M2 (b)); Bad = W u Z_11 u Z_13 u Z_17 u Z_19 (M2 (a)); the exact set of bad signings = the predicted set')
print('  asserted in every one: |W| = 246246 + 924 [disjoint]; |Z_11| <= 994 (<= 1020 when not disjoint), |Z_13| <= 272 (<= 278 when not disjoint), |Z_17| <= 20, |Z_19| <= 6; count <= 248462, and <= 247570 when not disjoint; (Z17), (Z19) with their cases of equality and second values 18, 4; when disjoint: (Z11), (Z13) with their cases of equality and second values 944, 258')
print('  asserted: |Z_q| = the sum of the sizes of the admissible F_q(P) (%d cases of a q with a live level); |F_q(P)| = the formula of M2 (c) (%d admissible (q, P), of them %d a pair with a nonempty set); every bad signing is bad at some D(P), |P| = 1 or 3, or at some q^(a_q) D(P), |P| = 0 or 2' % (n_eq, n_c, n_c_pos))
print('  Theorem 2, asserted in every one: count = 248462 exactly when (i) to (x) hold; with (iv), (v), (vi): |Z_11 u Z_13| = 1266 - j(j+1); with (iv) to (viii): count = 248462 - j(j+1) - 2h (%d multisets; (j, h) met: %s)' % (n_form, sorted(jh.items())))
print('  the structure ((2^10,1); 0) of 11 planned: %d, found at the live level: %d (then |Z_11| = 0: asserted); a second level of 11 built: %d, both levels live: %d' % (n_210, n_struct, n_two11, n_two11_live))
print('  how often |Z_11| = 994: %d, |Z_13| = 272: %d, |Z_17| = 20: %d, |Z_19| = 6: %d; count 248462: %d; the largest |Z_q| met: %s; not disjoint: the largest count met %d, the largest |Z_11|, |Z_13| met %s' % (tops[11], tops[13], tops[17], tops[19], n_max, zmaxseen, mx_nd, zmax_nd))
print('  different (prime, sizes of the larger subclasses, sizes of the outside subclasses) met at live levels: %d' % len(kinds))
print('  counts by five hundreds:', sorted(hist.items()))
print("  added after the referees' reports, asserted in every one: no signing at any divisor with an exponent of q above a_q (%d cases of a q with a live level); every nonempty admissible F_q(P; v, e) lies in the set bad at q^(a_q) D(P) (checked in about three multisets of ten: %d sets); count >= 246246; not disjoint: |Z_11| = 1014 or <= 1000, |Z_13| = 278, 272 or <= 258, |Z_11 u Z_13| <= 1284, count <= 247556 (met: largest count %d, largest |Z_11 u Z_13| %d, |Z_11| = 1014 %d times, |Z_13| = 278 %d times)" % (n_above, n_sets, mx_over, mx_zz, n_1014, n_278))
print("  added after the referees' reports, asserted in every one: count = 248460 exactly in the four families of Proposition T2 (met: %s), otherwise 248462 or <= 248458; the count formulas of families (c) and (d) whatever j, h (%d and %d multisets); the count formula of Proposition 3' where its conditions hold (%d multisets; by Pi: %s)" % (sorted(fam.items()), n_fc, n_fd, n_p3, sorted(byPi.items())))
