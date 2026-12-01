"""U20, after the referees' reports: adds to exc20.py, nh22.py and tab7.py the assertions for the statements added after the reports
(the programs as returned are kept as *.as-returned.py)."""
def rep(s, old, new, cnt=1):
    assert s.count(old) == cnt, (old[:60], s.count(old)); return s.replace(old, new)
# ---------------- exc20.py
s = open('exc20.py').read()
s = rep(s, "    assert ((nleast == 1) == (nmins == 1)).all()\n", "    assert ((nleast == 1) == (nmins == 1)).all()\n    AFTER = True\n")
s = rep(s, "        assert all(max(primes(d15[w])) in (7, 11, 13) and d15[w] % 7 == 0 for w in set(wl[has15].tolist())), ('(E) kinds', A, n)\n",
"""        assert all(max(primes(d15[w])) in (7, 11, 13) and d15[w] % 7 == 0 for w in set(wl[has15].tolist())), ('(E) kinds', A, n)
        assert all(set(primes(d15[w])) != {7, 11, 13} for w in set(wl[has15].tolist())), ('Statement 11 (a): the least divisor prime to 15 has two primes at most', A, n)
    # ---- ADDED AFTER THE REPORTS: the first referee's E1 to E5 with (Y), (Y2) and Lemma Z (Statements 11 and 12 of the text)
    live = {}
    for p_, q_ in cnt22.ppfac(n):
        a_ = 0
        while q_ % p_ == 0: q_ //= p_; a_ += 1
        live[p_] = set(cnt22.live_levels(A, p_, a_))
    def expo(d, p_):
        a_ = 0
        while d % p_ == 0: d //= p_; a_ += 1
        return a_
    alllive = [all(expo(dl[i], p_) in live[p_] for p_ in pr[i]) for i in range(k)]
    FORMS = [{5}, {7}, {5, 7}, {7, 11}, {5, 11}, {7, 13}, {5, 13}, {5, 17}]
    formok = np.array([pr[i] in FORMS for i in range(k)], dtype=bool)
    assert not (mins & ~formok[None, :]).any(), ('Statement 11 (c): the forms of the minimal divisors', A, n)
    assert (nmins <= 2).all(), ('Statement 12: at most two minimal divisors', A, n)
    for i in range(k):
        if pr[i] == {7, 11, 13} and alllive[i]: assert not (Xs[:, i] == 1).any(), ('Statement 11 (a): 13 7 11 with live levels', A, n, dl[i])
        if len(pr[i]) == 2 and 5 in pr[i] and max(pr[i]) >= 11 and expo(dl[i], max(pr[i])) in live[max(pr[i])]:
            rows = Xs[:, i] == 1
            assert np.isin(sm[rows], {11: (4, 6, 16), 13: (8, 18), 17: (12,)}[max(pr[i])]).all(), ('Statement 11 (d): the sums at q^l 5^k', A, n, dl[i])
            st['after: signings bad at some q^l 5^k, q = 11, 13, 17, level l live (half count, one for each divisor)'] += int(rows.sum())
    idx_ = {d: i for i, d in enumerate(dl)}
    for i in range(k):
        for j in range(i + 1, k):
            di, dj = dl[i], dl[j]
            for p_ in pr[i]:
                ti = di // p_ ** expo(di, p_)
                for q_ in pr[j]:
                    if ti == dj // q_ ** expo(dj, q_):
                        both = (Xs[:, i] == 1) & (Xs[:, j] == 1)
                        if both.any():
                            assert ti > 1 and (Xs[both, idx_[ti]] == 1).all(), ('Statement 11 (b): (Y), (Y2)', A, n, di, dj, ti)
                            st['after: signings bad at both divisors of a pair p^i t, q^j t, and then at t (half count, one for each pair)'] += int(both.sum())
            for a_i, b_j in ((i, j), (j, i)):
                if pr[a_i] == {5, 7} and len(pr[b_j]) == 2 and 5 in pr[b_j] and max(pr[b_j]) in (11, 13) and expo(dl[a_i], 5) != expo(dl[b_j], 5) and alllive[a_i] and alllive[b_j]:
                    st['after: Lemma Z: pairs of divisors 7^a 5^k, q^b 5^k2, k != k2, all levels live (one for each multiset)'] += 1
                    st['after: Lemma Z: signings bad at one divisor of such a pair (half count)'] += int(((Xs[:, a_i] == 1) | (Xs[:, b_j] == 1)).sum())
                    assert not ((Xs[:, a_i] == 1) & (Xs[:, b_j] == 1)).any(), ('Lemma Z', A, n, dl[a_i], dl[b_j])
    TYPES = {(frozenset({frozenset({5}), frozenset({7, 13})}), 20), (frozenset({frozenset({5, 11}), frozenset({7, 13})}), 6), (frozenset({frozenset({5, 13}), frozenset({7, 11})}), 18)}
""")
s = rep(s, "        minkinds[(mm, int(sm[s]), 'bad at a power of 5' if has5[s] else 'at none')] += 1\n",
"""        minkinds[(mm, int(sm[s]), 'bad at a power of 5' if has5[s] else 'at none')] += 1
        assert (frozenset(frozenset(primes(d)) for d in mm), int(sm[s])) in TYPES, ('Statement 12: the three types', A, n, mm, int(sm[s]))
""")
s = rep(s, "    assert ne <= 120, ('Exc <= 120', A, n, ne)\n", "    assert ne <= 120, ('Exc <= 120', A, n, ne)\n    assert ne <= 26, ('Statement 12: Exc <= 26', A, n, ne)\n    if s5 not in H20: assert npr + ne <= 1932, ('Statement 12: 1932', A, n, npr, ne)\n")
s = rep(s, "    for n, A, name in NAMED[:2]:\n        r = check(A, n); print(name, n, A, \"N' =\", r[0], 'Exc =', r[1], 'classes', gen20.describe(A, n))\n",
"""    for n, A, name in NAMED[:2] + NAMED2:
        r = check(A, n); print(name, n, A, "N' =", r[0], 'Exc =', r[1], 'classes', gen20.describe(A, n))
    assert check(NAMED2[0][1], 5005) == (90, 12) and check(NAMED2[1][1], 5005) == (2074, 2)
""")
s = rep(s, "if MODE == 'named':\n    for n, A, name in NAMED", """NAMED2 = [(5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430], "the first referee's multiset with |Exc| = 12 (R16a's A_X with two more copies of 3430)"),
          (5005, [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288], "the first referee's multiset with |N'| = 2074 and |Exc| = 2 (R16a's Remark E20' with classes (4,4,4,4,4) modulo 5)")]
def zq():
    \"\"\"ADDED AFTER THE REPORTS.  Two live levels of 5 beside 7 and q = 11 or 13 (modulo 121 or 169 in a third of the draws, with pairs outside the
    full group), with a planned signing bad at q^l * 5 and not at 5: anchors of one sign v in the class 0 modulo 5 (second digits free, so that
    level 2 of 5 is live inside it), tB subclasses of four elements of sign -v in the four other classes modulo 5, P pairs of opposite signs
    inside classes modulo 5 (joined to anchors, or outside the full group of q); modulo 7: random, in threes, or the elements of sign v of
    the class 0 modulo 25 in seven classes (towards a signing bad at 7 * 25).  Returns (n, A).\"\"\"
    q = rng.choice([11, 13]); sq = rng.random() < 0.35
    tB, P = rng.choice([(1, 3), (3, 0)]) if q == 11 else (1, 2)
    v = rng.choice([1, -1]); nanch = q - tB; nout = rng.randrange(0, P + 1) if sq else 0; els = []
    for t in range(nanch): els.append([v, 5 * (rng.randrange(5) if t >= 6 or rng.random() < 0.3 else 0), t])
    for t in range(tB):
        for c in range(1, 5): els.append([-v, c + 5 * rng.randrange(5), nanch + t])
    for j in range(P):
        c = rng.randrange(5); tgt = ('out', j) if j < nout else rng.randrange(nanch)
        els.append([1, c + 5 * rng.randrange(5), tgt]); els.append([-1, c + 5 * rng.randrange(5), tgt])
    assert len(els) == M
    Q = q * q if sq else q; zd = [rng.randrange(q) for _ in range(P + 1)]; rq = []
    for sg, r25, tgt in els:
        if isinstance(tgt, tuple): rq.append((1 + tgt[1]) % q + q * zd[tgt[1]])
        else: rq.append(q * tgt if sq else tgt)
    u = rng.random()
    if u < 0.35: r7 = [rng.randrange(7) for _ in range(M)]
    elif u < 0.6: pm = rng.sample(range(M), M); r7 = [0] * M; [r7.__setitem__(b, t // 3) for t, b in enumerate(pm)]
    else:
        w = rng.choice([1, -1]); r7 = [rng.randrange(7) for _ in range(M)]; c7 = 0
        for b, (sg, r25, tgt) in enumerate(els):
            if sg == w and r25 == 0 and c7 < 7: r7[b] = c7; c7 += 1
    if rng.random() < 0.1: b = rng.randrange(M); els[b][1] = rng.randrange(25)
    mods = [25, 7, Q]; n = 25 * 7 * Q
    return n, [gen20.crt([els[b][1], r7[b], rq[b]], mods) for b in range(M)]
if MODE == 'named':
    for n, A, name in NAMED""")
