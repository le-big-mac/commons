"""one-off: test_o21b.py also asserts the columns II and III of the rows (Lemma S21) one by one"""
s = open('test_o21b.py').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("def pieces(B, n, with3=False):", "def pieces(B, n, with3=False, j0=None):")
rep("out = {'N': Z.copy(), 'pure5': {}, 'live': live, 'L7': {}, 'Lq': {}, 'all': Z.copy()}", "out = {'N': Z.copy(), 'pure5': {}, 'live': live, 'L7': {}, 'Lq': {}, 'all': Z.copy(), 'II': Z.copy(), 'III': Z.copy()}")
rep("""        if d % 3 == 0: continue
""", """        if d % 3 == 0:
            v3 = f[3] if d % 3 ** f[3] == 0 else max(k for k in range(1, f[3] + 1) if d % 3 ** k == 0)
            if j0 is not None and v3 == j0: out['II'][ix] = True
            if j0 is not None and v3 > j0: out['III'][ix] = True
            continue
""")
rep("""    pc = pieces(B, n, with3=True); exact = pc['all']; cnt = 2 * int(exact.sum())""", """    fs0 = setm19.first_split(B, n, 3) if n % 3 == 0 else None
    pc = pieces(B, n, with3=True, j0=fs0[0] if fs0 else None); exact = pc['all']; cnt = 2 * int(exact.sum())""")
rep("""        assert cnt <= N + II + III and 2 * int((exact & ~pc['N']).sum()) <= II + III, ('row', split, B, n)
""", """        assert cnt <= N + II + III and 2 * int((exact & ~pc['N']).sum()) <= II + III, ('row', split, B, n)
        nII = 2 * int(pc['II'].sum()); nIIo = 2 * int((pc['II'] & ~pc['N']).sum()); nIII = 2 * int(pc['III'].sum())
        assert (exact == (pc['N'] | pc['II'] | pc['III'])).all(), ('Lemma T', B, n)
        assert nIII <= III and (nIIo <= II if len(split) <= 2 else nII <= II), ('columns of the row', split, B, n, nII, nIIo, nIII)
        if II and nII / II > mx['II_ratio'][0]: mx['II_ratio'] = (round(nII / II, 3), split, nII, II)
        if III and nIII / III > mx['III_ratio'][0]: mx['III_ratio'] = (round(nIII / III, 3), split, nIII, III)
        if cnt / (N + II + III) > mx['row_ratio'][0]: mx['row_ratio'] = (round(cnt / (N + II + III), 3), split, cnt, N + II + III)
""")
rep("""mx = {'cnt_c133': 0,""", """mx = {'II_ratio': (0, None), 'III_ratio': (0, None), 'row_ratio': (0, None), 'cnt_c133': 0,""")
rep("""for a 3-split other than (19,1,1): count <= its row and |Bad outside N| <= II + III;""", """for a 3-split other than (19,1,1): count <= its row, |Bad outside N| <= II + III, Bad = N with II and III, |III| <= the column III, |II| <= the column II (|II outside N| = 0 in the rows of at most two classes);""")
rep("""            assert d7 <= 756 and nprime <= 876 and cnt <= 245760, ('Lemma C21 (b)', B, n, d7, nprime, cnt)
""", """            assert d7 <= 756 and nprime <= 876 and cnt <= 245760, ('Lemma C21 (b)', B, n, d7, nprime, cnt)
            if rng.random() < 0.15:          # Lemma C21 (b) for every b
                stat['c133_allb'] += 1; cl13 = [c for c in lib19.classes(B, 7 ** l7).values() if len(c) == 13][0]
                for t in range(m):
                    Dt = [B[u] for u in range(m) if u != t]; pt = pieces(Dt, n)
                    a5 = bool(pt['live'].get(5)) and bool(pt[5].any()); a7 = 2 * int(pt[7].sum()) if pt['live'].get(7) else 0
                    npt = 2 * int((pt['N'] & ~F0).sum())
                    assert not a5 and a7 <= 756 and (a7 == 0 or t in cl13) and npt <= 876, ('Lemma C21 (b), every b', B, n, t, a5, a7, npt)
                    mx['D7_allb'] = max(mx['D7_allb'], a7); mx['ND_allb'] = max(mx['ND_allb'], npt)
""")
rep("""stat = {'c133': 0,""", """stat = {'c133_allb': 0, 'c133': 0,""")
rep("""mx = {'II_ratio': (0, None),""", """mx = {'D7_allb': 0, 'ND_allb': 0, 'II_ratio': (0, None),""")
rep("""print('  the largest met:',""", """print('  Lemma C21 (b) for every b: %d multisets of that structure, each with all twenty-one D = B less b (asserted: N_5(D) empty, |N_7(D)| <= 756 and = 0 unless b is in the class of thirteen, |N\\'(D)| <= 876); the largest met: |N_7(D)| %d, |N\\'(D)| %d' % (stat['c133_allb'], mx['D7_allb'], mx['ND_allb']))
print('  the largest met:',""")
open('test_o21b.py', 'w').write(s)
