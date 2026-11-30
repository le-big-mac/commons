s = open('rowtest.py').read()
old = "        if len(cls) == 5: NV['under (4,4,4,4,4), C meets all five: largest S'] = max(NV['under (4,4,4,4,4), C meets all five: largest S'], o['S'])"
new = """        if len(cls) == 5:
            NV['under (4,4,4,4,4), C meets all five: largest S'] = max(NV['under (4,4,4,4,4), C meets all five: largest S'], o['S']); NV['(9) C meets all five classes: multisets'] += 1
            assert o['S'] <= 68, ('(9) Lemma H20 (b)', B, n, o)
            if len(set(b % q5 for b in P)) == 1 and len(set(b % q5 for b in Q)) == 1: assert o['S'] <= 64, ('(9) Lemma H20 (b), 64', B, n, o)
        assert 4 * o['sC'] + o['S'] <= 544 and o['NP'] <= 2178 and o['BAD'] <= 34434, ('(9) Lemma H20 (c), Theorem R20 (ii)', B, n, o)"""
assert s.count(old) == 1; s = s.replace(old, new)
old2 = " (9) the trade: under (4,4,4,4,4): if sC > 0 then C meets all five classes and S <= 68; if P' has its elements in two\n     classes then |N'(A)| <= 34 (and the same for P and A')"
new2 = " (9) the trade: under (4,4,4,4,4): if sC > 0 then C meets all five classes; if C meets all five classes then S <= 68 (<= 64 if\n     each pair lies inside a class) [second version; the first, rowtest.v1.py, asserted S <= 68 only for sC > 0]; 4 sC + S <= 544;\n     if P' has its elements in two classes then |N'(A)| <= 34 (and the same for P and A')"
assert s.count(old2) == 1; s = s.replace(old2, new2)
open('rowtest.py', 'w').write(s)
