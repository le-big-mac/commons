# one-off edits after the reports: (1) t_s.py: W+(A) <= 588 (the second referee's item 4) asserted beside 602; under
# (4,4,4,4,4): the signings of kind (a) whose part on X u Z has fourteen equal signs number at most 8 (its item 3), so
# kind (a) <= 72 and |S'| <= 98; the largest values recorded.  (2) t_u10.py: the least divisor is a power of 5 or 7^l*5^k
# with k >= 1 (the first referee's E2, from N1's proof of Lemma N).
t = open('t_s.py').read()
old = "    assert W + nA <= 602, (B, n, W, nA)\n"
new = old + "    assert W + nA <= 588, (B, n, W, nA)      # after the reports: Lemma B+ (N_7c and N_7x exclude each other)\n"
assert t.count(old) == 1; t = t.replace(old, new)
old = "    na, nb1, nb2 = 2 * int(a.sum()), 2 * int(b1.sum()), 2 * int(b2.sum())\n"
new = old + "    n14 = 2 * int((a & (np.abs(etaA.sum(axis=1, dtype=np.int64)) == 14)).sum())      # kind (a) with fourteen equal signs on X u Z\n"
assert t.count(old) == 1; t = t.replace(old, new)
old = "        assert p['Sp'] <= 102 and na <= 76 and nb1 <= 10 and nb2 <= 16, (B, n, p['Sp'], na, nb1, nb2)      # Lemma C'\n"
new = old + "        assert n14 <= 8 and na <= 72 and p['Sp'] <= 98, (B, n, n14, na, p['Sp'])      # after the reports: Remark C8\n        if n14 > stats.get(('(a) with 14 equal signs under 44444', hv[0]), (-1,))[0]: stats[('(a) with 14 equal signs under 44444', hv[0])] = (n14, n, sorted(B))\n"
assert t.count(old) == 1; t = t.replace(old, new)
open('t_s.py', 'w').write(t)
u = open('t_u10.py').read()
old = "        assert g in D, (X, n, D)\n"
new = old + "        gg = g; k5 = 0; l7 = 0\n        while gg % 5 == 0: gg //= 5; k5 += 1\n        while gg % 7 == 0: gg //= 7; l7 += 1\n        assert gg == 1 and k5 >= 1, (X, n, D)      # after the reports: the least divisor is 5^i or 7^l * 5^k, k >= 1\n        forms[(l7 > 0)] = forms.get((l7 > 0), 0) + 1\n"
assert u.count(old) == 1; u = u.replace(old, new)
old = "cnt = 0; nonempty = 0; multi = 0; maxdiv = 0\n"
assert u.count(old) == 1; u = u.replace(old, old + "forms = {}\n")
old = "print('multisets of ten elements checked: %d in %.0f s;"
assert u.count(old) == 1
u = u + "print('the least divisor of each signing of N\\' was a power of 5 (%d signings) or 7^l * 5^k with k >= 1 (%d signings) (asserted)' % (forms.get(False, 0), forms.get(True, 0)))\n"
open('t_u10.py', 'w').write(u); print('edits made')
