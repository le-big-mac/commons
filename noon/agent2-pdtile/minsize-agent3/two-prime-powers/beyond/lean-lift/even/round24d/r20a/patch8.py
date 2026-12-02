"""v22.py after the reports: Exc(A) under the three lists (referee r20aa's offer (b)): at most 610, 60, 72, each of its
signings of one of the two kinds; |N'(A)| + |Exc(A)| at most 1734, 634, 658.  sums.py: the new sums."""
s = open('v22.py').read()
a = """    kinds = {'ki': 0, 'kk': 0}
    if len(L):
        sums = np.stack([rlib.sigma_bits(L, [k for k in range(22) if cls[k] == t]) for t in range(5)], axis=1)
"""
b = """    kinds = {'ki': 0, 'kk': 0}
    # Exc(A): the signings of N'(A) with two minimal divisors (every divisor of the modulus is prime to 3 here)
    idx = np.flatnonzero(Np)
    Dm = np.zeros((len(idx), len(es)), dtype=bool)
    for k, e in enumerate(es):
        if e > 1:
            bb = np.zeros(N, dtype=bool); bb[sets[e]] = True
            Dm[:, k] = bb[idx]
    mn = Dm.copy()
    for k, e in enumerate(es):
        for k2, e2 in enumerate(es):
            if e2 > 1 and e2 != e and e % e2 == 0:
                mn[:, k] &= ~Dm[:, k2]
    exc = idx[mn.sum(axis=1) >= 2]
    assert len(exc) <= bound and nNp + len(exc) <= 514 + 2 * bound, ('Lemma V22 (e): Exc', sizes, len(exc), nNp)
    LL = np.union1d(L, exc)
    kinds['exc'] = len(exc); kinds['excA'] = int(AA[exc].sum())
    L_keep = L
    L = LL
    if len(L):
        sums = np.stack([rlib.sigma_bits(L, [k for k in range(22) if cls[k] == t]) for t in range(5)], axis=1)
"""
assert s.count(a) == 1; s = s.replace(a, b)
a = "    return sizes, nNp, nAA, len(L), kinds\n"
b = "    return sizes, nNp, nAA, len(L_keep), kinds\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "        for key in kd: kinds[key] += (1 if kd[key] else 0)\n"
b = "        for key in ('ki', 'kk'): kinds[key] += (1 if kd[key] else 0)\n        bestE[sizes] = max(bestE.get(sizes, 0), kd['exc']); bestNE = max(bestNE, nNp + kd['exc']); withE += 1 if kd['exc'] else 0; excInA = max(excInA, kd['excA'])\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "    t0 = time.time(); cnt = {}; best = {}; kinds = {'ki': 0, 'kk': 0}; withL = 0; k = 0\n"
b = "    t0 = time.time(); cnt = {}; best = {}; kinds = {'ki': 0, 'kk': 0}; withL = 0; k = 0; bestE = {}; bestNE = 0; withE = 0; excInA = 0\n"
assert s.count(a) == 1; s = s.replace(a, b)
a = "multisets with such signings: %d (with the kind k = i: %d, with the kind k > i: %d)' % (\n        k, cnt, {s: best.get(s, 0) for s in LISTS}, best.get('N', 0), withL, kinds['ki'], kinds['kk']))\n"
b = "multisets with such signings: %d (with the kind k = i: %d, with the kind k > i: %d); Exc(A) not empty on %d multisets, the largest |Exc(A)| by list: %s, the largest |N\\'(A)| + |Exc(A)|: %d, the most signings of Exc(A) inside A(A) on one multiset: %d' % (\n        k, cnt, {s: best.get(s, 0) for s in LISTS}, best.get('N', 0), withL, kinds['ki'], kinds['kk'], withE, {s: bestE.get(s, 0) for s in LISTS}, bestNE, excInA))\n"
assert s.count(a) == 1; s = s.replace(a, b)
open('v22.py', 'w').write(s)
t = open('sums.py').read()
a = "print('RESULT: every sum of the text asserted"
b = """# after the referees' reports
assert 22880 + 544 + 8904 == 32328 and T + 4 * 32328 + 4366 + 30928 == 500526 and 484 + 34 == 518 and 518 <= 544
assert 1124 + 610 == 1734 and 574 + 60 == 634 and 586 + 72 == 658 and T + 4 * 32872 + 1734 + 30928 == 500070
assert T + 4 * 31848 + (7200 + 512) + 30920 == 501944          # 11 does not divide the modulus
assert 27232 + 4464 + 72 + 2 == 31770 and T + 4 * 31816 + 7714 + 30928 == 501826      # 3^5 does not
assert 31776 + 2 == 31778 and T + 4 * 31778 + 7714 + 30928 == 501674                   # 25 does not
assert T + 4 * 31848 + 7714 + 28880 == 499906                  # 7 does not
assert T + 4 * 32428 + 4366 + 28880 <= 499906 and T + 4 * 32872 + 2248 + 28880 <= 499906 and T + 4 * 32872 + 514 + 28880 <= 499906
assert max(500926, 500584, 498850) < 501674
assert 27232 + 850 + 4544 == 32626 and T + 4 * 32626 + 4366 + 30928 == 501718
assert 7714 - 256 == 7458 and 2 * comb(4, 3) ** 3 * 2 == 256 and T + 4 * 31850 + 7458 + 30800 == 501578
assert 2704156 + 501450 == 3205606 and 2704156 + 501952 == 3206108
print('RESULT: the sums added after the reports asserted (32328, 500526; 1734, 634, 658, 500070; 501944, 501826, 501674, 499906; 32626, 501718; 7458, 501578)')
print('RESULT: every sum of the text asserted"""
assert t.count(a) == 1; t = t.replace(a, b)
open('sums.py', 'w').write(t)
print('RESULT: v22.py and sums.py patched')
