"""one-off edit of test20.py (run once through cap2g.sh): the mode 'k11A' (the sub-multiset A = C u P built with a
structure of 11 that has signings of the kind 11: ((8,1^10); 0) or ((6,3,1^9); 0), single elements congruent modulo 7,
P' congruent to P modulo 77, B one full group (4,4,4,4,4) modulo 5), and the numbers of T18's Lemma N18 (a) for A and A'
(E(A) <= 32; the signings of E(A) bad at no power of 7 <= 8; one of the two sets empty)."""
p = 'test20.py'; s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("""    else: raise SystemExit('mode?')
""", """    elif mode == 'k11A': return build_k11A()
    else: raise SystemExit('mode?')
""")
rep("""def group44444(B, n):""", """def build_k11A():
    mods = [9, 5, 7, 11]; tname = rnd.choice(C664 + ['1042a', '1222a']); a3 = addresses(tname, 2)
    r3 = [a3[i // 2] for i in range(20)]
    if rnd.random() < 0.75:      # case (a): P u P' is one class modulo 5
        lab = [0, 1, 2, 3] * 4; rnd.shuffle(lab); r5 = lab + [4] * 4
    else:                        # case (b1): P and P' in two different classes
        lab = [0, 1, 2] * 4 + [3, 3, 4, 4]; rnd.shuffle(lab); r5 = lab + [3, 3, 4, 4]
    big = rnd.choice([(8,), (6, 3)]); cls = rnd.sample(range(11), 11); r0 = rnd.randrange(7); oth = [r for r in range(7) if r != r0]; rnd.shuffle(oth)
    idx = list(range(18)); rnd.shuffle(idx); r7 = [None] * 20; r11 = [None] * 20; pos = 0
    for t, sz in enumerate(big):
        pat = [r0, oth[0], oth[0]] if sz == 3 else oth[:6] if sz == 6 else rnd.choice([[r0, r0] + oth[:6], oth[:6] + [oth[0], oth[0]]])
        for r in pat: r7[idx[pos]] = r; r11[idx[pos]] = cls[t]; pos += 1
    t = len(big)
    while pos < 18: r7[idx[pos]] = r0; r11[idx[pos]] = cls[t]; t += 1; pos += 1
    assert t == 11
    for a, b in ((16, 18), (17, 19)):
        if rnd.random() < 0.8: r7[b] = r7[a]; r11[b] = r11[a]
        else: r7[b] = rnd.randrange(7); r11[b] = rnd.randrange(11)
    return tname, [crt((r3[i], r5[i], r7[i], r11[i]), mods) for i in range(20)], math.prod(mods)
def group44444(B, n):""")
rep("""    ok = np.ones(len(S), dtype=bool); anyb = g > 0; hit = np.zeros(len(S), dtype=bool)
    for e, b in masks.items(): hit |= b & (g == e)
    return bool((hit | ~anyb).all()), 2 * int(anyb.sum())""", """    ok = np.ones(len(S), dtype=bool); anyb = g > 0; hit = np.zeros(len(S), dtype=bool)
    for e, b in masks.items(): hit |= b & (g == e)
    E_ = np.zeros(len(S), dtype=bool); E7_ = E_.copy()
    for e, b in masks.items():
        if e % 5 != 0:
            E_ |= b
            if 7 ** round(math.log(e) / math.log(7)) == e: E7_ |= b
    global N18A
    N18A = (2 * int(E_.sum()), 2 * int(E7_.sum()), 2 * int((E_ & ~E7_).sum()))
    return bool((hit | ~anyb).all()), 2 * int(anyb.sum())""")
