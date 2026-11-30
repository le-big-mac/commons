"""one-off edit: rows1422.py, third version -> fourth version (assertions (13) to (17); modes deep and p11)"""
p = 'rows1422.py'; s = open(p).read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a)); s = s.replace(a, b)
rep("def anal(A, n):", "def anal(A, n, keep=False):")
rep("    Nv = np.zeros(len(S), dtype=bool); II = Nv.copy(); III = Nv.copy()\n    for d in lib18.divisors(n):\n        v = v3(d)\n        if j0 is None and v > 0: continue",
    "    Nv = np.zeros(len(S), dtype=bool); II = Nv.copy(); III = Nv.copy(); per = {}\n    for d in lib18.divisors(n):\n        v = v3(d)\n        if j0 is None and v > 0: continue")
rep("        b = lib18.bad_at(A, d, S)\n        if v == 0: Nv |= b", "        b = lib18.bad_at(A, d, S)\n        if keep: per[d] = b\n        if v == 0: Nv |= b")
rep("    return dict(j0=j0, cl=cl, N=Nv, II=II, III=III, F0=F0, S=S)", "    return dict(j0=j0, cl=cl, N=Nv, II=II, III=III, F0=F0, S=S, per=per)")
rep("    an = anal(B, n); j0 = an['j0']; cl = an['cl']", "    an = anal(B, n, keep=True); j0 = an['j0']; cl = an['cl']")
rep("    o['heavy'] = None\n", "    check4(B, n, an, ac, o, kc, kp, kq, eq)\n    o['heavy'] = None\n")
new = r'''
XT14 = {(14,): 0, (13, 1): 0, (12, 2): 308, (12, 1, 1): 330, (11, 3): 468, (11, 2, 1): 0, (10, 4): 240, (10, 3, 1): 276, (9, 5): 570, (9, 4, 1): 254, (9, 3, 2): 428,
        (8, 6): 316, (8, 5, 1): 260, (8, 4, 2): 556, (8, 3, 3): 448, (7, 7): 462, (7, 6, 1): 280, (7, 5, 2): 360, (7, 4, 3): 528, (6, 6, 2): 562, (6, 5, 3): 492, (6, 4, 4): 566, (5, 5, 4): 530}
def uniq(rows):
    return 0 if len(rows) == 0 else np.unique(rows, axis=0).shape[0]
def check4(B, n, an, ac, o, kc, kp, kq, eq):
    """fourth version: (13) the injectivity of eta and eta' on S itself; (14) (*) of Lemma W for every epsilon of W, every d at which it is
    bad and every g | e; no epsilon of W bad at d with v_3(d) < j_1, nor = j_1 for a C of two classes; (15) the three cases of Lemma W one by one;
    (16) case (i) by the 3-split of C (the second referee's section 5) and the class of ten; (17) Remark R'' (672 and 8966 outside (4,4,4,4,2))"""
    j0 = an['j0']; F0 = an['F0']; A18 = an['S']
    iC = [k for k in range(18) if B[k] % 3 ** j0 == kc]; iP = [k for k in range(18) if B[k] % 3 ** j0 == kp]; iQ = [k for k in range(18) if B[k] % 3 ** j0 == kq]
    Sm = an['II'] & ~F0 & ~eq & ~an['N']
    if Sm.any():
        rows = A18[Sm]; full = np.vstack([rows, -rows])
        NV['(13) injectivity itself: multisets with S not empty'] += 1
        assert uniq(full[:, iC + iP]) == len(full) and uniq(full[:, iC + iQ]) == len(full), ('(13) injectivity itself', B, n, o)
    S1m = an['II'] & ~F0 & ~eq
    if S1m.any():
        rows = A18[S1m]; full = np.vstack([rows, -rows])
        if uniq(full[:, iC + iP]) < len(full): NV['(13) eta is NOT injective on S\' (T18\'s S\'): multisets'] += 1
    Wm = an['III'] & ~F0 & ~an['N']
    Cl = [B[k] for k in iC]; j1 = ac['j0']; sp = o['splitC']
    c1 = []; c2 = []; c3 = []; call = []
    if Wm.any():
        NV['(14) (*): multisets with W not empty'] += 1
        assert j1 is not None, ('(14) W not empty and C without a split', B, n, o)
        if sp == (10, 2, 2):
            ck = sorted(ac['cl'], key=lambda c: -ac['cl'][c]); pos = {k: t for t, k in enumerate(iC)}
            i10 = [pos[k] for k in iC if B[k] % 3 ** j1 == ck[0]]; iq1 = [pos[k] for k in iC if B[k] % 3 ** j1 == ck[1]]; iq2 = [pos[k] for k in iC if B[k] % 3 ** j1 == ck[2]]
        for d, bd in an['per'].items():
            v = v3(d)
            if v <= j0: continue
            m = Wm & bd
            if not m.any(): continue
            assert v >= j1 and (v > j1 or len(sp) == 3), ('(14) too low', B, n, o, d)
            e = d // 3 ** v; cr = A18[m][:, iC].astype(np.int64); call.append(cr)
            for g in lib18.divisors(e):
                if g == 1: assert (cr.sum(axis=1) != 0).all(), ('(14) (*) at 1', B, n, o, d)
                else:
                    V = lib18.elem_vecs(Cl, g); assert np.any(cr @ V != 0, axis=1).all(), ('(14) (*)', B, n, o, d, g)
            NV['(14) (*): pairs (multiset, d) checked'] += 1
            if sp == (10, 2, 2):
                if v == j1:
                    s10 = cr[:, i10].sum(axis=1); s1 = cr[:, iq1].sum(axis=1); s2 = cr[:, iq2].sum(axis=1); e3 = (s10 == s1) & (s1 == s2)
                    c1.append(cr[e3]); c2.append(cr[~e3])
                else: c3.append(cr)
        allc = np.vstack(call); allc = np.vstack([allc, -allc]); xw = uniq(allc); o['XW'] = xw
        assert o['W'] <= 4 * xw, ('(15) W <= 4 X_W', B, n, o)
        if sp == (10, 2, 2):
            def full(lst):
                if not lst: return np.zeros((0, 14), dtype=np.int64)
                a = np.vstack(lst); return np.unique(np.vstack([a, -a]), axis=0)
            f1 = full(c1); f2 = full(c2); f3 = full(c3); o['case1'] = len(f1); o['caseY'] = len(f2); o['case3'] = len(f3)
            NV['(15) the three cases: multisets'] += 1
            assert len(f1) <= 420 and len(f3) <= 152, ('(15) cases 1, 3', B, n, o)
            assert len(f2) <= min(o['nQ'], o['nQ2']), ('(15) case 2', B, n, o)
            if len(f2):
                assert uniq(f2[:, i10 + iq1]) == len(f2) and uniq(f2[:, i10 + iq2]) == len(f2), ('(15) theta injective on Y', B, n, o)
                NV['(15) case (2): multisets with Y not empty'] += 1; NV['(15) largest |Y| met'] = max(NV['(15) largest |Y| met'], len(f2))
                if len(f2) == min(o['nQ'], o['nQ2']): NV['(15) case (2) met: |Y| = m_Q > 0'] += 1
            if len(f3): assert uniq(f3[:, i10]) <= 38, ('(15) case 3, the class of ten', B, n, o)
            NV['(15) largest case (1) met'] = max(NV['(15) largest case (1) met'], len(f1)); NV['(15) largest case (3) met'] = max(NV['(15) largest case (3) met'], len(f3))
            assert xw <= 572 + o['excs'], ('(15) X_W', B, n, o)
        else:
            assert xw <= XT14[sp], ('(16) X_W by the 3-split of C', B, n, o); NV['(16) X_W <= the number of its 3-split: multisets'] += 1
    # (16) case (i) by the 3-split of C, and the class of ten
    if sp != (10, 2, 2):
        xb = XT14.get(sp, 0) if sp is not None else 0
        assert o['BAD'] <= 6006 + 136 + 4 * xb + 544, ('(16) case (i) by split', B, n, o)
        key = sp if sp in ((9, 5), (6, 4, 4), (6, 6, 2), (8, 4, 2)) else 'other'
        NV['(16) largest BAD met, C of 3-split %s' % (key,)] = max(NV['(16) largest BAD met, C of 3-split %s' % (key,)], o['BAD'])
        assert key != 'other' or o['BAD'] <= 8806, ('(16) other splits', B, n, o)
    else:
        ck = sorted(ac['cl'], key=lambda c: -ac['cl'][c]); C10 = [b for b in Cl if b % 3 ** j1 == ck[0]]; j2 = None; jj = j1 + 1
        while n % 3 ** jj == 0:
            cc = Counter(b % 3 ** jj for b in C10)
            if len(cc) > 1: j2 = jj; break
            jj += 1
        s10 = None if j2 is None else tuple(sorted(cc.values(), reverse=True)); o['split10'] = s10
        if s10 != (6, 2, 2):
            NV['(16) C10 not of 3-split (6,2,2): multisets'] += 1; NV['(16) largest BAD met, C10 not (6,2,2)'] = max(NV['(16) largest BAD met, C10 not (6,2,2)'], o['BAD'])
            assert o['W'] <= 2256 + 4 * o['excs'] and o['BAD'] <= 8942, ('(16) the class of ten', B, n, o)
    o['lev'] = j0; NV['split level %d: multisets' % j0] += 1
def r2check(B, n, o):
    """(17) Remark R'': called when the heavy structure is known"""
    if o['heavy'] != (4, 4, 4, 4, 2):
        assert o['BAD'] <= 8966, ('(17) 8966 outside (4,4,4,4,2)', B, n, o); NV['(17) largest BAD met outside (4,4,4,4,2)'] = max(NV['(17) largest BAD met outside (4,4,4,4,2)'], o['BAD'])
        if o['splitC'] == (10, 2, 2):
            t = o['S'] + 4 * o['excs'] + o['NP']; assert t <= 672, ('(17) 672', B, n, o); NV['(17) largest S + 4 m_Q + NP met outside (4,4,4,4,2)'] = max(NV['(17) largest S + 4 m_Q + NP met outside (4,4,4,4,2)'], t)
    if o['heavy'] == (6, 4, 4, 2, 2) and o['splitC'] == (10, 2, 2) and o.get('place', ('',))[0] == 'in' and o['place'][3] and o['place'][1] == (6,):
        NV['(17) (6,4,4,2,2), both pairs in the class of six: multisets'] += 1; NV['(17) largest S met there (at most 80)'] = max(NV['(17) largest S met there (at most 80)'], o['S'])
        assert o['S'] <= 80, ('(17) 80', B, n, o)
'''
rep("NV = Counter()\n", "NV = Counter()\n" + new)
rep("    if o['heavy'] != (4, 4, 4, 4, 2):\n        NV['NP <= 512 outside (4,4,4,4,2): largest met']", "    r2check(B, n, o)\n    if o['heavy'] != (4, 4, 4, 4, 2):\n        NV['NP <= 512 outside (4,4,4,4,2): largest met']")
# modes
rep("seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)", "seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)\nMODE = sys.argv[4] if len(sys.argv) > 4 else 'usual'     # usual | deep (split levels 2 and 3) | p11 (11 or 13 beside 3^k, 5, 7)")
rep("    k3 = rng.choice([2, 3, 4, 4, 5]); j0 = 1 if rng.random() < 0.8 or k3 < 3 else 2; n3 = 3 ** k3",
    "    k3 = rng.choice([2, 3, 4, 4, 5]); j0 = 1 if rng.random() < 0.8 or k3 < 3 else 2\n    if MODE == 'deep': k3 = rng.choice([4, 5, 5, 6]); j0 = rng.choice([2, 3, 3])\n    if MODE == 'p11': k3 = rng.choice([3, 4, 4]); j0 = 1\n    n3 = 3 ** k3")
