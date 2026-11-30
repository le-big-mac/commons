s = open('test_row884.py').read()
old = "    if q: assert p['S'] <= 72 and p['bad'] <= 33418, (B, n, p)\n"
new = old + "    else: assert p['Np'] <= 2048 and p['S'] + p['Np'] <= 2848 and p['bad'] <= 34016, ('second form, added after the report', B, n, p)\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "if B is one full group (4,4,4,4,4) at a level of 5: |S'| <= 72 and bad outside F_0 <= 33418."
new = old + "\nADDED AFTER THE REPORT (third run): otherwise |N'| <= 2048, |S'| + |N'| <= 2848 and bad outside F_0 <= 34016 (Theorem R884 (ii'), given the\ntable text's Remark R1)."
assert s.count(old) == 1; s = s.replace(old, new)
open('test_row884.py', 'w').write(s)
t = open('test_s884.py').read()
old = "    if kind == 'other': note('B not (4,4,4,4,4): S', s, B, n); note('B not (4,4,4,4,4): S + N', s + np_, B, n)\n"
new = "    if kind == 'other':\n        assert np_ <= 2048 and s + np_ <= 2848, ('second form, added after the report', B, n, s, np_)\n        note('B not (4,4,4,4,4): S', s, B, n); note('B not (4,4,4,4,4): S + N', s + np_, B, n); note('B not (4,4,4,4,4): N', np_, B, n)\n"
assert t.count(old) == 1; t = t.replace(old, new)
open('test_s884.py', 'w').write(t); print('edited')