rep("""    ok1, n1 = u18(B[:18], n); ok2, n2 = u18(B[:16] + B[18:], n)
""", """    ok1, n1 = u18(B[:18], n); ea1 = N18A; ok2, n2 = u18(B[:16] + B[18:], n); ea2 = N18A
    for ea in (ea1, ea2):
        if not (ea[0] <= 32 and ea[2] <= 8 and (ea[2] == 0 or ea[1] == 0)): bad.append('N18a')
    upd('E(A) or E(A\\') (T18: at most 32)', max(ea1[0], ea2[0]), (B, n)); upd('EX(A) or EX(A\\'): signings of E bad at no power of 7 (T18: at most 8)', max(ea1[2], ea2[2]), (B, n))
    if ea1[2] > 0 or ea2[2] > 0: kx['multisets with EX(A) or EX(A\\') not empty'] += 1; upd('S when EX(A) or EX(A\\') is not empty', p['S'], (B, n)); upd('S outside Q5 when EX(A) or EX(A\\') is not empty (case a)', out5 if case == 'a' else 0, (B, n))
""")
rep("""cnt = 0; fails = Counter(); hyp = Counter(); mx = {}; cases = {}""", """cnt = 0; fails = Counter(); hyp = Counter(); mx = {}; cases = {}; kx = Counter(); N18A = None""")
rep("""    g5 = group44444(B, n); case = 'other'""", """    g5 = group44444(B, n); case = 'other'; out5 = 0""")
rep("""print('by case (a: C misses""", """print('T18 Lemma N18 (a) on A and A\\' (asserted as clause N18a):', dict(kx))
print('by case (a: C misses""")
open(p, 'w').write(s); print('test20.py edited')
# second edit: the mode 'f4' (case (b2) with the two signings of (F.4) realised: A = B \ P' has classes (4,4,4,3,3) modulo 5,
# every class of four is a transversal of four residues modulo 7 and every class of three of the three others; P' congruent to P modulo 35)
s = open(p).read()
rep("""    elif mode == 'k11A': return build_k11A()
""", """    elif mode == 'k11A': return build_k11A()
    elif mode == 'f4': return build_f4()
""")
rep("""def group44444(B, n):""", """def build_f4():
    mods = [9, 5, 7]; tname = rnd.choice(C664 + ['1042a', '1222a']); a3 = addresses(tname, 2); r3 = [a3[i // 2] for i in range(20)]
    lab = [0, 1, 2] * 4 + [3, 3, 4, 4]; rnd.shuffle(lab); r5 = lab + [3, 4, 3, 4]
    R3 = rnd.sample(range(7), 3); comp = [r for r in range(7) if r not in R3]; r7 = [None] * 20
    for t in (0, 1, 2):
        mem = [k for k in range(16) if r5[k] == t]; perm = rnd.sample(comp, 4)
        for k, r in zip(mem, perm): r7[k] = r
    for t, pk, qk in ((3, 16, 18), (4, 17, 19)):
        mem = [k for k in range(16) if r5[k] == t] + [pk]; perm = rnd.sample(R3, 3)
        for k, r in zip(mem, perm): r7[k] = r
        r7[qk] = r7[pk]
    if rnd.random() < 0.25: r7[rnd.randrange(20)] = rnd.randrange(7)
    return tname, [crt((r3[i], r5[i], r7[i]), mods) for i in range(20)], math.prod(mods)
def group44444(B, n):""")
open(p, 'w').write(s); print('test20.py edited a second time')
# third edit: (F.3) and (F.4) asserted on the two sub-multisets of eighteen elements when B is one full group (4,4,4,4,4)
s = open(p).read()
rep("""    upd('E(A) or E(A\\') (T18: at most 32)'""", """    if g5 is not None:
        q_ = 5 ** g5[0]
        for nn, ea, sub in ((n1, ea1, B[:18]), (n2, ea2, B[:16] + B[18:])):
            szs = list(Counter(b % q_ for b in sub).values())
            if len(set(z % 2 for z in szs)) == 2:
                if not nn - ea[0] <= 2: bad.append('F4')
                upd("N'(A) - E(A) for a sub-multiset of eighteen with classes of both parities (F.4: at most 2)", nn - ea[0], (B, n))
            elif len(szs) == 5:
                if not nn - ea[0] <= 512: bad.append('F3')
                upd("N'(A) - E(A) for a sub-multiset of eighteen with five even classes (F.3: at most 512)", nn - ea[0], (B, n))
    upd('E(A) or E(A\\') (T18: at most 32)'""")
open(p, 'w').write(s); print('test20.py edited a third time')
