"""one-off edit: test_b2.py = test_b.py with two more assertions for Proposition 4 (the parts of F and F', the product formula)"""
p = 'test_b2.py'; s = open(p).read()
old = "                assert all(e[x] == (-w if cls3[x] == t3 else w) for x in G), (C, n, row)\n"
new = old + ("            for Fset in (list(range(12, 16)), list(range(16, 20))):\n"
             "                ps = [sum(int(e[x]) for x in Fset if cls3[x] == t) for t in range(3)]\n"
             "                assert ps[0] == ps[1] == ps[2], (C, n, row)\n")
assert s.count(old) == 1; s = s.replace(old, new)
old2 = "    assert n5 <= 72 and nE <= IIROW[ks], (C, n, n5, nE)\n"
new2 = ("    def mF(Fset):\n"
        "        cnt = sorted(sum(1 for x in Fset if cls3[x] == t) for t in range(3))\n"
        "        return 6 if cnt == [0, 0, 4] else 4 if cnt == [0, 2, 2] else 0\n"
        "    assert n5 <= 2 * mF(range(12, 16)) * mF(range(16, 20)), (C, n, n5)\n") + old2
assert s.count(old2) == 1; s = s.replace(old2, new2)
s = s.replace('usage: test_b.py SEED SECONDS', 'This is test_b.py with two more assertions for the signings of the kind 5: the three parts of F and of F\' have equal sums,\nand their number is at most 2 m(F) m(F\').   usage: test_b2.py SEED SECONDS')
open(p, 'w').write(s)
print('patched')
