s = open('exc22.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old)); s = s.replace(old, new)
rep("EXCB = {(10, 4, 4, 2, 2): 4, (10, 6, 2, 2, 2): 4, (12, 4, 2, 2, 2): 394, (14, 2, 2, 2, 2): 560}",
    "EXCB = {(10, 4, 4, 2, 2): 2, (10, 6, 2, 2, 2): 2, (12, 4, 2, 2, 2): 394, (14, 2, 2, 2, 2): 560}")
rep("    q5 = 5 ** i5; at5i = Xs[:, idx[q5]] == 1\n",
    "    q5 = 5 ** i5; at5i = Xs[:, idx[q5]] == 1\n"
    "    # Fact T'': the signings bad at some 5^i e'' (e'' > 1 prime to 5) and not at 5^i: none but under (12,4,2,2,2) (at most 8) and (14,2,2,2,2) (at most 64)\n"
    "    ci = [j for j in range(k) if expo(dl[j], 5) == i5 and dl[j] != q5]\n"
    "    nT2 = 2 * int(((Xs[:, ci] == 1).any(axis=1) & ~at5i).sum()) if ci else 0\n"
    "    assert nT2 <= {(12, 4, 2, 2, 2): 8, (14, 2, 2, 2, 2): 64}.get(s5, 0), ('Fact T\\'\\'', A, n, s5, nT2)\n"
    "    st['Fact T\\'\\': largest number of signings bad at 5^i e\\'\\' and not at 5^i, under %s' % (s5,)] = max(st['Fact T\\'\\': largest number of signings bad at 5^i e\\'\\' and not at 5^i, under %s' % (s5,)], nT2)\n")
rep("(third version: the same assertions as the second; more named multisets and the families nm, p19, p1117; the second version is exc22.v2.py)",
    "(third version: as the second, and: |Exc| <= 2 under the two lists with a class of ten; Fact T'' asserted for every heavy multiset; more named\nmultisets and the families nm, p19, p1117; the second version is exc22.v2.py)")
rep("      four lists: |Exc| <= 4, 4, 394, 560 and", "      four lists: |Exc| <= 2, 2, 394, 560 and")
open('exc22.py', 'w').write(s)
print('patched 2b')
