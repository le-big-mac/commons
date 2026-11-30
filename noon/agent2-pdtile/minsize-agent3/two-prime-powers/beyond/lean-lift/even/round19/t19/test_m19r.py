"""Role T19.  Test of Propositions M1, M2 (both directions), Lemma Z and Theorems 1, 2 in the setting M: random
multisets of nineteen elements with the single structure at 3, 5 and 7 (at random levels), random structures at
11, 13, 17, 19; the exact set of bad signings (lib19, by slices, every divisor of the modulus) against the set that
the description predicts.  usage: test_m19r.py SEED SECONDS [top|mod]   (the version after the referees' reports: test_m19.py with the assertions marked "added after the referees' reports"; mod: as top, with 11, 13, 17, 19 present or absent)
   earlier usage: test_m19.py SEED SECONDS [top]   (top: mostly the single structures at 11, 13, 17 with S_3 and S_5 in one piece)"""
import sys, time, random
import numpy as np
import lib19, setm19, zq19
def is_live(B, p, e):
    for g in lib19.classes(B, p ** (e - 1)).values():
        if len({B[t] % p ** e for t in g}) == p: return True
    return False
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); MODE = sys.argv[3] if len(sys.argv) > 3 else ''; TOP = MODE in ('top', 'mod')
n_all = 0; n_disj = 0; n_notdisj = 0; hist = {}; tops = {11: 0, 13: 0, 17: 0, 19: 0}; n_max = 0; n_deep = 0; zmaxseen = {11: 0, 13: 0, 17: 0, 19: 0}
kinds = {}; n_no8 = 0; n_56 = 0; n_278 = 0; mx_nd = 0; n_c = 0; n_c_pos = 0; n_no17 = 0; n_eq = 0; n_fa = 0; n_fb = 0; byPi = {}; maxPi = {}
while time.time() - t0 < SECS:
    exps = {3: rng.choice([1, 1, 2]), 5: rng.choice([1, 1, 2]), 7: rng.choice([1, 1, 1, 2]), 11: rng.choice([1, 1, 2]), 13: rng.choice([1, 1, 2]), 17: rng.choice([0, 1, 1, 2]), 19: rng.choice([0, 1, 1])}
    if MODE == 'mod': exps.update({11: rng.choice([0, 1, 1]), 13: rng.choice([0, 1, 1]), 17: rng.choice([0, 1, 2]), 19: rng.choice([0, 1])})
    disjoint = rng.random() < 0.7
    if TOP:
        disjoint = rng.random() < 0.9; plans = {q: (1, q - 1, (20 - q,), ()) for q in (11, 13, 17) if rng.random() < 0.85}
        B, n = setm19.build(rng, exps, disjoint=disjoint, bias=0.95, plans=plans)
    else: B, n = setm19.build(rng, exps, disjoint=disjoint)
    pr = setm19.predict(B, n); assert pr is not None, (B, n)
    # the exact sets, divisor by divisor: W (divisors built from 3, 5, 7) and Z_q (largest prime q, all levels live)
    A = lib19.signs(19); exact = np.zeros(A.shape[0], bool); Wx = exact.copy(); Zx = {q: exact.copy() for q in (11, 13, 17, 19)}
    for d in lib19.divisors(n):
        ix = lib19.bad_at(B, d, A)
        if ix.size == 0: continue
        exact[ix] = True; fd = lib19.factor(d)
        if max(fd) <= 7: Wx[ix] = True
        elif all(is_live(B, p, e) for p, e in fd.items()): Zx[max(fd)][ix] = True
    assert (exact == pr['all']).all(), ('description fails', B, n)
    assert (Wx == pr['W']).all(), ('Proposition M1', B, n)
    for q in Zx: assert (Zx[q] == pr['Z'][q]).all(), ('Proposition M2 (b)', q, B, n)
    assert (exact == (Wx | Zx[11] | Zx[13] | Zx[17] | Zx[19])).all(), ('Proposition M2 (a)', B, n)
    cnt = 2 * int(exact.sum()); n_all += 1
    w = 2 * int(pr['W'].sum()); assert w == 64922 + 252 * pr['disjoint'], (B, n)
    z = {q: 2 * int(pr['Z'][q].sum()) for q in pr['Z']}
    assert z[11] <= (272 if pr['disjoint'] else 278) and z[13] <= 76 and z[17] <= 6 and z[19] <= 2, (B, n, z)
    if z[11] > 272: n_278 += 1
    for q in z: zmaxseen[q] = max(zmaxseen[q], z[q])
    zu = pr['Z'][11] | pr['Z'][13] | pr['Z'][17] | pr['Z'][19]
    assert 2 * int(zu.sum()) <= (352 if pr['disjoint'] else 362), (B, n)
    assert cnt <= 65526 and (pr['disjoint'] or cnt <= 65284), (B, n, cnt)
    if not pr['disjoint']: mx_nd = max(mx_nd, cnt)
    # Theorem 2: the eight conditions, read from the multiset
    S3, S5, S7 = pr['S'][3], pr['S'][5], pr['S'][7]; L = pr['live']; c = pr['disjoint']
    c5 = 11 in L and [len(t) for t in L[11][2]] == [9] and not L[11][3] and (S3 | S5) <= set(L[11][2][0])
    c6 = 13 in L and [len(t) for t in L[13][2]] == [7] and not L[13][3] and (S3 | S5) <= set(L[13][2][0])
    c7 = 17 in L and [len(t) for t in L[17][2]] == [3] and not L[17][3]
    c8 = bool(c5 and c6 and not ((set(L[13][2][0]) - S3 - S5) & set(L[11][2][0])))
    allc = bool(c and c5 and c6 and c7 and c8)
    assert (cnt == 65526) == allc, ('Theorem 2', B, n, cnt)
    # Lemma Z: who has the largest values, and the second values
    if c:
        assert (z[11] == 272) == bool(c5) and (z[11] == 272 or z[11] <= 258), ('(Z11)', B, n)
        assert (z[13] == 76) == bool(c6) and (z[13] == 76 or z[13] <= 70), ('(Z13)', B, n)
        assert 2 * int((pr['Z'][11] | pr['Z'][13] | pr['Z'][19]).sum()) <= 346, ('(Zu)', B, n)
    assert (z[17] == 6) == bool(c7) and (z[17] == 6 or z[17] <= 4), ('(Z17)', B, n)
    assert (z[19] == 2) == (19 in L), ('(Z19)', B, n)
    if c and c5 and c6 and c7 and not c8: assert cnt == 65524, (B, n, cnt); n_no8 += 1
    if c and c5 and c6: assert 2 * int((pr['Z'][11] | pr['Z'][13]).sum()) == 346 - 2 * (not c8), (B, n); n_56 += 1
    # ---- added after the referees' reports
    # the admissible F_q(P; v, e) of one q are pairwise disjoint: |Z_q| = the sum of their sizes
    for q in L:
        assert z[q] == sum(sz for sz, hm in pr.get('sizes', {}).get(q, {}).values()), ('Z_q = the sum', q, B, n)
        n_eq += 1
    # the divisors: every bad signing is bad at some D(P), |P| = 1 or 3, or at some q^(a_q) D(P), |P| = 0 or 2
    lev = {p: setm19.first_split(B, n, p)[0] for p in (3, 5, 7)}
    def DP(P):
        d = 1
        for p in P: d *= p ** lev[p]
        return d
    spec = [DP(P) for P in ((3,), (5,), (7,), (3, 5, 7))]
    for q in L:
        for P in ((), (3, 5), (3, 7), (5, 7)): spec.append(q ** L[q][0] * DP(P))
    sp = np.zeros(A.shape[0], bool)
    for d in spec: sp[lib19.bad_at(B, d, A)] = True
    assert (sp == exact).all(), ('the divisors', B, n)
    # not pairwise disjoint: at most 65278, the union of the Z_q at most 356
    if not c: assert cnt <= 65278 and 2 * int(zu.sum()) <= 356, ('fourth case', B, n, cnt)
    # with (iv), (v), (vi): count = 65520 + |Z_17| - 2 [(viii) fails]; who has 65524
    if c and c5 and c6: assert cnt == 65520 + z[17] - 2 * (not c8), ('the formula under (iv), (v), (vi)', B, n, cnt)
    fam_a = bool(c and c5 and c6 and c7 and not c8)
    fam_b = bool(c and c5 and c6 and c8 and 17 in L and not L[17][2] and [len(u) for u in L[17][3]] == [2])
    assert (cnt == 65524) == (fam_a or fam_b), ('who has 65524', B, n, cnt)
    assert cnt in (65526, 65524) or cnt <= 65522
    n_fa += fam_a; n_fb += fam_b
    # by modulus: the set Pi of the primes among 11, 13, 17, 19 that divide the modulus
    Pi = tuple(q for q in (11, 13, 17, 19) if n % q == 0)
    if 11 in Pi and 13 in Pi: u = 346 + 6 * (17 in Pi)
    elif 11 in Pi: u = 272 + 6 * (17 in Pi)
    else: u = 76 * (13 in Pi) + 6 * (17 in Pi) + 2 * (19 in Pi)
    assert cnt <= 65174 + u, ('by modulus', Pi, B, n, cnt)
    byPi[Pi] = byPi.get(Pi, 0) + 1; maxPi[Pi] = max(maxPi.get(Pi, 0), cnt)
    # Proposition M2 (c): the size of each admissible F_q(P) against the formula (zq19.F)
    for q, (lv, S, Ts, Us) in L.items():
        for P, (size, homes) in pr.get('sizes', {}).get(q, {}).items():
            assert size == zq19.F(q, [len(x) for x in Ts], [len(x) for x in Us], homes, P), ('M2 (c)', q, P, B, n)
            n_c += 1; n_c_pos += size > 0 and len(P) == 2
    if exps[17] == 0: assert cnt <= 65520, ('Proposition 3, prime to 17', B, n); n_no17 += 1
    if pr['disjoint']: n_disj += 1
    else: n_notdisj += 1
    if any(v[0] >= 2 for v in pr['live'].values()): n_deep += 1
    for q, v in pr['live'].items():
        key = (q, tuple(sorted((len(t) for t in v[2]), reverse=True)), tuple(sorted((len(u) for u in v[3]), reverse=True)))
        kinds[key] = kinds.get(key, 0) + 1
    if z[11] == 272: tops[11] += 1
    if z[13] == 76: tops[13] += 1
    if z[17] == 6: tops[17] += 1
    if z[19] == 2: tops[19] += 1
    if cnt == 65526: n_max += 1
    hist[cnt // 100 * 100] = hist.get(cnt // 100 * 100, 0) + 1
print('seed %s%s, %d s: multisets in the setting M: %d (single elements of 3, 5, 7 pairwise disjoint: %d; not: %d); some structure of a prime >= 11 at level 2: %d' % (sys.argv[1], (' (' + MODE + ')') if MODE else '', int(time.time() - t0), n_all, n_disj, n_notdisj, n_deep))
print('  added after the reports, asserted in every one: |Z_q| = the sum of the sizes of the admissible F_q(P) (%d cases of a q with a live level); every bad signing is bad at some D(P), |P| = 1 or 3, or at some q^(a_q) D(P), |P| = 0 or 2; not pairwise disjoint: count <= 65278 and the union of the Z_q <= 356; with (iv), (v), (vi): count = 65520 + |Z_17| - 2 [(viii) fails]; count = 65524 exactly in the two families (met: (i) to (vii) without (viii) %d times; ((1^17); 2) with its two outside elements in one class, with (viii), %d times), otherwise 65526 or at most 65522; count <= 65174 + u(Pi)' % (n_eq, n_fa, n_fb))
print('  by the set Pi of the primes among 11, 13, 17, 19 that divide the modulus: (Pi, multisets, largest count met):', sorted((k, byPi[k], maxPi[k]) for k in byPi))
print('  in every one, divisor by divisor: the exact W = the predicted W (Proposition M1); the exact Z_q = the union of the admissible F_q(P; v, e) for q = 11, 13, 17, 19 (Proposition M2 (b)); Bad = W u Z_11 u Z_13 u Z_17 u Z_19 (M2 (a)); (Z17), (Z19) with their cases of equality (second value 4); when S_3, S_5, S_7 are pairwise disjoint: (Z11), (Z13) with their cases of equality and second values 258, 70, and |Z_11 u Z_13 u Z_19| <= 346')
print('  Proposition M2 (c): |F_q(P)| = the formula, asserted for %d admissible (q, P), of them %d with a pair P and a nonempty set; modulus prime to 17: %d multisets, count <= 65520 asserted' % (n_c, n_c_pos, n_no17))
print('  in every one: the exact set of bad signings = the predicted set; |W| = 64922 + 252 [disjoint]; |Z_11| <= 272 (<= 278 when not disjoint), |Z_13| <= 76, |Z_17| <= 6, |Z_19| <= 2; the union of the Z_q <= 352 (<= 362 when not disjoint); count <= 65526, and <= 65284 when not disjoint')
print('  not disjoint: |Z_11| above 272 (then 278 at most: asserted): %d times; the largest count met when not disjoint: %d' % (n_278, mx_nd))
print('  how often |Z_11| = 272: %d, |Z_13| = 76: %d, |Z_17| = 6: %d, |Z_19| = 2: %d; count 65526: %d; the largest |Z_q| met: %s' % (tops[11], tops[13], tops[17], tops[19], n_max, zmaxseen))
print('  Theorem 2: count = 65526 exactly when the eight conditions hold (asserted in every multiset); conditions (iv), (v), (vi) together: %d times (then |Z_11 u Z_13| = 346, or 344 without (viii): asserted); all but (viii): %d times (then 65524: asserted)' % (n_56, n_no8))
print('  different (prime, sizes of the larger subclasses, sizes of the outside subclasses) met at live levels: %d' % len(kinds))
print('  counts by hundreds:', sorted(hist.items()))
