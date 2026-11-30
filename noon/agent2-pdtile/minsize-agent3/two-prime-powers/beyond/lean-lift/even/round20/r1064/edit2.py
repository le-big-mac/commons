# one-off edits of my own programs: (1) t_iii.py: the bound of Lemma A+ (4944; 6*816 in case (C2a)) asserted beside Lemma A's;
# one more named multiset; (2) t_pairs.py: the set P+ (no divisor prime to 3 at which both parts are bad) against Lemma A+.
s = open('t_iii.py').read()
old = "    assert p['III0'] <= 6 * num <= 4968, (B, n, p['III0'], case, num)\n"
new = old + "    numplus = num if not case.startswith('C2a') else 2 * (252 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']   # Lemma A+\n    assert p['III0'] <= 6 * numplus <= 4944, (B, n, p['III0'], case, numplus)\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "        B9 = [0, 0, 81, 81, 162, 162, 27, 27, 54, 54, 1, 10, 19, 4, 13, 22, 2, 2, 2, 2]\n"
new = old + "        # (C2a) with N'(X) not empty and a partner of sum 0 for the ten equal signs: X five pairs modulo 5; the pairs of Y are\n        # congruent modulo 243 and are 0 and 1 modulo 5; Z is one element four times\n        B10 = [crt(r, 243, x, 5) for r, x in zip(B1, [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 0, 1, 0, 1, 0, 1, 0, 0, 0, 0])]\n        check(B10, 1215, stats, 'Y splits first, X five pairs modulo 5, the pairs of Y are (0, 1) modulo 5')\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "        check(B9, 243, stats, 'X deeper; Y = ((1,1,1),(1,1,1))')\n"
assert s.count(old) == 1
s = s.replace(old, old.replace("check(B9", "check(B9").rstrip('\n') + "\n")
open('t_iii.py', 'w').write(s)
t = open('t_pairs.py').read()
old = "    M &= (SX.sum(axis=1)[:, None] + SY.sum(axis=1)[None, :]) != 0\n    return int(M.sum())\n"
new = "    nz = (SX.sum(axis=1)[:, None] + SY.sum(axis=1)[None, :]) != 0\n    M &= nz\n    Q = np.zeros((1024, 64), dtype=bool); G = np.zeros((1024, 64), dtype=bool)\n    for d in bx:\n        if d % 3: G |= np.outer(bx[d], by[d])\n        else: Q |= np.outer(bx[d], by[d])\n    Q &= ~G & nz                                       # the set P+: bad at one common d with 3 | d, at no common divisor prime to 3\n    assert not (Q & ~M).any()\n    return int(M.sum()), int(Q.sum())\n"
assert t.count(old) == 1; t = t.replace(old, new)
old = "    case, num = bound(fx, fy); c = pairs(X, Y, n)\n    assert c <= num <= 828, (X, Y, n, c, case, num)\n"
new = "    case, num = bound(fx, fy); c, cplus = pairs(X, Y, n)\n    assert c <= num <= 828, (X, Y, n, c, case, num)\n    numplus = num if not case.startswith('C2a') else 2 * (252 + fx['Np']) + fy['Zge'] * fx['Ostar'] + min(2, fy['Zge']) * fx['Np']   # Lemma A+\n    assert cplus <= numplus <= 824, (X, Y, n, cplus, case, numplus)\n    if cplus > stats.get(case + ' P+', (-1,))[0]: stats[case + ' P+'] = (cplus, numplus, n, sorted(X), sorted(Y))\n"
assert t.count(old) == 1; t = t.replace(old, new)
t = t.replace("with the actual values of |O*(X)|, |N'(X)|, |Z_>=(Y)|; and at most 828.\n", "with the actual values of |O*(X)|, |N'(X)|, |Z_>=(Y)|; and at most 828.\nLemma A+: the subset P+ of the pairs with NO common divisor prime to 3 at which both parts are bad (it contains the pairs of\nIII° when the class of four is one element four times) has at most the same numbers, with\n  (C2a) 2*(252 + |N'(X)|) + |Z_>=(Y)|*|O*(X)| + min(2, |Z_>=(Y)|)*|N'(X)|, and at most 824 (asserted; lines 'P+').\n")
open('t_pairs.py', 'w').write(t); print('edits made')
