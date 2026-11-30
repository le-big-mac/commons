"""one-off edit of test20.py after the referee's report: (HU) is no hypothesis any more; the new clauses
K (Fact K and item 6 on A and A'), I20 (|S| <= |N'(A)| + |Exc(A)|), I2 (eta injective if A is a group (4,4,4,4,2)),
I6 (eta injective if no level of 5 is live for A), V5 (no live level of 5 for B), Hb with 64 and 36, Ha2 in the wider form;
the hypothesis (HS) |S| <= 544; the mode 'bx' (R16a's B_X and its like: A = A_X, P any pair of it, P' by the recipe of B_X)."""
p = 'test20.py'; s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("""    return bool((hit | ~anyb).all()), 2 * int(anyb.sum())""", """    # after the report: Fact K (sums by kind, forms, chain) and item 6 (no least divisor => bad at a top-live multiple of 5)
    tl = {e: toplive(A, e) for e in masks}; kok = True
    for e, b in masks.items():
        if e % 5 == 0 or not tl[e] or not b.any(): continue
        q = max(pp for pp, _ in lib18.ppfac(e)); sv = set(np.abs(s[b]).tolist())
        if q == 7: kok &= sv <= {14}
        elif q == 11: kok &= sv <= {4, 18} and e % 7 == 0
        elif q == 13: kok &= sv <= {6} and e % 7 == 0 and e % 11 != 0
        else: kok = False
    t15 = [e for e in masks if e % 5 != 0 and tl[e] and masks[e].any()]
    for i1 in range(len(t15)):
        for i2 in range(i1 + 1, len(t15)):
            e1, e2 = t15[i1], t15[i2]
            if e1 % e2 != 0 and e2 % e1 != 0 and (masks[e1] & masks[e2]).any(): kok = False
    noleast = anyb & ~hit; m5 = np.zeros(len(S), dtype=bool)
    for e, b in masks.items():
        if e % 5 == 0 and tl[e]: m5 |= b
    if (noleast & ~m5).any(): kok = False
    global U18X
    U18X = (2 * int(noleast.sum()), kok, live5g(A, n))
    return bool((hit | ~anyb).all()), 2 * int(anyb.sum())""")
