"""R886, after the reports: one-off edits of g886.py, tab886.py, lib886.py, trip886.py, test886.py (run through the wrapper; computes nothing).
The files as returned are kept as *.as-returned.py."""
def sub(s, old, new, n=1):
    assert s.count(old) == n, (old[:60], s.count(old)); return s.replace(old, new)
# ---- g886.py: the first referee's changes 1 and 5 (assert what was only printed; the docstring), and its R1
g = open('g886.py').read()
g = sub(g, """(2) The largest value of F = sum_v [prod_t (o_t(v) + zeta_t(v)) - prod_t zeta_t(v)] over ALL distributions in steps of 1 on L = 4 levels
    (for each class a first level m_t in 1..L or 'none'; o_t(v) >= 0 for v >= m_t with sum <= obar_t; zeta_t(v) = Z_t for v < m_t, zbar_t
    from m_t on): asserted 16192.  Also on L = 1, 2, 3 levels.""",
"""(2) The largest value of F = sum_v [prod_t (o_t(v) + zeta_t(v)) - prod_t zeta_t(v)] over ALL distributions in steps of 1 on L levels,
    L = 1, 2, 3, 4, 5 (for each class a first level m_t in 1..L or 'none'; o_t(v) >= 0 for v >= m_t with sum <= obar_t; zeta_t(v) = Z_t for
    v < m_t, zbar_t from m_t on): asserted 11200, 15040, 16192, 16192, 16192, each equal to the largest G on at most L levels.
    (Docstring and assertions changed after the first referee's report, its changes 1 and 5: every printed number is now asserted.)
(4) ADDED AFTER THE REPORTS (the first referee's R1): with one class of eight on the constants (8, 16) (every 3-split other than (4,2,2)
    has obar <= 8 and zbar <= 16) the largest G is 16096; also the largest F over all distributions on 3, 4, 5 levels (asserted).""")
