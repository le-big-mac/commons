m = open('test_m.py').read()
old = "    assert n5 == 0 or n7 == 0 or True\n"
new = '''    # the shape of the signings of sum +2 (and of sum -2): at most three, any two of them differ at exactly two elements
    for sgn in (1, -1):
        rows = A[Np & (A.sum(axis=1, dtype=np.int64) == 2 * sgn)]
        assert len(rows) <= 3, (U, m)
        for a in range(len(rows)):
            for b in range(a + 1, len(rows)):
                assert int((rows[a] != rows[b]).sum()) == 2, (U, m)
        if len(rows) >= 2: cnt['with two or three signings of one sum +-2 (any two differ at two elements: asserted)'] += 1
'''
assert old in m; m = m.replace(old, new)
m = m.replace("and (Lemma M') a signing of N' that is not bad at 5^(i_1) has sum +-2 or +-12.",
              "a signing of N' that is not bad at 5^(i_1) has sum +-2 or +-12; and the signings of N' of sum +2 (of sum -2) are at most three, any\\ntwo of which differ at exactly two elements (Lemma M (c)).")
open('test_m.py', 'w').write(m)
t = open('test_w18.py').read()
old = "            assert r[\"S'\"] <= (36, 32, 26, 54)[k7], ('Proposition 7 (e)', C, n, r[\"S'\"], k7)\n"
new = "            assert r[\"S'\"] <= (36, 32, 26, 36)[k7], ('Proposition 7 (e), (f)', C, n, r[\"S'\"], k7)\n"
assert old in t; t = t.replace(old, new)
t = t.replace("s <= 54, ('Proposition 7', C, n)", "s <= 36, ('Proposition 7', C, n)")
t = t.replace("(6, 6, 6): 8486}", "(6, 6, 6): 8468}")
t = t.replace("(e): |S'| <= 32, 26, 54 if one, two, three unions have a signing of N' with another sum", "(e), (f): |S'| <= 32, 26, 36 if one, two, three unions have a signing of N' with another sum")
t = t.replace("s_C <= 36 if n_1 = n_2 = n_3 = 8; s_C <= 54;", "s_C <= 36 if n_1 = n_2 = n_3 = 8; |S'| <= 36 always;")
t = t.replace("(6, 6, 2, 2, 2): 8486, (8, 4, 2, 2, 2): 8486, (10, 2, 2, 2, 2): 8486}", "(6, 6, 2, 2, 2): 8468, (8, 4, 2, 2, 2): 8468, (10, 2, 2, 2, 2): 8468}")
t = t.replace("the three other lists: <= 8486", "the three other lists: <= 8468")
open('test_w18.py', 'w').write(t)
print('edited')
