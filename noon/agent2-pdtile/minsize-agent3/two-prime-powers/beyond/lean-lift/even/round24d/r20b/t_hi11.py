"""R20b: is 501578 attained when X_W > 31848?  One multiset on Z_467775 = Z_(3^5*5^2*7*11): the class C of Z20's Fact 8 (a)
(residues modulo 81 times 3, modulo 25 and modulo 7 as they are: FORM(1) with the list (4,4,4,2,2,2,2)), laid modulo 11 as ten
classes of two; the two pairs, each of two equal elements, in the fifth class modulo 5, both on ONE class of two of C modulo 7,
and both in the eleventh class modulo 11 (so B is (6,4,4,4,2,2,2) at 7 and (4,2^10) at 11).  Every clause of frame24.analyse
and struct24.check asserted; the count is printed and held against 501578 = 335920 + 127400 + 7458 + 30800.
A second multiset: the same with the pairs on two classes of two modulo 7 (B is (4,4,4,4,4,2,2) at 7): at most 501452.
A third: both pairs on one class of four of C modulo 7 (B is (8,4,4,2,2,2,2) at 7): at most 501418.
usage: t_hi11.py"""
import time
from collections import Counter
import cnt24b as c, frame24, struct24
t0 = time.time(); n = 467775
CZ = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
miss = [v for v in range(5) if all(x % 5 != v for x in CZ)][0]
cnt7 = Counter(x % 7 for x in CZ); twos = sorted(v for v in cnt7 if cnt7[v] == 2); fours = sorted(v for v in cnt7 if cnt7[v] == 4); assert sorted(cnt7.values()) == [2, 2, 2, 2, 4, 4, 4]
order = sorted(range(20), key=lambda i: CZ[i]); r11 = [None] * 20
for k, i in enumerate(order): r11[i] = 1 + k // 2                       # ten classes of two modulo 11; the class 0 is for the pairs
for name, (a7, b7), exp in (('both pairs on one class of two of C modulo 7', (twos[0], twos[0]), 501578), ('the pairs on two classes of two of C modulo 7', (twos[0], twos[1]), 501452), ('both pairs on one class of four of C modulo 7', (fours[0], fours[0]), 501418)):
    B = [c.crt([3 * (x % 81), x % 25, x % 7, r11[i]], [243, 25, 7, 11]) for i, x in enumerate(CZ)]
    B += [c.crt([1, miss, a7, 0], [243, 25, 7, 11])] * 2 + [c.crt([2, miss + 5, b7, 0], [243, 25, 7, 11])] * 2
    r = frame24.analyse(B, n, 1); out = struct24.check(r)
    print('%s: %s' % (name, struct24.line(r, out)))
    print('   Bad minus F_0 = %d (%d bad signings in all); the bound of its row: %d; Statement 7\': (level, Q_7, signings of S with eta bad at 7^l and not in Pure, signings of A bad at 7^l outside F_0) = %s' % (r['out_F0'], r['total'], exp, out['q7']), flush=True)
    assert r['out_F0'] <= exp and out['bound'] == exp
    print('   ' + ('EQUAL to the bound of its row' if r['out_F0'] == exp else '%d below the bound of its row' % (exp - r['out_F0'])))
print('%.0f s' % (time.time() - t0))