g = sub(g, "    assert len(vals) == 13\n", "    assert len(vals) == 13\n    assert sorted(vals.values(), reverse=True) == [16192, 16192, 16096, 16096, 15816, 15816, 14272, 14272, 13384, 10496, 10496, 10112, 5632]\n    assert (vals[(0, 2, 1)], vals[(1, 2, 0)], vals[(0, 1, 1)], vals[(1, 1, 0)], vals[(0, 1, 0)], vals[(0, 0, 1)], vals[(0, 0, 0)]) == (16096, 15816, 14272, 13384, 10496, 10112, 5632)\n")
g = sub(g, "    print('(2) all distributions in steps of 1:')\n", "    assert max(G((a, b, None)) for a in range(3) for b in range(3)) == 15040 and max(G((a, None, c)) for a in range(3) for c in range(3)) == 14560 and G((0, None, None)) == 11200 and G((None, None, 0)) == 9800\n    assert max(G(a) for a in itertools.product([0, 1], repeat=3)) == 14272\n    print('   (asserted: the 13 values; 15040, 14560, 11200 with a class without O, 9800 with both classes of eight without O; 14272 with all three classes on two levels)')\n    print('(2) all distributions in steps of 1:')\n")
g = sub(g, "for L, want in ((1, None), (2, None), (3, 16192), (4, 16192), (5, 16192)):", "for L, want in ((1, 11200), (2, 15040), (3, 16192), (4, 16192), (5, 16192)):")
g = sub(g, "largest F = largest G for L = 1, 2, 3, 4, 5; 16192 for L = 3, 4, 5;", "largest F = largest G for L = 1, 2, 3, 4, 5; 11200, 15040 for L = 1, 2; 16192 for L = 3, 4, 5;")
g += """    print('(4) ADDED AFTER THE REPORTS (R1): one class of eight with the constants (8, 16) in place of (8, 24):')
    P1 = [(8, 24, 70), (8, 16, 70), (2, 8, 20)]
    g1 = max(G(a, P1) for a in itertools.product([0, 1, 2, None], repeat=3)); assert g1 == 16096 == 8 * 70 * 20 + 2 * 24 * 70 + 8 * 24 * 8
    for L in (3, 4, 5):
        b, n = maxF(P1, L); print('   L = %d levels: %d choices: largest F = %d' % (L, n, b)); assert b == 16096
    g2 = max(G(a, [(8, 16, 70), (8, 16, 70), (2, 8, 20)]) for a in itertools.product([0, 1, 2, None], repeat=3)); assert g2 <= 16096
    print('   the largest G is %d (asserted 16096; with both classes of eight on (8, 16): %d); the largest F on 3, 4, 5 levels is 16096 (asserted)' % (g1, g2))
"""
open('g886.py', 'w').write(g)
# ---- tab886.py: where 2082 occurs, and the next value (for the second referee's change 4 (c) and its E2)
t = open('tab886.py').read()
t += """# added after the reports (the second referee's change 4 (c) and its E2): 2082 occurs exactly for the list (8,2,2,2,2) with X or X' the class
# of eight; for every other vector the sum of the two bounds is at most 1480
top = [(s, L, kx, ky, a, b) for (s, L, kx, ky, a, b) in rows if s == 2082]
assert all(L == (8, 2, 2, 2, 2) and (max(kx) == 8 or max(ky) == 8) and sorted((a, b)) == [1, 56] for (s, L, kx, ky, a, b) in top) and len(top) == 2
rest = max(s for (s, L, kx, ky, a, b) in rows if not (L == (8, 2, 2, 2, 2) and (max(kx) == 8 or max(ky) == 8))); assert rest == 1480
print('asserted: the sum 2082 occurs at exactly 2 vectors, the list (8,2,2,2,2) with X or X\\' the class of eight ((a, b) = (1, 56) or (56, 1)); at every other vector the sum is at most %d' % rest)
"""
open('tab886.py', 'w').write(t)
# ---- lib886.py: the second referee's E1, E2, E4 and the row form of the first referee's R1/R2 as assertions
l = open('lib886.py').read()
l = sub(l, "    r['caseIII'] = L1 in THREE; r['L1'] = L1; r['i1'] = i1\n", "    r['caseIII'] = L1 in THREE; r['L1'] = L1; r['i1'] = i1; r['L2'] = L2; r['L3'] = L3\n")
l = sub(l, "        assert r['Sp'] <= 2690, ('Lemma S886', B, n, r)\n", """        assert r['Sp'] <= 2690, ('Lemma S886', B, n, r)
        # ---- ADDED AFTER THE REPORTS: Lemma S886+ (the second referee's E2), Statement U16 (iii') (its E1), Remark E (its E4), Remark R (the first referee's R1, R2)
        def kind(L, sp): return 'special' if sp else ('b' if L == (4, 4, 2, 2, 2) else ('c' if L == (6, 2, 2, 2, 2) else 'a'))
        k2, k3 = kind(L2, r['sp2']), kind(L3, r['sp3']); r['k2'], r['k3'] = k2, k3
        CAP = {'a': (22, 11), 'b': (34, 10), 'c': (32, 11), 'special': (32, 16)}
        assert r['n2'] <= CAP[k2][0] and r['rho2'] <= CAP[k2][1] and r['n3'] <= CAP[k3][0] and r['rho3'] <= CAP[k3][1], ('S886+ the three cases of a union', B, n, r)
        if not r['caseIII']:
            if both: assert r['n1'] <= 8 and r['Sp'] <= 290, ('U16 (iii\\') / S886+ both special', B, n, r)
            elif one: assert r['Sp'] <= 16 * 96 + 1088 == 2624, ('S886+ one special', B, n, r)
            else: assert r['Sp'] <= (CAP[k2][1] + CAP[k3][1]) * 96 + CAP[k2][0] * CAP[k3][0] // 2 <= 2624, ('S886+ neither special', B, n, r)
        else:
            e8x, e8x2 = (r['L1'] == (8, 2, 2, 2, 2) and max(r['kx']) == 8), (r['L1'] == (8, 2, 2, 2, 2) and max(r['kx2']) == 8)
            r['eight'] = e8x or e8x2
            if not (e8x or e8x2): assert r['TX'] + r['TX2'] <= 1480 and r['Sp'] <= 2058, ('S886+ (e) other vectors', B, n, r)
            else:
                if e8x2:      # X' is the class of eight: if n3 > 22 then A_2 is special
                    if r['n3'] > 22: assert r['sp2'] and r['TY'] <= 34, ('S886+ (e) X\\' the class of eight', B, n, r)
                    else: assert r['TY'] <= 374
                if e8x:
                    if r['n2'] > 22: assert r['sp3'] and r['TY'] <= 34, ('S886+ (e) X the class of eight', B, n, r)
                    else: assert r['TY'] <= 374
                assert r['Sp'] <= 2456, ('S886+ (e)', B, n, r)
                if r['LB'] == (14, 2, 2, 2, 2): assert r['Sp'] <= 2116, ('Remark E', B, n, r)
        assert r['Sp'] <= 2624 and r['Sp'] + r['Np'] <= 10830 and r['out'] <= 130638, ('Lemma S886+ / Theorem R886+', B, n, r)
        assert r['III'] == 16192 or r['III'] <= 16096, ('Remark R: 16192 or at most 16096', B, n, r['III'])
""")
open('lib886.py', 'w').write(l)
# ---- trip886.py: the first referee's R1 on every random triple
u = open('trip886.py').read()
u = sub(u, "    best = max(best, t); bestF = max(bestF, F); big[t // 2000 * 2000] += 1\n", """    assert t == 16192 or t <= 16096, ('Remark R: 16192 or at most 16096', Ks, n, t)
    if t > 16096:      # R1: both classes of eight (4,2,2) at different split levels, O(K) not empty at a level above both
        sz = [tuple(sorted(Counter(b % 3 ** pr[0] for b in K).values(), reverse=True)) for K, pr in zip(Ks, profs)]
        lv = [sorted(v for v in pr[1] if pr[1][v]) for pr in profs]
        assert sz[0] == (4, 2, 2) and sz[1] == (4, 2, 2) and lv[0] == [profs[0][0]] and lv[1] == [profs[1][0]] and lv[0] != lv[1] and len(lv[2]) == 1 and lv[2][0] > max(lv[0][0], lv[1][0]), ('R1', Ks, n, t)
        st['random triples above 16096 (R1 asserted; each has exactly 16192)'] += 1
    if t == 16096: st['random triples with exactly 16096'] += 1
    best = max(best, t); bestF = max(bestF, F); big[t // 2000 * 2000] += 1
""")
open('trip886.py', 'w').write(u)
# ---- test886.py: counters for the new cases
s = open('test886.py').read()
s = sub(s, "    st['family %s on Z_%d' % (f, n)] += 1; st['kind: ' + kind] += 1\n", "    st['family %s on Z_%d' % (f, n)] += 1; st['kind: ' + kind] += 1\n    st['S886+: unions of the kinds %s' % '/'.join(sorted((r['k2'], r['k3'])))] += 1\n    if r.get('eight'): st['S886+ (e): A_1 large with X or X\\' the class of eight'] += 1; st['S886+ (e): of these, the other union with n > 22 (then special: asserted)'] += (r['n3'] > 22 or r['n2'] > 22) and (r['sp2'] or r['sp3'])\n    mx['largest |III minus F_0| with v_3(n) - j_0 = %d' % (lib886.v3(n) - r['j0'])] = max(mx['largest |III minus F_0| with v_3(n) - j_0 = %d' % (lib886.v3(n) - r['j0'])], r['III'])\n")
open('test886.py', 'w').write(s)
print('g886.py, tab886.py, lib886.py, trip886.py, test886.py edited')