rep("    if rng.random() < 0.06 and len(mods) < 3:\n        q = rng.choice([11, 13]); mods.append(q); res.append([rng.randrange(3) if rng.random() < 0.7 else rng.randrange(q) for _ in range(18)])",
    """    if MODE == 'p11':
        q = rng.choice([11, 13]); h = rng.random(); idx = list(range(16)) if rng.random() < 0.7 else rng.sample(range(18), 16); rq = [rng.randrange(q) for _ in range(18)]
        if rng.random() < 0.5 and all(len(u) == 2 for u in units): idx = [b for u in rng.sample(units, 8) for b in u]
        if h < 0.6:                       # the structure of the proofs on sixteen of the elements: (6,1^10) of 11 or (4,1^12) of 13
            big = 6 if q == 11 else 4
            for t, b in enumerate(idx): rq[b] = 0 if t < big else t - big + 1
            if q == 11 and rng.random() < 0.7 and 7 in mods:
                r7 = res[mods.index(7)]
                for t, b in enumerate(idx): r7[b] = t + 1 if t < 6 else 0
            if q == 13 and 5 in mods:
                r5 = res[mods.index(5)]
                for t, b in enumerate(idx): r5[b] = t + 1 if t < 4 else 0
        elif h < 0.85: rq = [rng.randrange(3) for _ in range(18)]
        mods.append(q); res.append(rq)
    elif rng.random() < 0.06 and len(mods) < 3:
        q = rng.choice([11, 13]); mods.append(q); res.append([rng.randrange(3) if rng.random() < 0.7 else rng.randrange(q) for _ in range(18)])""")