rep("""def group44444(B, n):""", """def toplive(A, e):
    for pp, q in lib18.ppfac(e):
        grp = {}
        for b in A: grp.setdefault(b % (q // pp), set()).add(b % q)
        if not any(len(v) == pp for v in grp.values()): return False
    return True
def live5g(Ms, n):
    i = 1
    while n % 5 ** i == 0:
        grp = {}
        for b in Ms: grp.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(v) == 5 for v in grp.values()): return True
        i += 1
    return False
def group44442(Ms, n):
    i = 1
    while n % 5 ** i == 0:
        cl = Counter(b % 5 ** i for b in Ms)
        if len(cl) > 1: return sorted(cl.values()) == [2, 4, 4, 4, 4] and len(set(b % 5 ** (i - 1) for b in Ms)) == 1
        i += 1
    return False
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
def build_bx():
    a, b = rnd.sample(range(18), 2); m1, m2 = rnd.choice([(55, 91), (65, 77), (91, 55), (77, 65)]); p1, p2 = AX[a], AX[b]
    Cc = [x for t, x in enumerate(AX) if t not in (a, b)]
    q1 = crt((p1 % m1, p2 % m2), [m1, m2]); q2 = crt((p2 % m1, p1 % m2), [m1, m2])
    if rnd.random() < 0.15: q2 = rnd.randrange(5005)
    return 'bx', [crt((0, x), [3, 5005]) for x in Cc] + [crt((1, p1), [3, 5005]), crt((1, p2), [3, 5005]), crt((2, q1), [3, 5005]), crt((2, q2), [3, 5005])], 15015
def group44444(B, n):""")
rep("""    else: raise SystemExit('mode?')
""", """    elif mode == 'bx': return build_bx()
    else: raise SystemExit('mode?')
""")
rep("""cnt = 0; fails = Counter(); hyp = Counter(); mx = {}; cases = {}; kx = Counter(); N18A = None""", """cnt = 0; fails = Counter(); hyp = Counter(); mx = {}; cases = {}; kx = Counter(); N18A = None; U18X = None""")
rep("""        if not (live5(K1 + D_) or live5(K2 + D_) or live5(K1 + K2)):""", """        if live5(K1 + D_) + live5(K2 + D_) + live5(K1 + K2) <= 1:""")
rep("""multisets with C of 3-split (6,6,4) and no live level of 5 in K u D, K' u D, K u K' (clause Ha2: S'(C) empty)""", """multisets with C of 3-split (6,6,4) and a live level of 5 in at most one of K u D, K' u D, K u K' (clause Ha2, wider form: S'(C) empty)""")
rep("""multisets with C of 3-split (6,6,4) and a live level of 5 in one of the three""", """multisets with C of 3-split (6,6,4) and a live level of 5 in two or three of them""")
rep("""S'(C) when one of K u D, K' u D, K u K' has a live level of 5 (at most 18)""", """S'(C) when two or three of K u D, K' u D, K u K' have a live level of 5 (at most 18)""")
rep("""            upd(case + ': S (at most %d)' % (128 if case == 'b1' else 68), p['S'], (B, n));""", """            upd(case + ': S (at most %d)' % (64 if case == 'b1' else 36), p['S'], (B, n));""")
rep("""            if not p['S'] <= (128 if case == 'b1' else 68): bad.append('Hb')""", """            if not p['S'] <= (64 if case == 'b1' else 36): bad.append('Hb')""")
rep("""    ok1, n1 = u18(B[:18], n); ea1 = N18A; ok2, n2 = u18(B[:16] + B[18:], n); ea2 = N18A
""", """    ok1, n1 = u18(B[:18], n); ea1 = N18A; ux1 = U18X; ok2, n2 = u18(B[:16] + B[18:], n); ea2 = N18A; ux2 = U18X
    if not (ux1[1] and ux2[1]): bad.append('K')
    if not (p['S'] <= n1 + ux1[0] and p['S'] <= n2 + ux2[0]): bad.append('I20')
    if (not ux1[2] and p['etaS'] != p['S']) or (not ux2[2] and p['eta2S'] != p['S']): bad.append('I6')
    if (group44442(B[:18], n) and p['etaS'] != p['S']) or (group44442(B[:16] + B[18:], n) and p['eta2S'] != p['S']): bad.append('I2')
    if not live5g(B, n):
        kx['multisets B without a live level of 5 (clause V5)'] += 1; upd('Bad outside F0 when no level of 5 is live for B (at most 31872)', p['BAD'], (B, n)); upd('S when no level of 5 is live for B (at most 32)', p['S'], (B, n))
        if not (Y == 0 and p['NP'] == p['E'] and p['NP'] <= 128 and p['S'] <= 32 and p['BAD'] <= 31872): bad.append('V5')
    if not ux1[2] or not ux2[2]: kx["multisets with no live level of 5 for A or for A' (clause I6)"] += 1
    if group44442(B[:18], n) or group44442(B[:16] + B[18:], n): kx["multisets with A or A' one full group (4,4,4,4,2) (clause I2)"] += 1
    if ux1[0] or ux2[0]: kx["multisets where A or A' has a signing without a least divisor"] += 1; upd("signings without a least divisor in A or A' (Exc)", max(ux1[0], ux2[0]), (B, n)); upd("S when A or A' has a signing without a least divisor", p['S'], (B, n))
    if not p['injS']: kx["multisets where eta or eta' is not injective on S"] += 1; upd("S - (number of different eta), or the same for eta'", max(p['S'] - p['etaS'], p['S'] - p['eta2S']), (B, n))
    upd("S - min(N'(A), N'(A')) (positive: the conclusion of the first Lemma I20 fails)", p['S'] - min(n1, n2), (B, n))
""")
rep("""    if not (ok1 and ok2): hyp['HU'] += 1; print('HYPFAIL HU', B, n, ok1, ok2, p, st, flush=True)
    if not (p['injS'] and p['S'] <= 544 and p['S'] <= min(n1, n2)): hyp['HUc'] += 1; print('HYPFAIL HU (injectivity or |S| <= min |N\\'(A)|)', B, n, p, n1, n2, st, flush=True)""", """    if p['S'] > 544: hyp['HS'] += 1; print('HYPFAIL HS', B, n, p, n1, n2, st, flush=True)""")
open(p, 'w').write(s); print('test20.py edited after the report')
