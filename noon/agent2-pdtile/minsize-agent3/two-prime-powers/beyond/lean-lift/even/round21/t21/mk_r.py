"""Role T21, after the referees' reports.  Writes test_m21r.py and test_c21r.py from test_m21.py and test_c21.py:
the programs as they were, with the assertions that the reports ask for or that the added statements need."""
def rep(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:60]); return s.replace(old, new)
s = open('test_m21.py').read()
s = rep(s, 'import lib21, setm21, zq21\n', 'import lib21, setm21, zq21\nfrom itertools import product\n')
s = rep(s, "TOP = MODE == 'top'", "TOP = MODE in ('top', 'over')")
s = rep(s, 'while time.time() - t0 < SECS:\n', '''rngx = random.Random(777); n_above = n_sets = n_fc = n_fd = n_p3 = n_1014 = n_278 = mx_over = mx_zz = 0; fam = {'a': 0, 'b': 0, 'c': 0, 'd': 0}; byPi = {}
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
''')
s = rep(s, "        disjoint = rng.random() < 0.9; plans = {q: (1, q - 1, (M + 1 - q,), ()) for q in (11, 13, 17, 19) if rng.random() < 0.85}\n", "        disjoint = rng.random() < 0.9; plans = {q: (1, q - 1, (M + 1 - q,), ()) for q in (11, 13, 17, 19) if rng.random() < 0.85}\n        if rng.random() < 0.2: plans[17] = (1, 15, (3, 3), ())\n        if rng.random() < 0.2: exps[19] = 2; plans[19] = (2, 19, (), (2,))\n")
s = rep(s, "    B, n = setm21.build(rng, exps, disjoint=disjoint, bias=0.95 if TOP else 0.6, plans=plans, m=M)\n", "    B, n = setm21.build(rng, exps, disjoint=disjoint, bias=0.95 if TOP else 0.6, plans=plans, m=M)\n    if MODE == 'over' and rng.random() < 0.85: B, n = over_system(rng); exps = {3: 1, 5: 1, 7: 1, 11: 1, 13: 1, 17: 1, 19: 1}\n")
s = rep(s, "    for d in lib21.divisors(n):\n        ix = lib21.bad_at(B, d, A)\n        if ix.size == 0: continue\n        exact[ix] = True; fd = lib21.factor(d)\n", "    maxexp = {}\n    for d in lib21.divisors(n):\n        ix = lib21.bad_at(B, d, A)\n        if ix.size == 0: continue\n        exact[ix] = True; fd = lib21.factor(d)\n        for qq, ee in fd.items(): maxexp[qq] = max(maxexp.get(qq, 0), ee)\n")
s = rep(s, "    n_disj += c; n_notdisj += not c\n", '''    # ---- added after the referees' reports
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
''')
s += '''print("  added after the referees' reports, asserted in every one: no signing at any divisor with an exponent of q above a_q (%d cases of a q with a live level); every nonempty admissible F_q(P; v, e) lies in the set bad at q^(a_q) D(P) (checked in about three multisets of ten: %d sets); count >= 246246; not disjoint: |Z_11| = 1014 or <= 1000, |Z_13| = 278, 272 or <= 258, |Z_11 u Z_13| <= 1284, count <= 247556 (met: largest count %d, largest |Z_11 u Z_13| %d, |Z_11| = 1014 %d times, |Z_13| = 278 %d times)" % (n_above, n_sets, mx_over, mx_zz, n_1014, n_278))
print("  added after the referees' reports, asserted in every one: count = 248460 exactly in the four families of Proposition T2 (met: %s), otherwise 248462 or <= 248458; the count formulas of families (c) and (d) whatever j, h (%d and %d multisets); the count formula of Proposition 3' where its conditions hold (%d multisets; by Pi: %s)" % (sorted(fam.items()), n_fc, n_fd, n_p3, sorted(byPi.items())))
'''
open('test_m21r.py', 'w').write(s)
t = open('test_c21.py').read()
t = rep(t, "        out['N'][ix] = True\n        if d == 1: continue\n        fd = lib21.factor(d)\n", "        out['N'][ix] = True\n        if d == 1: continue\n        fd = lib21.factor(d)\n        if live.get(7) and fd.get(7, 0) > min(live[7]) and fd[7] in live[7]: out.setdefault('deep7any', Z.copy())[ix] = True\n")
t = rep(t, "while time.time() - t0 < SECS:\n", "CAP7 = dict(zip(tab21.FURTHER, (256, 384, 384, 256))); mx7 = {k: 0 for k in tab21.FURTHER}; mxout = 0; n_out = n_in = n_any = 0; nmod = {7: 0, 5: 0, 3: 0}\nwhile time.time() - t0 < SECS:\n")
t = rep(t, "        assert sz[7] <= 13006 and (heavy7 or sz[7] <= 10398), ('(B7)', B, n, sz[7])\n", "        dany = pc.get('deep7any'); nda = 2 * int(dany.sum()) if dany is not None else 0\n        if nda:\n            key7 = live[7][l][0]; assert len(live[7][l]) == 1 and key7 in CAP7 and nda <= CAP7[key7], ('Lemma L21, any cofactor prime to 3', B, n, nda, key7)\n            mx7[key7] = max(mx7[key7], nda); n_any += 1\n        assert sz[7] <= 13006 and (heavy7 or sz[7] <= 10398), ('(B7)', B, n, sz[7])\n")
t = rep(t, "    stat['split'][split] = stat['split'].get(split, 0) + 1\n", "    stat['split'][split] = stat['split'].get(split, 0) + 1\n    if split == (19, 1, 1) and heavy5 and heavy7: assert cnt >= 246246, ('the setting M', B, n, cnt); n_in += 1\n    else: assert cnt <= 246038, ('outside the setting M', B, n, cnt); mxout = max(mxout, cnt); n_out += 1\n    if n % 7: assert cnt <= 246038; nmod[7] += 1\n    if n % 5: assert cnt <= 245886; nmod[5] += 1\n    if n % 3: assert cnt <= 62838; nmod[3] += 1\n")
t += '''print("  added after the referees' reports, asserted in every one: further levels of 7 with ANY cofactor prime to 3: signings only in the four structures of Lemma L21 and at most 256, 384, 384, 256 there (with signings: %d times; largest met by structure: %s); outside the setting M: count <= 246038 (%d multisets, largest %d); in it: count >= 246246 (%d); modulus prime to 7: count <= 246038 (%d multisets), prime to 5: <= 245886 (%d), prime to 3: <= 62838 (%d)" % (n_any, [(k, mx7[k]) for k in tab21.FURTHER], n_out, mxout, n_in, nmod[7], nmod[5], nmod[3]))
'''
open('test_c21r.py', 'w').write(t)
print('written')