rep("    if len(sys.argv) > 3:\n", "    if len(sys.argv) > 3 and sys.argv[3] != '-':\n")
rep("    print('largest values met: %s' % dict(mx))", "    print('mode %s; largest values met: %s' % (MODE, dict(mx)))")
rep("    print('assertions (5) to (8) of the second version, numbers of multisets to which each applied: %s' % dict(NV))", "    print('assertions (5) to (17), numbers of multisets to which each applied and largest values met: %s' % dict(sorted(NV.items())))")
rep("usage: rows1422.py SEED SECONDS [extra file]", """ fourth version (the third is rows1422.v3.py), added after the three referees' reports (function check4):
 (13) eta and eta' are injective on S itself (Lemma I), by counting the different restrictions                         [Lemma I]
 (14) for every epsilon of W and every d = 3^j e at which it is bad: c = epsilon|C is bad at no g | e ((*) of Lemma W);
      j >= j_1, and j > j_1 if C has two classes                                                                        [Lemma W]
 (15) |W| <= 4 X_W with X_W counted; for C of 3-split (10,2,2) the three cases one by one: (1) <= 420, (2) |Y| <= min(nQ, nQ')
      and theta injective on Y for Q and for Q', (3) <= 152 with at most 38 signings of the class of ten; X_W <= 572 + m_Q   [Lemma W]
 (16) for the other C: X_W <= the number of its 3-split and BAD <= 6006 + 136 + 4 X + 544 by its 3-split (8966, 8950, 8934, 8910, others 8806);
      for C of 3-split (10,2,2) with a class of ten not of 3-split (6,2,2): W <= 2256 + 4 m_Q and BAD <= 8942           [Remark T]
 (17) if B is not one full group (4,4,4,4,2) at level 1 or 2 of 5: BAD <= 8966, and S + 4 m_Q + NP <= 672 for C of 3-split (10,2,2);
      S <= 80 for (6,4,4,2,2) with both pairs in the class of six                                                       [Remark R'']
usage: rows1422.py SEED SECONDS [extra file or -] [usual|deep|p11]""")
open(p, 'w').write(s)
print('patched')
