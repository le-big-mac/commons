# one-off edit of t_s.py: under (4,4,4,4,4) assert Lemma C' (|S'| <= 102, kind (a) <= 76) and Lemma C's 10 and 16
t = open('t_s.py').read()
old = "        assert p['Sp'] <= 518 and nb1 + nb2 <= 26, (B, n, p['Sp'], nb1, nb2)\n"
new = "        assert p['Sp'] <= 518 and nb1 + nb2 <= 26, (B, n, p['Sp'], nb1, nb2)\n        assert p['Sp'] <= 102 and na <= 76 and nb1 <= 10 and nb2 <= 16, (B, n, p['Sp'], na, nb1, nb2)      # Lemma C'\n        for k, val in ((('(a) under 44444', hv[0]), na), (('(b1) under 44444', hv[0]), nb1)):\n            if val > stats.get(k, (-1,))[0]: stats[k] = (val, n, sorted(B))\n"
assert t.count(old) == 1; t = t.replace(old, new)
t = t.replace(" |S'| <= 738; under (4,4,4,4,4): |S'| <= 518, |(b)| <= 26, N°(A) empty unless the vector of A is (4,4,2,2,2);\n", " |S'| <= 738; under (4,4,4,4,4): |S'| <= 518, |(b)| <= 26, N°(A) empty unless the vector of A is (4,4,2,2,2);\n (added after the first run 'heavy': under (4,4,4,4,4) also Lemma C': |S'| <= 102, kind (a) <= 76, (b1) <= 10, (b2) <= 16;)\n")
open('t_s.py', 'w').write(t); print('edit made')
