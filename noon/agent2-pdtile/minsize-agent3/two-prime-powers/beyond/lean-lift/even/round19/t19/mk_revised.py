"""Role T19, after the referees' reports: makes test_m19r.py and test_c19r.py from test_m19.py and test_c19.py (the
programs of the runs as returned stay as they are) and gives setm19.build a parameter m (default 19)."""
def rep(s, old, new, count=1):
    assert s.count(old) == count, (old[:60], s.count(old))
    return s.replace(old, new)
s = open('setm19.py').read()
if 'm=19' not in s:
    s = rep(s, "def build(rng, exps, disjoint=True, bias=0.6, plans=None):", "def build(rng, exps, disjoint=True, bias=0.6, plans=None, m=19):")
    s = rep(s, "    m = 19; els = list(range(m)); rng.shuffle(els)", "    els = list(range(m)); rng.shuffle(els)")
    s = rep(s, "    m = len(B); assert m == 19", "    m = len(B); assert m % 2 == 1")
    open('setm19.py', 'w').write(s)
# ---------------------------------------------------------------- test_m19r.py
t = open('test_m19.py').read()
t = rep(t, "TOP = len(sys.argv) > 3 and sys.argv[3] == 'top'", "MODE = sys.argv[3] if len(sys.argv) > 3 else ''; TOP = MODE in ('top', 'mod')")
t = rep(t, "17: rng.choice([0, 1, 1, 2]), 19: rng.choice([0, 1, 1])}\n", "17: rng.choice([0, 1, 1, 2]), 19: rng.choice([0, 1, 1])}\n    if MODE == 'mod': exps.update({11: rng.choice([0, 1, 1]), 13: rng.choice([0, 1, 1]), 17: rng.choice([0, 1, 2]), 19: rng.choice([0, 1])})\n")
t = rep(t, "n_c = 0; n_c_pos = 0; n_no17 = 0\n", "n_c = 0; n_c_pos = 0; n_no17 = 0; n_eq = 0; n_fa = 0; n_fb = 0; byPi = {}; maxPi = {}\n")
anchor = "    if c and c5 and c6: assert 2 * int((pr['Z'][11] | pr['Z'][13]).sum()) == 346 - 2 * (not c8), (B, n); n_56 += 1\n"
new = anchor + '''    # ---- added after the referees' reports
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
'''
t = rep(t, anchor, new)
t = rep(t, "' (top)' if TOP else ''", "(' (' + MODE + ')') if MODE else ''")
old = "print('  in every one, divisor by divisor:"
new = '''print('  added after the reports, asserted in every one: |Z_q| = the sum of the sizes of the admissible F_q(P) (%d cases of a q with a live level); every bad signing is bad at some D(P), |P| = 1 or 3, or at some q^(a_q) D(P), |P| = 0 or 2; not pairwise disjoint: count <= 65278 and the union of the Z_q <= 356; with (iv), (v), (vi): count = 65520 + |Z_17| - 2 [(viii) fails]; count = 65524 exactly in the two families (met: (i) to (vii) without (viii) %d times; ((1^17); 2) with its two outside elements in one class, with (viii), %d times), otherwise 65526 or at most 65522; count <= 65174 + u(Pi)' % (n_eq, n_fa, n_fb))
print('  by the set Pi of the primes among 11, 13, 17, 19 that divide the modulus: (Pi, multisets, largest count met):', sorted((k, byPi[k], maxPi[k]) for k in byPi))
print('  in every one, divisor by divisor:'''
t = rep(t, old, new)
t = rep(t, 'usage: test_m19.py SEED SECONDS [top]', 'usage: test_m19r.py SEED SECONDS [top|mod]   (the version after the referees\' reports: test_m19.py with the assertions marked "added after the referees\' reports"; mod: as top, with 11, 13, 17, 19 present or absent)\n   earlier usage: test_m19.py SEED SECONDS [top]')
open('test_m19r.py', 'w').write(t)
# ---------------------------------------------------------------- test_c19r.py
c = open('test_c19.py').read()
old = "    r = rng.random()\n    if r < 0.06:\n"
new = '''    r = rng.random(); kindname = 'as before'
    if r < 0.10:
        # (added) the eighteen elements D = B less u_2 with two levels of 5: ten in one class modulo 5, in five
        # pairs modulo 25; four more pairs, each (mostly) in one class modulo 25; u_2 mostly congruent to u_1
        n = 3 * 25 * rng.choice([1, 7]); els = list(range(19)); rng.shuffle(els); u2 = els[0]; D = els[1:]; u1 = rng.choice(D)
        cls = rng.sample(range(5), 5); r25 = {}; dg = rng.sample(range(5), 5)
        for t in range(10): r25[D[t]] = cls[0] + 5 * dg[t // 2]
        for j in range(4):
            d0 = rng.randrange(5)
            for x in D[10 + 2 * j: 12 + 2 * j]: r25[x] = cls[j + 1] + 5 * (d0 if rng.random() < 0.95 else rng.randrange(5))
        r25[u2] = r25[u1] if rng.random() < 0.8 else rng.randrange(25)
        ms = [3, 25] + ([7] if n % 7 == 0 else []); z7 = rng.random() < 0.5
        B = [lib19.crt([1 if t == u1 else 2 if t == u2 else 0, r25[t]] + ([0 if z7 else rng.randrange(7)] if n % 7 == 0 else []), ms) for t in range(19)]
        kindname = 'two levels of 5 for the eighteen'
    elif r < 0.18:
        # (added) D in classes of even sizes at least two modulo 7 (no single element): (6,2^6) or (4,4,2^5)
        n = 3 * 7 * rng.choice([1, 5]); els = list(range(19)); rng.shuffle(els); u2 = els[0]; D = els[1:]; u1 = rng.choice(D)
        sizes7 = rng.choice([[6, 2, 2, 2, 2, 2, 2], [4, 4, 2, 2, 2, 2, 2]]); cls = rng.sample(range(7), 7); r7 = {}; pos = 0
        for c7, sz in zip(cls, sizes7):
            for x in D[pos:pos + sz]: r7[x] = c7
            pos += sz
        r7[u2] = r7[u1] if rng.random() < 0.8 else rng.randrange(7)
        ms = [3, 7] + ([5] if n % 5 == 0 else []); z5 = rng.random() < 0.5
        B = [lib19.crt([1 if t == u1 else 2 if t == u2 else 0, r7[t]] + ([0 if z5 else rng.randrange(5)] if n % 5 == 0 else []), ms) for t in range(19)]
        kindname = 'the eighteen in even classes of 7'
    elif r < 0.24:
        # (added) not heavy at 7 with |N_7| = 2796: classes (11,3,1^5) modulo 7; modulo 5 the eleven and one single
        # element b0 of 7 in classes (4,2,2,2,2), the seven other elements in the class of b0
        n = 3 * 5 * 7; els = list(range(19)); rng.shuffle(els); T11 = els[:11]; T3 = els[11:14]; S = els[14:]; b0 = S[0]
        cls = rng.sample(range(7), 7); r7 = {}
        for x in T11: r7[x] = cls[0]
        for x in T3: r7[x] = cls[1]
        for j, x in enumerate(S): r7[x] = cls[2 + j]
        A12 = T11 + [b0]; rng.shuffle(A12); c5 = rng.sample(range(5), 5); r5 = {}; pos = 0
        for cc, sz in zip(c5, [4, 2, 2, 2, 2]):
            for x in A12[pos:pos + sz]: r5[x] = cc
            pos += sz
        for x in T3 + S[1:]: r5[x] = r5[b0]
        r3 = {t: 0 for t in range(19)}
        if rng.random() < 0.5:
            a, b = rng.sample(range(19), 2); r3[a] = 1; r3[b] = 2
        B = [lib19.crt([r3[t], r5[t], r7[t]], [3, 5, 7]) for t in range(19)]
        kindname = 'classes (11,3,1^5) of 7 with (4,2,2,2,2) of 5'
    elif r < 0.30:
'''
c = rep(c, old, new)
c = rep(c, "    elif r < 0.28:\n", "    elif r < 0.45:\n")
c = rep(c, "    elif r < 0.66:\n", "    elif r < 0.75:\n")
c = rep(c, "    m = 19; stat['all'] += 1\n", "    m = 19; stat['all'] += 1; stat['kinds'][kindname] = stat['kinds'].get(kindname, 0) + 1\n")
c = rep(c, "'pure_levels2': 0, 'D': 0, 'deep7': 0}", "'pure_levels2': 0, 'D': 0, 'deep7': 0, 'D_nosingle7': 0, 'kinds': {}}")
c = rep(c, "'cnt_h5not7': 0, 'cnt': 0, 'deep7': 0}", "'cnt_h5not7': 0, 'cnt': 0, 'deep7': 0, 'Dq5_two_levels': 0, 'D7_nosingle': 0}")
old = "        if sum(1 for v in pd['pure5'].values() if (v & ~F0).any()) > 1: stat['pure_levels2'] += 1\n    assert d5 <= 4 * 512 and d11 <= 26 and d13 <= 8, (B, n)\n"
new = "        nlev5 = sum(1 for v in pd['pure5'].values() if (v & ~F0).any())\n        assert nlev5 <= 2, ('three levels of 5 for the eighteen', B, n)\n        if nlev5 > 1: stat['pure_levels2'] += 1; mx['Dq5_two_levels'] = max(mx['Dq5_two_levels'], d5)\n    assert d5 <= 2 * 512 and d11 <= 26 and d13 <= 8, (B, n)\n"
c = rep(c, old, new)
old = "and d7 <= 330, ('eighteen at 7', B, n)\n"
new = "and d7 <= 254, ('eighteen at 7', B, n)\n        if any(1 not in s for s, R in pd['live'][7][l]): stat['D_nosingle7'] += 1; mx['D7_nosingle'] = max(mx['D7_nosingle'], d7)\n"
c = rep(c, old, new)
c = rep(c, "assert cnt <= 65126, (B, n, cnt)", "assert cnt <= 64026, (B, n, cnt)")
c = rep(c, "assert cnt <= 64982, (B, n, cnt)", "assert cnt <= 64906, (B, n, cnt)")
old = "print('  asserted in every one: count <= 65526;"
new = '''print('  added after the reports: kinds of multisets: %s; the eighteen with two levels of 5 with signings outside sum 0: %d (asserted: never three such levels, and all levels together <= 1024); the eighteen with a full group of 7 without a single element at the first live level: %d; asserted also, in place of the numbers of the next line: the eighteen at 7 <= 254; count <= 64026 if not heavy at 5, <= 64906 if heavy at 5 and not at 7' % (sorted(stat['kinds'].items()), stat['pure_levels2'], stat['D_nosingle7']))
print('  asserted in every one: count <= 65526;'''
c = rep(c, old, new)
open('test_c19r.py', 'w').write(c)
print('made test_m19r.py, test_c19r.py')
