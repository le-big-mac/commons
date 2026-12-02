"""one-off edit (after the referees' reports): test_b3.py = test_b2.py with three more assertions, for the statements
added after the reports: (a) at most 48 signings of the kind 5 in the rows (14,4,2), (12,4,4), (10,6,4), (8,8,4);
(b) no signing of the kind E if no level of 7 is live for C; (c) every signing of N'(C) is of the kind E, and |N'(C)| <= 128."""
p = 'test_b3.py'; s = open(p).read()
old = "    assert res['Z'] == EROW[ks] + n5 + nE\n"
new = old + ("    if ks in ((14, 4, 2), (12, 4, 4), (10, 6, 4), (8, 8, 4)): assert n5 <= 48, (C, n, n5)                      # (a)\n"
             "    live7 = other == 7 and len(set(x % 7 for x in C)) == 7\n"
             "    if not live7: assert nE == 0, (C, n, nE)                                                                # (b)\n"
             "    bad = res['sets']['bad']; ek = np.zeros(1 << 20, dtype=bool)\n"
             "    for d in bad:\n"
             "        if d > 1 and d % 3 and d % 5: ek |= bad[d]\n"
             "    assert res['Np'] <= 128 and not (res['sets']['Np'] & ~ek).any(), (C, n, res['Np'])                    # (c)\n"
             "    STAT['multisets'] += 1; STAT['notlive7'] += not live7; STAT['notlive7_with11or13'] += (not live7) and other in (11, 13)\n"
             "    STAT['maxNp'] = max(STAT['maxNp'], res['Np']); STAT['withNp'] += res['Np'] > 0; STAT['E_with_live7'] += live7 and nE > 0\n")
assert s.count(old) == 1; s = s.replace(old, new)
old = "def test(k, cls3, r5, pk, ro, other):\n"
assert s.count(old) == 1; s = s.replace(old, "STAT = dict(multisets=0, notlive7=0, notlive7_with11or13=0, maxNp=0, withNp=0, E_with_live7=0)\n" + old)
old = "for k in ROWS:\n    st = stats[k]\n"
assert s.count(old) == 1
s = s.replace(old, "print('  added assertions held in every multiset: (a) kind 5 at most 48 in the rows (14,4,2), (12,4,4), (10,6,4), (8,8,4); (b) no kind E without a live level of 7; (c) N\\'(C) all of the kind E and at most 128: %s' % STAT)\n" + old)
s = s.replace('usage: test_b2.py SEED SECONDS', 'test_b3.py: with three more assertions for the statements added after the reports (see patch_b3.py).   usage: test_b3.py SEED SECONDS')
open(p, 'w').write(s); print('patched')
