"""Role O23.  One-off edit of test_o23.py: an optional fourth argument ALLB (a probability): for a multiset with the
3-split (21,1,1) that is heavy at 5 and not at 7, with this probability Lemma E23 and Lemma C23 (b) are asserted for
EVERY b (all twenty-three D = B less b), not only for b = u_2."""
s = open('test_o23.py').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old)); s = s.replace(old, new)
rep("FAMS = sys.argv[3].split(',') if len(sys.argv) > 3 else ALLF\n", "FAMS = sys.argv[3].split(',') if len(sys.argv) > 3 else ALLF\nALLB = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0\n")
rep("'D_two5', 'D_nosingle7', 'D_43')}", "'D_two5', 'D_nosingle7', 'D_43', 'allb', 'allb_153', 'allb_D7')}")
rep("'D7out', 'D7out_nosingle')}", "'D7out', 'D7out_nosingle', 'allb_D7', 'allb_ND', 'allb_D7_153', 'allb_ND_153')}")
rep('''            assert n7 <= tab23.THIRD7H and cnt <= tab23.CASE_O3_OTHER, ('(O3), another structure of 7', B, n, n7, cnt)
''', '''            assert n7 <= tab23.THIRD7H and cnt <= tab23.CASE_O3_OTHER, ('(O3), another structure of 7', B, n, n7, cnt)
        if rng.random() < ALLB:          # Lemma E23 and Lemma C23 (b) for every b
            is153 = l7 is not None and pc['live'][7][l7] == [tab23.S153]; stat['allb'] += 1; stat['allb_153'] += is153
            T7 = set([c for c in lib19.classes(B, 7 ** l7).values() if len(c) == 15][0]) if is153 else None
            for t in range(m):
                Dt = [B[u] for u in range(m) if u != t]; pt = pieces(Dt, n)
                a5 = bool(pt['live'].get(5)) and bool(pt[5].any()); a7all = twice(pt[7]) if pt['live'].get(7) else 0
                a7 = twice(pt[7] & ~F0) if pt['live'].get(7) else 0; npt = twice(pt['N'] & ~F0)
                pure = np.zeros(len(F0), bool)
                for lvl, v in pt['pure7'].items():
                    pure |= v; assert twice(v & ~F0) <= tab23.PURE7_22, ('Lemma E23 (c), every b', B, n, t)
                rest7 = twice(pt[7] & ~F0 & ~pure) if pt['live'].get(7) else 0
                assert not a5 and rest7 <= (tab23.N7_19 if t not in S5 else 0) and a7 <= 5002 and npt <= tab23.D22_E5, ('Lemma E23, every b', B, n, t, a5, a7, npt)
                for q in (11, 13, 17, 19):
                    if pt['live'].get(q): assert twice(pt[q] & ~F0) <= DTAB[q], ('Lemma E23 (d), every b', q, B, n, t)
                mx['allb_D7'] = max(mx['allb_D7'], a7); mx['allb_ND'] = max(mx['allb_ND'], npt)
                if is153:
                    assert a7all <= 2772 and npt <= tab23.D22_153, ('Lemma C23 (b), every b', B, n, t, a7all, npt)
                    assert a7all == 0 or (t in T7 and t not in S5 and S5 <= T7), ('Lemma C23 (b): where N_7(D) is not empty', B, n, t, a7all)
                    stat['allb_D7'] += a7all > 0; mx['allb_D7_153'] = max(mx['allb_D7_153'], a7all); mx['allb_ND_153'] = max(mx['allb_ND_153'], npt)
''')
rep('''print('  the largest met:', mx)''', '''print('  Lemma E23 for every b (all twenty-three D = B less b; B with the 3-split (21,1,1), heavy at 5, not at 7): %d multisets (asserted for each b: N_5(D) empty, each pure level of 7 at most 512 outside sum 0, the rest of N_7(D) outside sum 0 at most 3466 and none if b is in S_5, |N_q(D) outside sum 0| <= 330, 92, 8, 2, |N\\'(D)| <= 5434); of them with ((15,3,1^5); 0) at 7: %d (asserted for each b: |N_7(D)| <= 2772, N_7(D) empty unless b is in T_7 and in T_5 and S_5 lies in T_7, |N\\'(D)| <= 3204; sets D with N_7(D) not empty met: %d)' % (stat['allb'], stat['allb_153'], stat['allb_D7']))
print('  the largest met:', mx)''')
open('test_o23.py', 'w').write(s)
# a second change: in the family d22c, for the classes (4,3^6) modulo 7 of D, residues modulo 5 with which that
# shape carries signings (the class of four in four classes modulo 5 other than r0; each class of three with one
# element in r0 and the two others together in one class): then 2 * 2^6 signings at least, 2 * 3^6 at most
s = open('test_o23.py').read()
old = "        r5[u2] = rng.randrange(5); cols = [r3, r5, r7]; ms = [3, 5, 7]\n"
assert s.count(old) == 1
new = '''        if sizes[0] == 4 and sizes[1] == 3 and rng.random() < 0.7:
            r0 = rng.randrange(5); oth = [x for x in range(5) if x != r0]
            for bl in byc.values():
                if len(bl) == 4:
                    for x, t in zip(oth, bl): r5[t] = x
                else:
                    rj = rng.choice(oth) if rng.random() < 0.5 else r0
                    r5[bl[0]] = r0; r5[bl[1]] = rj; r5[bl[2]] = rj
''' + old
s = s.replace(old, new)
open('test_o23.py', 'w').write(s)
# a third change: the assertions of Corollary P23 (moduli prime to 5 or to 7)
s = open('test_o23.py').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old)); s = s.replace(old, new)
rep("    if n % 3: stat['no3'] += 1;", "    for p, bd in ((5, 758974), (7, 895110)):\n        if n % p: stat['no%d' % p] += 1; mx['cnt_no%d' % p] = max(mx['cnt_no%d' % p], cnt); assert cnt <= bd, ('Corollary P23, prime to', p, B, n, cnt)\n    if n % 3: stat['no3'] += 1;")
rep("'allb', 'allb_153', 'allb_D7')}", "'allb', 'allb_153', 'allb_D7', 'no5', 'no7', 'no5_h7', 'no5_not7', 'no7_h5', 'no7_not5')}")
rep("'allb_D7', 'allb_ND', 'allb_D7_153', 'allb_ND_153')}", "'allb_D7', 'allb_ND', 'allb_D7_153', 'allb_ND_153', 'cnt_no5', 'cnt_no7', 'ND_no5_h7', 'ND_no5_not7', 'ND_no7_h5', 'ND_no7_not5')}")
rep("    if h5:\n        stat['D_E5'] += 1;", '''    if n % 5:          # Corollary P23, moduli prime to 5
        if h7:
            stat['no5_h7'] += 1; mx['ND_no5_h7'] = max(mx['ND_no5_h7'], nprime)
            assert not (pd['live'].get(7) and pd[7].any()) and nprime <= 432 and cnt <= 758974, ('Corollary P23: prime to 5, heavy at 7', B, n, nprime, cnt)
        else:
            stat['no5_not7'] += 1; mx['ND_no5_not7'] = max(mx['ND_no5_not7'], nprime)
            assert nprime <= 1968 and cnt <= 750908, ('Corollary P23: prime to 5, not heavy at 7', B, n, nprime, cnt)
    if n % 7:          # Corollary P23, moduli prime to 7
        if h5:
            stat['no7_h5'] += 1; mx['ND_no7_h5'] = max(mx['ND_no7_h5'], nprime); assert nprime <= 432 and cnt <= 895110, ('Corollary P23: prime to 7, heavy at 5', B, n, nprime, cnt)
        else:
            stat['no7_not5'] += 1; mx['ND_no7_not5'] = max(mx['ND_no7_not5'], nprime); assert nprime <= 10364 and cnt <= 866146, ('Corollary P23: prime to 7, not heavy at 5', B, n, nprime, cnt)
    if h5:
        stat['D_E5'] += 1;''')
rep("print('  the largest met:', mx)", '''print('  Corollary P23: moduli prime to 5: %d multisets, the largest count %d (asserted <= 758974; under the 3-split (21,1,1): heavy at 7 (%d multisets): N_7(D) empty and |N\\'(D)| <= 432; not heavy at 7 (%d): |N\\'(D)| <= 1968 and count <= 750908); prime to 7: %d multisets, the largest count %d (asserted <= 895110; under (21,1,1): heavy at 5 (%d): |N\\'(D)| <= 432; not heavy at 5 (%d): |N\\'(D)| <= 10364 and count <= 866146)' % (stat['no5'], mx['cnt_no5'], stat['no5_h7'], stat['no5_not7'], stat['no7'], mx['cnt_no7'], stat['no7_h5'], stat['no7_not5']))
print('  the largest met:', mx)''')
open('test_o23.py', 'w').write(s)
