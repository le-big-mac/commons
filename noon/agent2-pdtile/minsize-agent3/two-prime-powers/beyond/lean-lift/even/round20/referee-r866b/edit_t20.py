# one-off edit of my own t20.py: add the assertions of my finer (unrefereed) counts
s = open('t20.py').read()
a = "import cyc, pieces20, list_c\n"
assert s.count(a) == 1
s = s.replace(a, "import cyc, pieces20, list_c, list_c2\n")
a = "        assert Sp <= 768 and Sp + list_c.NB(s) <= 2624\n"
assert s.count(a) == 1
s = s.replace(a, a + "        fine = tau + min(4 * nXY, 8 * list_c2.max_restr(kY, kX)) + min(4 * nXZ, 8 * list_c2.max_restr(kZ, kX))\n"
                     "        assert TY <= 8 * list_c2.max_restr(kY, kX) and TZ <= 8 * list_c2.max_restr(kZ, kX), ('finer T_Y, T_Z fail', B, n)\n"
                     "        assert Sp <= fine <= 528, ('finer (c) fails', B, n, Sp, fine)\n"
                     "        bump('c: finer bound', min_fine_minus_Sp=fine - Sp)\n")
a = "        assert Sp <= 456, ('the referee\\'s 456 fails', B, n, Sp)\n"
assert s.count(a) == 1
s = s.replace(a, a + "        assert Sp <= (324 if info[wl]['n5'] == 32 else 448), ('the referee\\'s 448 / 324 fails', B, n, Sp)\n")
a = "    # Theorem R866\n"
assert s.count(a) == 1
s = s.replace(a, "    if is44444:\n        assert Sp <= 90, ('the referee\\'s 90 under (4,4,4,4,4) fails', B, n, Sp)\n        bump('(4,4,4,4,4), all', Sp=Sp, Np=Np, SpNp=Sp + Np, total=p['total'], outside=p['outside'])\n" + a)
open('t20.py', 'w').write(s)
print('edited')
