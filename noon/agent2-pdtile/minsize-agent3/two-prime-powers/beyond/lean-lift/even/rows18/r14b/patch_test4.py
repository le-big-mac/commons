s = open('test_r14b.py').read()
a = "    assert nN <= 544 and nS2 + nN <= 680, 'Lemma V (1)'\n    if nSC: assert nS2 + nN <= 648, ('Lemma V (2)', nS2, nN)\n"
b = '''    nS2all = 2 * int(S2all.sum())
    assert nN <= 544 and nS2all <= 136 and nS2 + nN <= 680, 'Lemma V (1)'
    if nN > 512:
        # Lemma V (2): B is one full group (4,4,4,4,2) at a level i of 5; if C meets its five classes, |S'_2| <= 102
        lev = [i for i in range(1, 6) if n % 5 ** i == 0 and len(set(x % 5 ** (i - 1) for x in B)) == 1 and lib18.classes(B, 5 ** i) == (4, 4, 4, 4, 2)]
        assert len(lev) == 1, 'Lemma V (2): heavy structure'
        mx('multisets with N\\'(B) > 512 (count)', MAXV.get('multisets with N\\'(B) > 512 (count)', 0) + 1)
        if len(set(x % 5 ** lev[0] for x in C)) == 5:
            assert nS2all <= 102, ('Lemma V (2): 102', nS2all)
            mx('|S\\'_2| when N\\'(B) > 512 and C meets the five classes', nS2all)
            mx('multisets with N\\'(B) > 512 and C meeting the five classes (count)', MAXV.get('multisets with N\\'(B) > 512 and C meeting the five classes (count)', 0) + 1)
    if nSC:
        assert nS2all + nN <= 648, ('Lemma V (3)', nS2all, nN)
        mx('|S\\'_2| + N\\'(B) when S*(C) not empty', nS2all + nN)
'''
assert a in s; s = s.replace(a, b, 1)
open('test_r14b.py', 'w').write(s); print('patched 4')