s = rep(s, "        if MODE == 'two5':\n", "        if MODE == 'zq':\n            n, A = zq(); check(A, n); continue\n        if MODE == 'two5':\n")
s = rep(s, "       | climb (a search for a large |Exc|, from planned multisets)\"\"\"", "       | climb (a search for a large |Exc|, from planned multisets)\n       | zq (ADDED AFTER THE REPORTS: two live levels of 5 beside 7 and 11 or 13, also with 121 or 169)\nAFTER THE REPORTS every run also asserts, for every signing of N': Statement 11 (the forms of the minimal divisors; no divisor\n13^c 7^l 11^a with live levels; (Y), (Y2) for every pair of divisors of the modulus; the sums at q^l 5^k), Statement 12 (at most two\nminimal divisors, of the three types; Lemma Z; |Exc| <= 26; |N'| + |Exc| <= 1932 outside H20).\"\"\"")
open('exc20.py', 'w').write(s)
# ---------------- nh22.py
s = open('nh22.py').read()
s = rep(s, "import cnt22, build22, gen20\n", "import cnt22, build22, gen20\nfrom math import comb\n")
s = rep(s, "    assert NPc <= 6000, ('10: 6000', B, n, NPc, res)\n", """    assert NPc <= 6000, ('10: 6000', B, n, NPc, res)
    # ---- ADDED AFTER THE REPORTS: the second referee's E1 to E5 and Theorem E (Statements 13 and 14 of the text)
    assert NPc <= 4614, ('Statement 14 (Theorem E): 4614', B, n, NPc, res)
    if N7 > 2540:
        st['after: Statement 13: N7 > 2540'] += 1; assert N5 == 0 and NPc <= 3864, ('Statement 13', B, n, N7, N5, NPc)
    if N5 > 0: st['after: largest N7 when N5 > 0'] = max(st['after: largest N7 when N5 > 0'], N7)
    a5 = 0
    while n % 5 ** (a5 + 1) == 0: a5 += 1
    lev = {}
    for i in range(1, a5 + 1):
        groups = {}
        for b in B: groups.setdefault(b % 5 ** (i - 1), Counter())[b % 5 ** i] += 1
        lev[i] = (sorted([tuple(sorted(c.values(), reverse=True)) for c in groups.values() if len(c) == 5], reverse=True),
                  sorted([x for c in groups.values() if len(c) < 5 for x in c.values()], reverse=True), sorted(Counter(b % 5 ** i for b in B).values(), reverse=True))
    i0 = next((i for i in range(1, a5 + 1) if (bs[5 ** i] & ~F0).any()), None)
    def sets_at(i):
        NP_ = np.zeros_like(F0); PA_ = np.zeros_like(F0); HI_ = np.zeros_like(F0)
        for d in bs:
            if d == 1: continue
            NP_ |= bs[d]
            if d % 5 != 0 or d == 5 ** i: PA_ |= bs[d]
            if d % 5 ** (i + 1) == 0: HI_ |= bs[d]
        return NP_ & ~F0, PA_ & ~F0, HI_ & ~F0
    for i in range(1, a5 + 1):
        full, rest, allcl = lev[i]
        if len(full) == 2 and not rest and all(x % 2 for g in full for x in g) and full != [(13, 1, 1, 1, 1), (1, 1, 1, 1, 1)]:
            NP_, PA_, HI_ = sets_at(i); st['after: E2: two odd full groups that are all of B'] += 1
            assert (NP_ == PA_).all() and NPc <= 3286, ('E2', B, n, full, NPc)
            st["after: E2: largest N'"] = max(st["after: E2: largest N'"], NPc)
    if i0 is not None:
        full, rest, allcl = lev[i0]
        if len(full) == 1 and all(x % 2 == 0 for x in full[0]) and full[0][0] + full[0][-1] <= 12:
            st['after: E3: one even full group at the lowest level, largest + least size <= 12'] += 1
            for j in range(1, i0): assert not lev[j][0], ('E3 (a)', B, n, i0, j)
            NP_, PA_, HI_ = sets_at(i0)
            assert not (NP_ & ~PA_ & ~HI_).any(), ('E3 (b)', B, n, full, rest)
            p1 = 1; p0 = 1
            for x in allcl: p1 *= comb(x, x // 2) + {10: 2, 12: 8}.get(x, 0); p0 *= comb(x, x // 2)
            hi = 2 * int((NP_ & HI_ & ~PA_).sum())
            if max(allcl) <= 12: assert hi <= p1 - p0, ('E3: the signings at higher levels', B, n, full, rest, hi, p1 - p0)
            st['after: E3: largest number at the higher levels (outside Pure and A)'] = max(st['after: E3: largest number at the higher levels (outside Pure and A)'], hi)
            st["after: E3: largest N'"] = max(st["after: E3: largest N'"], NPc)
        if full == [(11, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and rest == [2]:
            NP_, PA_, HI_ = sets_at(i0); st['after: E4: (1^5), (11,1^4) and two'] += 1
            assert (NP_ == PA_).all() and NPc <= 1848 + 514, ('E4', B, n, NPc)
            st["after: E4: largest N'"] = max(st["after: E4: largest N'"], NPc)
        if full == [(1, 1, 1, 1, 1), (1, 1, 1, 1, 1)] and sum(rest) == 12:
            if rest == [12]:
                NP_, PA_, HI_ = sets_at(i0); st['after: E5: (1^5), (1^5) and one class of twelve'] += 1
                assert (NP_ == PA_).all() and NPc <= 1848 + 514, ('E5 one class', B, n, NPc)
                st["after: E5 (one class): largest N'"] = max(st["after: E5 (one class): largest N'"], NPc)
            else:
                p5 = 2 * int((bs[5 ** i0] & ~F0).sum()); st['after: E5: (1^5), (1^5) and twelve in several classes'] += 1
                assert p5 <= 1008, ('E5 several classes', B, n, p5)
                st['after: E5 (several classes): largest number at 5^i'] = max(st['after: E5 (several classes): largest number at 5^i'], p5)
""")
s = rep(s, "def five2(force=None):\n", """def e22():
    \"\"\"ADDED AFTER THE REPORTS: the structures of the second referee's E2 to E5 at the second level of 5: 'e2' two odd full groups that are all
    of B; 'e3' one even full group with largest + least size at most 12 and the other elements in even classes elsewhere (among them a class
    of ten or twelve; with 125 that class a full group (2,2,2,2,2) or (4,2,2,2,2) one level up); 'e4' (1^5), (11,1^4) and a class of two;
    'e5' (1^5), (1^5) and twelve others in one class or in several even classes.\"\"\"
    mods = rng.choice([[25, 7], [25, 7], [25, 7, 11], [125, 7], [125, 7], [25, 11]])
    kind = rng.choice(['e2', 'e2', 'e3', 'e3', 'e3', 'e4', 'e5', 'e5']); cls5 = rng.sample(range(5), 5)
    def grp(c, sizes):
        perm = rng.sample(range(5), 5); out = []
        for t, x in enumerate(sizes): out += [c + 5 * perm[t]] * x
        return out
    def oddsizes(m):
        p = [1] * 5
        for _ in range((m - 5) // 2): p[0 if rng.random() < 0.6 else rng.randrange(5)] += 2
        return p
    if kind == 'e2':
        a = rng.choice([5, 7, 9, 11, 13, 15, 17]); r = grp(cls5[0], oddsizes(a)) + grp(cls5[1], oddsizes(22 - a))
    elif kind == 'e3':
        H, others = rng.choice([((2, 2, 2, 2, 2), [12]), ((2, 2, 2, 2, 2), [10, 2]), ((4, 2, 2, 2, 2), [10]), ((10, 2, 2, 2, 2), [4]), ((10, 2, 2, 2, 2), [2, 2]), ((10, 4, 2, 2, 2), [2]),
                                ((4, 4, 2, 2, 2), [8]), ((4, 4, 2, 2, 2), [4, 4]), ((6, 4, 2, 2, 2), [6]), ((6, 6, 2, 2, 2), [2, 2]), ((8, 4, 2, 2, 2), [4]), ((4, 4, 4, 4, 2), [2, 2]),
                                ((2, 2, 2, 2, 2), [6, 6]), ((2, 2, 2, 2, 2), [8, 4]), ((6, 2, 2, 2, 2), [8]), ((4, 4, 4, 4, 4), [2])])
        r = grp(cls5[0], H)
        for j, x in enumerate(others): r += [cls5[1 + (j if rng.random() < 0.7 else 0)] + 5 * rng.randrange(5)] * x
    elif kind == 'e4':
        r = grp(cls5[0], (11, 1, 1, 1, 1)) + grp(cls5[1], (1, 1, 1, 1, 1)) + [cls5[2] + 5 * rng.randrange(5)] * 2
    else:
        r = grp(cls5[0], (1, 1, 1, 1, 1)) + grp(cls5[1], (1, 1, 1, 1, 1))
        if rng.random() < 0.5: r += [cls5[2] + 5 * rng.randrange(5)] * 12
        else:
            for x in rng.choice([[10, 2], [8, 4], [6, 6], [6, 4, 2], [4, 4, 4]]): r += [cls5[2 + rng.randrange(2)] + 5 * rng.randrange(5)] * x
    assert len(r) == 22
    if mods[0] == 125:
        top, cnt_ = Counter(r).most_common(1)[0]
        if cnt_ in (10, 12) and rng.random() < 0.8:
            dig = [j // 2 for j in range(10)] if cnt_ == 10 else [0, 0] + [j // 2 for j in range(10)]
            it = iter(dig); r = [x + 25 * next(it) if x == top else x for x in r]
        else:
            u = rng.random(); r = [x + 25 * (0 if u < 0.5 else rng.randrange(5)) for x in r]
    lists = [r]
    for q in mods[1:]: lists.append(res7_blocks() if q == 7 else other(q))
    if rng.random() < 0.08:
        j = rng.randrange(22); t = rng.randrange(len(mods)); lists[t][j] = rng.randrange(mods[t])
    return build22.build(lists, mods)
def five2(force=None):
""")
s = rep(s, "        elif MODE == 'five2': B, n = five2()\n", "        elif MODE == 'five2': B, n = five2()\n        elif MODE == 'e22': B, n = e22()\n")
s = rep(s, "        if u < 0.3: B, n = seven()\n", "        if u < 0.2: B, n = seven()\n        elif u < 0.35: B, n = e22()\n")
s = rep(s, "if MODE == 'named':\n    for name, lists, mods in NAMED:\n", """NAMED.append(("ADDED AFTER THE REPORTS: the second referee's multiset with 4066 (Statement 10 (v)): the multiset on Z_875 above with one residue modulo 11 for each of its eleven pairs",
              [[25 * (j // 2) for j in range(10)] + [5] * 4 + [10, 10, 15, 15, 20, 20] + [1, 1], [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2 + [5] * 2 + [6] * 2, [t // 2 for t in range(22)]], [125, 7, 11]))
if MODE == 'named':
    B, n = build22.build(NAMED[-1][1], NAMED[-1][2]); assert n == 9625 and check(B, n)['Nprime'] == 4066
    for name, lists, mods in NAMED:
""")
s = rep(s, "usage: nh22.py SEED SECONDS MODE     MODE = five | seven | five2 | blocks | named | climb (a search among the multisets that are not heavy)", """ (after) ADDED AFTER THE REPORTS, asserted in every run from then on: Statement 13 (if |N_7 minus F_0| > 2540: |N_5 minus F_0| = 0 and
        |N'| <= 3864); the second referee's E2 (two odd full groups that are all of B, not (13,1^4) with (1^5): N' = Pure_i + A as sets,
        |N'| <= 3286), E3 (one even full group at the lowest level with a signing, largest + least size <= 12: no lower level live; every
        signing of N' at 5^i, at a divisor prime to 5 or at a divisor with a higher power of 5; the number of the last at most the bound),
        E4, E5; Statement 14 (Theorem E): |N'| <= 4614 if B is not heavy.  New family e22 (the structures of E2 to E5).
usage: nh22.py SEED SECONDS MODE     MODE = five | seven | five2 | e22 | blocks | named | climb (a search among the multisets that are not heavy)""")
open('nh22.py', 'w').write(s)
# ---------------- tab7.py
s = open('tab7.py').read()
s = rep(s, "print('all assertions hold')", """# ---- (6) ADDED AFTER THE REPORTS: the numbers of Statement 13 and the case list of Statement 14 (Theorem E)
t7 = sorted(tool1(7, False).values(), reverse=True)[:2]; t12 = max(tool1(12, False).values()); t15 = sorted(set(tool1(15, True).values()), reverse=True)[:2]; t17 = sorted(set(tool1(17, True).values()), reverse=True)[:3]
nf12 = max(Z(a) * Z(12 - a) for a in range(2, 11, 2))
print('(6) one level of 5, Tool 1: seven elements (sum 0 included), the two largest: %s; twelve elements with a full group (sum 0 included): at most %d; twelve elements, no full group, two classes: at most %d; fifteen elements (sum not 0), the two largest: %s; seventeen elements (sum not 0), the three largest: %s' % (t7, t12, nf12, t15, t17))
assert t7 == [6, 4] and t12 == 104 and nf12 == 504 and t15 == [924, 756] and t17 == [3432, 2772, 2520]
print('    2540 / 3 = %.2f; 3 * 924 = %d; 3432 + 432 = %d' % (2540 / 3, 3 * 924, 3432 + 432))
def caseE(ch, R):
    even = [all(r % 2 == 0 for r in g) for g in ch]
    if len(ch) == 1:
        g = ch[0]
        if not even[0]: return 'one odd full group (the number of other elements is odd: no signing)'
        if R == 0: return 'heavy'
        if g[0] + g[-1] <= 12: return 'E3'
        return '(v) for (12,2,2,2,2)'
    key = tuple(sorted(ch, reverse=True))
    if len(ch) == 2 and R == 0 and not any(even): return '(vi)' if key == ((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)) else 'E2'
    if key == ((11, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and R == 2: return 'E4'
    if key == ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)) and R == 12: return 'E5'
    return 'left'
from collections import Counter as _C
cases = _C(caseE(ch, R) for (ch, R) in t22); mx = {}
for (ch, R), v in t22.items(): mx[caseE(ch, R)] = max(mx.get(caseE(ch, R), 0), v)
print('    the 197 structures by the case of Statement 14 (number of structures; largest number of Tool 1):', sorted((c, cases[c], mx[c]) for c in cases))
assert sum(cases.values()) == 197 and cases['(v) for (12,2,2,2,2)'] == 1 and t22[(((12, 2, 2, 2, 2),), 2)] == 3168 and mx['one odd full group (the number of other elements is odd: no signing)'] == 0
assert mx['left'] <= 1512 and mx['E2'] <= 2772 and all(len(ch) >= 2 for (ch, R) in t22 if caseE(ch, R) == 'left')
def tbound(ch, R):
    g = ch[0]; best = 0
    def evp(total, cap):
        if total == 0: yield (); return
        for f in range(min(cap, total), 0, -2):
            for rest in evp(total - f, f): yield (f,) + rest
    for p in evp(R, R):
        p1 = 1; p0 = 1
        for x in list(g) + list(p): p1 *= Z(x) + {10: 2, 12: 8}.get(x, 0); p0 *= Z(x)
        best = max(best, p1 - p0)
    return best
e3 = sorted([(v + tbound(ch, R) + 514, v, tbound(ch, R), ch, R) for (ch, R), v in t22.items() if caseE(ch, R) == 'E3'], reverse=True)
print('    E3: Tool 1 + the bound for the higher levels + 514, from the top: %s' % '; '.join('(%s; %d): %d + %d + 514 = %d' % (show(ch[0]), R, v, tb, tot) for tot, v, tb, ch, R in e3[:6]))
assert e3[0][0] == 4614 and e3[1][0] <= 4354 + 0 and all(tb <= 256 for tot, v, tb, ch, R in e3)
print('    the largest: E2: %d + 514 = %d; E4: %d + 514 = %d; E5: %d + 514 = %d; left: %d + 2540 + 432 = %d' % (mx['E2'], mx['E2'] + 514, mx['E4'], mx['E4'] + 514, mx['E5'], mx['E5'] + 514, mx['left'], mx['left'] + 2540 + 432))
assert mx['E4'] == 1848 and mx['E5'] == 1848 and mx['left'] + 2540 + 432 <= 4614
print('all assertions hold')""")
open('tab7.py', 'w').write(s)
print('patched')
