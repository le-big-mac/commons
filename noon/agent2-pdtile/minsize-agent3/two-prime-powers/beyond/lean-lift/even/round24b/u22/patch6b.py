s = open('exc22.py').read()
old = "        assert nexc <= EXCB[s5], ('four lists: |Exc|', A, n, nexc)\n"
assert s.count(old) == 1
new = ("        # Statement 3 (IV) (b), (V) (b): a signing bad at some d with a higher power of 5 than 5^i and at no power of 5 has |sum| 2 (class of ten), 2 or 12 (twelve)\n"
       "        cj = [j for j in range(k) if expo(dl[j], 5) > i5]\n"
       "        hi = ((Xs[:, cj] == 1).any(axis=1) & ~has5) if cj else np.zeros(len(sel), dtype=bool)\n"
       "        if s5[0] == 10: assert (sm[hi] == 2).all(), ('class of ten: |sum| above level i', A, n)\n"
       "        if s5[0] == 12: assert np.isin(sm[hi], (2, 12)).all(), ('class of twelve: |sum| above level i', A, n)\n"
       "        if s5[0] in (10, 12): st['lists with a class of ten or twelve: signings bad above level i and at no power of 5 (|sum| asserted)'] += 2 * int(hi.sum())\n")
s = s.replace(old, new + old)
open('exc22.py', 'w').write(s); print('patched 6b')
