"""R20b, after the reports: named multisets through frame24.analyse, struct24.check and after24.check2 (every clause of
the three ASSERTED), each over all 2^24 signings:
 the record on Z_467775 and the record reduced to Z_42525 (referee z20a's 3206100 of Z20's Remark 10);
 referee r20ba's two multisets of case (delta2) (Z_5775: |S| = 946; Z_525: 468 signings of N'(A) outside A(A)), read from its
 report and from its output t3-delta2-s21.out, and its multiset of case (delta1) with U22's kind 17 on Z_1785 (its part 5);
 the class of Z20's Fact 8 (a) on Z_467775 with 11 laid as ten classes of two and the pairs on the eleventh, the pairs placed
 modulo 7 for each of the first five rows of Statement 9 and with a pair over two classes (|Z(C)| = 31850, X_W = 31848).
usage: t_after.py"""
import time
from collections import Counter
import cnt24b as c, frame24, struct24, after24
t0 = time.time()
REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
U22C = [630, 651, 63, 1260, 672, 84, 1281, 693, 105, 1302, 126, 1323, 1326, 735, 147, 153, 756, 765, 1377, 816]
CZ = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
miss = [v for v in range(5) if all(x % 5 != v for x in CZ)][0]
cnt7 = Counter(x % 7 for x in CZ); twos = sorted(v for v in cnt7 if cnt7[v] == 2); fours = sorted(v for v in cnt7 if cnt7[v] == 4)
order = sorted(range(20), key=lambda i: CZ[i]); r11 = [None] * 20
for k, i in enumerate(order): r11[i] = 1 + k // 2
def fact8(p7):
    B = [c.crt([3 * (x % 81), x % 25, x % 7, r11[i]], [243, 25, 7, 11]) for i, x in enumerate(CZ)]
    return B + [c.crt([1, miss, p7[0], 0], [243, 25, 7, 11]), c.crt([1, miss, p7[1], 0], [243, 25, 7, 11]), c.crt([2, miss + 5, p7[2], 0], [243, 25, 7, 11]), c.crt([2, miss + 5, p7[3], 0], [243, 25, 7, 11])]
CASES = [
 ('the record', 467775, REC, dict(out=501954, S=7714)),
 ('the record reduced modulo 42525', 42525, [x % 42525 for x in REC], dict(out=501944, T=335920, S=7712, W=127392, Np=30920)),
 ("referee r20ba's multiset of (delta2) on Z_5775", 5775, [225, 1830, 5610, 3840, 3426, 4131, 3036, 3816, 3627, 2652, 5277, 4377, 4428, 3978, 4503, 3903, 1179, 1404, 5304, 4629, 2170, 1246, 245, 5096], dict(S=946, NnotE=432)),
 ("referee r20ba's multiset of (delta2) on Z_525", 525, [225, 255, 60, 240, 351, 381, 336, 291, 477, 327, 477, 27, 453, 153, 153, 153, 54, 54, 54, 279, 70, 121, 245, 296], dict(S=468, NnotE=468)),
 ("referee r20ba's multiset of (delta1) with the kind 17 on Z_1785", 1785, U22C + [85, 49, 644, 1394], dict(S=2, nS5=0)),
 ('Fact 8 (a) with 11, row 1: the pairs on two classes of two', 467775, fact8((twos[0], twos[0], twos[1], twos[1])), dict(out=501450, S=7202)),
 ('Fact 8 (a) with 11, row 2: the pairs on a class of four and a class of two', 467775, fact8((fours[0], fours[0], twos[0], twos[0])), dict(out=501322, S=7202)),
 ('Fact 8 (a) with 11, row 3: the pairs on two classes of four', 467775, fact8((fours[0], fours[0], fours[1], fours[1])), dict(out=501202, S=7202)),
 ('Fact 8 (a) with 11, row 4: both pairs on one class of two', 467775, fact8((twos[0],) * 4), dict(out=501578, S=7458)),
 ('Fact 8 (a) with 11, row 5: both pairs on one class of four', 467775, fact8((fours[0],) * 4), dict(out=501418, S=7426)),
 ('Fact 8 (a) with 11, both pairs over the same two classes of two', 467775, fact8((twos[0], twos[1], twos[0], twos[1])), dict(XW=31848, ZC=31850)),
 ('Fact 8 (a) with 11, P over two classes of two, P\' on a class of four', 467775, fact8((twos[0], twos[1], fours[0], fours[0])), dict(XW=31848, ZC=31850)),
]
for name, n, B, exp in CASES:
    B, j0 = frame24.order_row(B, n)
    r = frame24.analyse(B, n, j0); out = struct24.check(r); info = after24.check2(r, out)
    a = out['inf']['A']; a2 = out['inf']['A2']
    got = dict(out=r['out_F0'], T=r['T'], S=r['S'], W=r['W'], Np=r['Np'], XW=r['XW'], ZC=r['ZC'], nS5=info['nS5'], NnotE=max(a['NnotE'], a2['NnotE']))
    for k, v in exp.items(): assert got[k] == v, (name, k, got[k], v)
    s5S = None
    print('%s (Z_%d, case %s): Bad minus F_0 = %d = T %d + S %d + W %d + N\' %d; X_W = %d, |Z(C)| = %d; |S_5| = %d; values of eta (eta\') taken twice: %d (%d); |N\'(A)| = %d, |A(A)| = %d, |Exc(A)| = %d; signings of A (A\') with g prime to 7: %d (%d); |A(B)| = %d%s' % (
        name, n, out['pl'], r['out_F0'], r['T'], r['S'], r['W'], r['Np'], r['XW'], r['ZC'], info['nS5'], r['eta_twice_A'], r['eta_twice_A2'], a['N'], a['nE'], r['ExcA'], info['ng7_A'], info['ng7_A2'], r['AB'],
        ('; row: %s; its bound %d: %s' % (info['row'], info['bound'], 'EQUAL' if info['bound'] == r['out_F0'] else '%d below' % (info['bound'] - r['out_F0']))) if info['bound'] else ''), flush=True)
print('ALL ASSERTIONS HELD on %d multisets; %.0f s' % (len(CASES), time.time() - t0))
