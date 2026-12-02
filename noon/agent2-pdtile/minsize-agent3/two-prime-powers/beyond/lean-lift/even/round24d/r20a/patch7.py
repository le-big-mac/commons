"""frame24.py after the referees' reports: the clauses that no program asserted, and the referees' offers"""
s = open('frame24.py').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a))
    s = s.replace(a, b)

# Lemma Y20 with 544: 32328
rep("        assert nZ <= 32362, 'Lemma Y20: 32362'\n", "        assert nZ <= 32328, 'Lemma Y20: 32328'\n")
# Lemma W+, 'More exactly', for every d; the sets U_e of the class C
rep("""    Z = np.zeros(NC, dtype=bool)
    for e in es:
        U = np.zeros(NC, dtype=bool)
        for g in es:
            if e % g == 0:
                U[setsC[g]] = True
""", """    Z = np.zeros(NC, dtype=bool)
    UC = {}
    for e in es:
        U = np.zeros(NC, dtype=bool)
        for g in es:
            if e % g == 0:
                U[setsC[g]] = True
        UC[e] = U
""")
rep("""    assert Z[X].all(), 'Lemma W: X in Z(C)'
""", """    assert Z[X].all(), 'Lemma W: X in Z(C)'
    # Lemma W+, 'More exactly': for every eps in W and every d = 3^j e (j > j0) at which it is bad
    nWd = 0
    for d in ds:
        j = v(3, d)
        if j > j0 and len(sets[d]):
            sub = W_idx[np.isin(W_idx, sets[d], assume_unique=True)]
            if len(sub):
                nWd += 1
                assert (P[0] - P[1]) % d == 0 and (Pb[0] - Pb[1]) % d == 0, 'Lemma W+: the pairs congruent modulo d'
                cs = np.unique(sub & M20)
                assert np.isin(cs, setsC[d], assume_unique=True).all(), 'Lemma W+: c bad at d'
                assert not UC[d // 3 ** j][cs].any(), 'Lemma W+: c bad at no divisor of e'
""")
rep("""               twoA=ntwoA, twoAb=ntwoAb, disjoint=disjoint)
""", """               twoA=ntwoA, twoAb=ntwoAb, disjoint=disjoint, j1=j1, nWd=nWd, final=2)
    # a pair of equal elements: no signing of S has tau = 0 (Lemma Q)
    if P[0] == P[1] or Pb[0] == Pb[1]:
        assert (tauS != 0).all(), 'Lemma Q: equal elements, tau not 0'
    res['tau0'] = int((tauS == 0).sum())
""")
# Lemma V22 with Exc (referee r20aa's offer (b)); Lemma S14 for the six lists (referee r20ab's offer (e))
rep("""                assert LX <= V22[szX] and NX <= 1124, ('Lemma V22', szX, LX, NX)
                res['V22' + nm] = (szX, LX)
""", """                assert LX <= V22[szX] and NX <= 1124, ('Lemma V22', szX, LX, NX)
                EX = len(excA) if nm == 'A' else len(excAb)
                assert EX <= V22[szX] and NX + EX <= 514 + 2 * V22[szX], ('Lemma V22 (e): Exc', szX, EX, NX)
                assert nS <= NX + EX, 'Lemma SP (ii) (delta): |S| <= |N\\'| + |Exc|'
                res['V22' + nm] = (szX, LX, EX)
        SIX = [(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (8, 8, 2, 2, 2)]
        etasum = sC[Sm] - sP[Sm]
        for nm, labs, AX, idxX, Dm, excX in (('A', lab[:22], A, idxA, DA, excA), ('Ab', lab[:20] + lab[22:], Ab, idxAb, DAb, excAb)):
            szX = tuple(sorted((labs.count(t) for t in range(max(lab) + 1)), reverse=True))
            if szX in SIX:
                sg = rlib.sigma_bits(idxX, range(22))
                f14 = np.abs(sg) == 14
                if f14.any():
                    lA, sz7 = first_live7(AX, n)
                    assert lA is not None, 'Lemma S14: a live level of 7'
                    for k, e in enumerate(es):
                        if e > 1 and e % 7 ** lA:
                            assert not Dm[f14, k].any(), 'Lemma S14: sum 14 only at multiples of 7^l'
                    res['S14' + nm] = (szX, int(f14.sum()))
                    if sorted(x % 7 ** lA for x in P) != sorted(x % 7 ** lA for x in Pb):
                        assert not (np.abs(etasum) == 14).any(), 'Lemma S14: no value of eta of sum 14'
                        res['S14row' + nm] = True
                        if sz7 == [4, 4, 4, 4, 2, 2, 2]:
                            assert nS <= len(idxX) + len(excX) - 512, 'Lemma S14: the 512'
                            res['S14-512' + nm] = True
""")
rep("""            res['case'] = case
""", """            res['case'] = case
            # referee r20aa's offer (a): eta and eta' one-to-one on S in every case but (delta=)
            if case != 'delta=':
                assert ntwoA == 0 and ntwoAb == 0, 'Lemma SP (iii): one-to-one outside (delta=)'
            # referee r20ab's offer (b): by the modulus
            if n % 11: assert total_out <= 501944, 'by the modulus: 11'
            if n % 243: assert total_out <= 501826, 'by the modulus: 3^5'
            if n % 25: assert total_out <= 501674, 'by the modulus: 25'
            if n % 7: assert total_out <= 499906, 'by the modulus: 7'
""")
rep("""                    assert (P[0] - P[1]) % 7 ** l == 0 and (Pb[0] - Pb[1]) % 7 ** l == 0, 'Lemma P7'
""", """                    assert (P[0] - P[1]) % 7 ** l == 0 and (Pb[0] - Pb[1]) % 7 ** l == 0, 'Lemma P7'
                    assert (P[0] - P[1]) % (3 ** j1 * 7 ** l) == 0 and (Pb[0] - Pb[1]) % (3 ** j1 * 7 ** l) == 0, 'Lemma P7 (c): modulo 3^(j_1) 7^l'
                    g7 = {}
                    for x in C: g7.setdefault(x % 7 ** (l - 1), set()).add(x % 7 ** l)
                    assert any(len(t) == 7 for t in g7.values()), 'Lemma P7 (c): level l live for C'
                    res['unequal'] = (P[0] != P[1], Pb[0] != Pb[1])
                    if sizes7 in ([6, 4, 4, 4, 2, 2, 2], [6, 6, 4, 2, 2, 2, 2], [8, 4, 4, 2, 2, 2, 2]):
                        assert total_out <= 501834, 'Lemma X7 (b)'
                    if sizes7 == [6, 4, 4, 4, 2, 2, 2] and P[0] == P[1] and Pb[0] == Pb[1] and P[0] % 7 ** l == Pb[0] % 7 ** l and sum(1 for x in B if x % 7 ** l == P[0] % 7 ** l) == 6:
                        assert nS <= 7458, 'Lemma X7 (b+): 7458'
                        res['b+'] = nS
""")
rep("""                    assert splitC == [8, 6, 6] and nZ == 31848, 'Remark R24\\'\\' (4)'
""", """                    assert splitC == [8, 6, 6] and nZ == 31848, 'Remark R24\\'\\' (4)'
                    six = [t for t in range(max(lab) + 1) if cnt[t] == 6]
                    kk = None
                    for k_ in range(i + 1, v(5, n) + 1):
                        if all(len(set(B[u] % 5 ** k_ for u in range(24) if lab[u] == t)) == 5 for t in six):
                            kk = k_; break
                    assert kk is not None, 'Remark R24\\'\\' (4): the level k of Proposition 4'
                    assert (P[0] - P[1]) % 5 ** kk == 0 and (Pb[0] - Pb[1]) % 5 ** kk == 0, 'Remark R24\\'\\' (7): the pairs modulo 5^k'
""")
rep("""                assert total_out <= 500662, 'Theorem R24 (beta)'
""", """                assert total_out <= 500526, 'Theorem R24 (beta)'
""")
rep("""                assert nS <= 2248 and total_out <= 500584, 'Theorem R24 (delta=): 2248, 500584'
""", """                assert nS <= 1734 and total_out <= 500070, 'Theorem R24 (delta=): 1734, 500070'
""")
open('frame24.py', 'w').write(s)
print('RESULT: frame24.py patched after the reports')
