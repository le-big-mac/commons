"""builds test22b.py from test22.py (round 1) by replacing the generator's structure of 5 and the block of clauses
under the structure of 5; test22.round1.py is the program as it ran in the first round"""
src = open('test22.round1.py', encoding='utf-8').read()

def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:60], src.count(old))
    src = src.replace(old, new)

rep('usage: test22.py MODE SEED SECONDS      MODE in a b c d mix heavy free m25 e11\n',
    'usage: test22b.py MODE SEED SECONDS      MODE in a b c d mix heavy free m25 e11 h8 h8m named\n(second round: the six lists with all sizes at most 8, with their clauses; the first round\'s program is test22.round1.py)\n')
rep('import lib22\nfrom lib22 import exactn\n', 'import lib22\nfrom lib22 import exactn\nimport tables22 as tb\n')
# ---- generator: general lists
rep("""    use11 = (mode == 'e11') or (mode in 'ab' and rng.random() < 0.25)
    m25 = (mode == 'm25')
    sub = mode
    if mode in ('mix', 'm25', 'e11'):
        sub = rng.choice(['a', 'a', 'b', 'b', 'c', 'd'])
""", """    use11 = (mode == 'e11') or (mode in 'ab' and rng.random() < 0.25)
    m25 = (mode in ('m25', 'h8m'))
    sub = mode
    if mode in ('mix', 'm25', 'e11'):
        sub = rng.choice(['a', 'a', 'b', 'b', 'c', 'd'])
    L8 = None
    if mode in ('h8', 'h8m'):
        L8 = rng.choice([(4, 2, 2, 2, 1), (4, 2, 2, 2, 1), (3, 3, 2, 2, 1), (3, 3, 2, 2, 1), (3, 3, 2, 2, 1), (3, 3, 3, 1, 1), (4, 3, 2, 1, 1), (4, 4, 1, 1, 1), (3, 2, 2, 2, 2)])
        sub = rng.choice(['I', 'I', 'I', 'II', 'split', 'split'])
""")
rep("""    elif sub == 'heavy':
        lab = place(rng.choice(HEAVY), {})
""", """    elif sub == 'heavy':
        lab = place(rng.choice(HEAVY), {})
    elif sub == 'I':
        a_ = rng.choice([c for c in range(5) if L8[c] >= 2])
        if L8 == (3, 3, 2, 2, 1) and rng.random() < 0.6:
            a_ = rng.choice([2, 3])
        lab = place(L8, {9: a_, 10: a_})
    elif sub == 'II':
        a_, b_ = rng.sample(range(5), 2)
        lab = place(L8, {9: a_, 10: b_})
    elif sub == 'split':
        s_, t_ = rng.sample(range(5), 2)
        if rng.random() < 0.6:
            big = [c for c in range(5) if L8[c] >= 3]
            if len(big) >= 2:
                s_, t_ = rng.sample(big, 2)
        sizes = list(L8)
        sizes[s_] -= 1
        sizes[t_] -= 1
        rest = [c for c, k in enumerate(sizes) for _ in range(k)]
        rng.shuffle(rest)
        it = iter(rest)
        lab = [None] * 11
        if rng.random() < 0.5:
            brokenC = rng.randrange(9)
            for s in range(11):
                if s not in (brokenC, 10):
                    lab[s] = next(it)
            lab[brokenC] = (s_, t_)
            lab[10] = (s_, t_)
        else:
            for s in range(9):
                lab[s] = next(it)
            lab[9] = (s_, t_)
            lab[10] = (s_, t_)
""")
rep("""        mod5 = 25
        six = perm5[0]
        pat = rng.choice(['one5', 'two5', 'rand', 'pairs', 'same'])
        el = [k for k in range(22) if r5[k] == six]
        rng.shuffle(el)
        hi = {}
        if pat == 'one5':
            for t, k in enumerate(el):
                hi[k] = t % 5
        elif pat == 'two5':
            for t, k in enumerate(el):
                hi[k] = min(t, 4) if t < 5 else rng.randrange(5)
        elif pat == 'rand':
            for k in el:
                hi[k] = rng.randrange(5)
        elif pat == 'pairs':
            for k in el:
                hi[k] = (k // 2) % 5
        else:
            for k in el:
                hi[k] = 0
        for k in range(22):
            r5[k] = r5[k] + 5 * hi.get(k, rng.randrange(5) if rng.random() < 0.3 else 0)
""", """        mod5 = 25
        hi = {}
        for res in set(r5):
            el = [k for k in range(22) if r5[k] == res]
            if len(el) < 5:
                continue
            pat = rng.choice(['one5', 'one5', 'five', 'five', 'five3', 'rand', 'pairs', 'same'])
            # the elements that stay when a split pair is taken away come first, so that 'five' makes them a full group
            el.sort(key=lambda k: (k >= 20, rng.random()))
            if pat == 'one5':
                for t, k in enumerate(el):
                    hi[k] = t % 5
            elif pat == 'five':
                for t, k in enumerate(el):
                    hi[k] = t if t < 5 else rng.randrange(5)
            elif pat == 'five3':
                for t, k in enumerate(el):
                    hi[k] = t if t < 5 else 0
            elif pat == 'rand':
                for k in el:
                    hi[k] = rng.randrange(5)
            elif pat == 'pairs':
                for k in el:
                    hi[k] = (k // 2) % 5
            else:
                for k in el:
                    hi[k] = 0
        for k in range(22):
            r5[k] = r5[k] + 5 * hi.get(k, rng.randrange(5) if rng.random() < 0.2 else 0)
""")
rep("    if sub == 'd' and rng.random() < 0.5:", "    if sub in ('d', 'split') and rng.random() < 0.5:")
# ---- the clauses under the structure of 5: a general block
i0 = src.index("    if s5 == (6, 4, 4, 4, 4):\n")
i1 = src.index("    else:\n        hyp(pc['S'] + 4 * xc + pc['NP'] <= 10254")
new_block = '''    if s5 in tb.LISTS:
        q5 = 5 ** i5
        size_of = {r: len(v) for r, v in cls5.items()}
        check(np.array_equal(NpB, pure | pc['_E']), 'F22 (F.3) N\\'(B) = Pure u E(B)', info)
        check(int(pure.sum()) == tb.PURE22[s5], 'F22 (F.3) |Pure minus F_0| of the list', info)
        check(pc['E'] <= 514, 'N22 |E(B)| <= 514', info)
        check(pc['NP'] <= tb.NU[s5], 'N22 (b) |N\\'(B)| <= the number of the list', info)
        rp = [p % q5 for p in P]
        rp2 = [p % q5 for p in P2]
        inside = rp[0] == rp[1]
        inside2 = rp2[0] == rp2[1]
        if inside and inside2:
            case = ('I%d' % size_of[rp[0]]) if rp[0] == rp2[0] else 'II'
        else:
            case = 'split'
        if s5 == (6, 4, 4, 4, 4):
            case = {'I4': 'a', 'I6': 'b', 'II': 'c', 'split': 'd'}[case]
        # Lemma F22 on A and A'
        NPU = {}
        for U, dU, nm in ((A, datA, 'A'), (A2, datA2, 'A\\'')):
            cu = sub_struct(U, 5, i5)
            szs = tuple(sorted(cu.values(), reverse=True))
            pu = dU['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~dU['F0']
            if len(cu) == 5 and all(x % 2 == 0 for x in szs):
                check(np.array_equal(dU['Np'], pu | dU['E']), 'F22 (F.3) N\\'(%s) = Pure u E' % nm, info)
                check(int(pu.sum()) == tb.pure(szs), 'F22 (F.3) |Pure minus F_0| for the sizes of %s' % nm, info)
                both = int((pu & dU['E']).sum())
                if szs != (4, 4, 4, 4, 4):
                    check(both == 0, 'F22 (F.3) Pure and E disjoint (twenty elements with a class of two)', info)
                else:
                    check(both <= 2, 'F22 (F.3) at most two signings in Pure and E under (4,4,4,4,4)', info)
                    mx('E(A) meets Pure(A) under (4,4,4,4,4) [number of signings]', both)
                ex_, idx_, is_ = exc_count(dU)
                if ex_:
                    check(bool(np.all((pu & dU['E'])[idx_[is_]])), 'F22 (F.3) Exc lies in Pure and E', info)
            elif len(cu) < 5 and all(x % 2 == 0 for x in szs):
                check(np.array_equal(dU['Np'], dU['E']), 'F22 (F.4) N\\'(%s) = E when a class is missed' % nm, info)
            elif len(cu) == 5:
                # two odd classes: sizes in the order of the classes of B, largest first
                order = sorted(cls5, key=lambda r: (-len(cls5[r]), r))
                u_ = tuple(cu.get(r, 0) for r in order)
                capU = tb.Li(u_) + tb.Lh(u_)
                rest = int((dU['Np'] & ~dU['E']).sum())
                check(rest <= capU, 'F22 (F.4) |N\\'(%s) minus E| <= Li + Lh' % nm, (info, u_, rest, capU))
                mx('N\\'(A) - E(A) for the sizes %s (F.4: at most %d)' % (tuple(sorted(u_, reverse=True)), capU), rest)
                NPU[nm] = 128 + capU
        # Lemma S22
        puA = datA['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~datA['F0']
        puA2 = datA2['P5'].get(i5, np.zeros(1 << 20, dtype=bool)) & ~datA2['F0']
        inP = puA[pc['_eta']] if len(S) else np.zeros(0, dtype=bool)
        inP2 = puA2[pc['_eta2']] if len(S) else np.zeros(0, dtype=bool)
        s_1 = int(inP.sum())
        s_2 = pc['S'] - s_1
        Cmiss = len(sub_struct(C, 5, i5)) < 5
        order = sorted(cls5, key=lambda r: (-len(cls5[r]), r))
        sizes_sorted = [len(cls5[r]) for r in order]
        if inside and inside2 and rp[0] == rp2[0]:
            x_ = size_of[rp[0]]
            a_ = order.index(rp[0])
            qq = tb.Q(tuple(sizes_sorted), a_)
            check(s_1 <= qq, 'S22 (I) |S_1| <= Q(s, a)', (info, s_1, qq))
            eo = int((datA['E'] & ~puA).sum())
            check(s_2 <= eo and s_2 <= 128, 'S22 (I) the others at most |E(A) minus Pure(A)| <= 128', (info, s_2, eo))
            check(pc['S'] <= qq + 128, 'S22 (I) |S| <= Q + 128', (info, pc['S']))
            if s_1:
                check(bool(np.all(pc['_sP_S'][inP] != 0)), 'S22 (I) no signing of S_1 has tau = 0', info)
            if s_2:
                e2 = pc['_eta'][~inP]
                check(len(np.unique(e2)) == len(e2), 'S22 (0) eta injective on S minus S_1', info)
            mx('%s, P u P\\' in a class of %d: S (at most %d)' % (s5, x_, qq + 128), pc['S'])
            mx('%s, P u P\\' in a class of %d: S_1 (at most %d)' % (s5, x_, qq), s_1)
            mx('%s, P u P\\' in a class of %d: S + 4 x_C' % (s5, x_), pc['S'] + 4 * xc)
            mx('%s, P u P\\' in a class of %d: x_C' % (s5, x_), pc['XW'] - 8432)
            if x_ == 4:
                check(Cmiss, 'case I4: C misses a class', info)
                check(pc['etaS'] == pc['S'] and pc['eta2S'] == pc['S'], 'S22 (I) eta, eta\\' injective on S when P u P\\' is a class of four', info)
                check(pc['S'] <= int(datA['Np'].sum()), 'S22 (I) |S| <= |N\\'(A)| when P u P\\' is a class of four', info)
                if s_1:
                    Sq = S[inP]
                    ok = np.ones(len(Sq), dtype=bool)
                    sgn = lib22.ssum(Sq, [18, 19, 20, 21])
                    ok &= np.abs(sgn) == 4
                    for r, v in cls5.items():
                        vc = [k for k in v if k < 18]
                        if vc:
                            ok &= lib22.ssum(Sq, vc) == -sgn // 2
                    check(bool(ok.all()), 'S22 (I) the pattern Q5', info)
                if s5 in ((6, 4, 4, 4, 4), (8, 4, 4, 4, 2)):
                    check(xc == 0, 'H22 (a) X_W <= 8432 when C misses a class', (info, pc['XW']))
                    check(zc <= 8432, 'H22 (a) |Z(C)| <= 8432 when C misses a class', (info, zc))
                    if nu is not None:
                        check(nu, 'H22 (a): (nu) holds when C misses a class', info)
                if s5 == (6, 6, 4, 4, 2):
                    check(zc <= 8432 + 146, 'H22 (b) |Z(C)| <= 8578 under (6,6,4,4,2) when P u P\\' is a class of four', (info, zc))
                    if splitC == (10, 4, 4):
                        check(yc <= 84, 'H22 (b) |Y(C)| <= 84 in the row (10,4,4) under (6,6,4,4,2), C missing a class of four', (info, yc))
                        mx('(6,6,4,4,2), C missing a class of four, row (10,4,4): Y(C) (at most 84)', yc)
        elif inside and inside2:
            if size_of[rp[0]] >= 4 and size_of[rp2[0]] >= 4:
                check(not bool((inP & inP2).any()), 'S22 (II) no signing of S has eta in Pure(A) and eta\\' in Pure(A\\')', info)
                eo = int((datA['E'] & ~puA).sum()) + int((datA2['E'] & ~puA2).sum())
                check(pc['S'] <= eo and pc['S'] <= 256, 'S22 (II) |S| <= |E(A) minus Pure| + |E(A\\') minus Pure| <= 256', (info, pc['S'], eo))
            else:
                check(pc['S'] <= 128, 'S22 (II) |S| <= 128 when a pair is a class of two', (info, pc['S']))
            mx('%s, P in one class, P\\' in another: S (at most 256)' % (s5,), pc['S'])
            mx('%s, P in one class, P\\' in another: S + 4 x_C' % (s5,), pc['S'] + 4 * xc)
        else:
            if not inside2:
                capS = 2 * NPU['A']
                check(pc['S'] <= 2 * int(datA['Np'].sum()) and int(datA['Np'].sum()) <= NPU['A'], 'S22 (III) |S| <= 2 |N\\'(A)|, |N\\'(A)| <= 128 + Li + Lh (P\\' split)', (info, pc['S']))
            else:
                capS = 2 * NPU['A\\'']
                check(pc['S'] <= 2 * int(datA2['Np'].sum()) and int(datA2['Np'].sum()) <= NPU['A\\''], 'S22 (III) |S| <= 2 |N\\'(A\\')|, |N\\'(A\\')| <= 128 + Li + Lh (P split)', (info, pc['S']))
            check(pc['S'] <= 2 * tb.split_worst(tuple(sizes_sorted)), 'S22 (III) |S| <= the number of the list for a split pair', (info, pc['S']))
            mx('%s, a pair over two classes: S (at most %d)' % (s5, 2 * tb.split_worst(tuple(sizes_sorted))), pc['S'])
            mx('%s, a pair over two classes: S + 4 x_C' % (s5,), pc['S'] + 4 * xc)
        check(pc['S'] + 4 * xc <= tb.M(s5), 'R22 |S| + 4 x_C <= M_s under the list', (info, pc['S'], xc, tb.M(s5)))
        check(pc['BAD'] <= tb.TOT(s5), 'R22 (ii), (iii) Bad minus F_0 <= the number of the list', (info, pc['BAD']))
        if s5 == (6, 4, 4, 4, 4):
            check(pc['BAD'] <= 123292 + 7692 + pc['E'], 'R22 (ii) Bad minus F_0 <= 130984 + |E(B)|', (info, pc['BAD']))
            if case != 'a':
                check(pc['BAD'] <= 131292, 'R22 (ii) at most 131292 when P u P\\' is not a class of four', (info, pc['BAD']))
        mx('%s, case %s: Bad minus F_0 (list at most %d)' % (s5, case, tb.TOT(s5)), pc['BAD'])
        mx('%s: Bad minus F_0 (at most %d)' % (s5, tb.TOT(s5)), pc['BAD'])
'''
src = src[:i0] + new_block + src[i1:]
open('test22b.py', 'w', encoding='utf-8').write(src)
print('written', len(src))
