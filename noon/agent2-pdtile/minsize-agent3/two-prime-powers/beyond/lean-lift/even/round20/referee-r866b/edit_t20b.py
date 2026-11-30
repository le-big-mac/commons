# one-off edit of my own t20.py: the assertions that follow from Claim K of my report
s = open('t20.py').read()
a = "        assert TX <= tau, ('(c): T_X above tau', B, n, TX, tau)\n"
assert s.count(a) == 1
s = s.replace(a, a + "        assert TX <= list_c.FF(kX, kY, kZ) + 2, ('Claim K: T_X above FF + 2', B, n, TX)\n"
                     "        bump('c: FF + 2', min_FF2_minus_TX=list_c.FF(kX, kY, kZ) + 2 - TX)\n")
a = "        assert Sp <= 90, ('the referee\\'s 90 under (4,4,4,4,4) fails', B, n, Sp)\n"
assert s.count(a) == 1
s = s.replace(a, a + "        _i, _kX, _kY, _kZ = fg\n"
                     "        assert TX <= list_c.FF(_kX, _kY, _kZ) + 2 and TY <= list_c.FF(_kY, _kX, _kZ) and TZ <= list_c.FF(_kZ, _kX, _kY), ('Claim K under (4,4,4,4,4) fails', B, n, TX, TY, TZ)\n"
                     "        assert Sp <= 66, ('the referee\\'s 66 under (4,4,4,4,4) fails', B, n, Sp)\n")
open('t20.py', 'w').write(s)
print('edited')
