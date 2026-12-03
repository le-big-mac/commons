# t3_single.py -- test: single rows at sizes very far out (where the rising rows have reached their cap), exact numbers
# by the rules with the hypothesis numbers, against the constant of the hypothesis and, for the rows of part (P3),
# against the hand constant.
# usage: t3_single.py circ|star NU_NUMERATOR SIZE [SIZE ...]   (even sizes; the odd rows are formed at SIZE + 1)
import sys, time
from fractions import Fraction as F
import tail_lib as tl
import hand_lib as hl

which, nun = sys.argv[1], int(sys.argv[2])
hyp = dict(tl.HYP)
hyp['nu'] = F(nun, 1000000)
N = tl.Numbers(which, hyp)
con = hl.constants(hyp['nu'])
print('# statement %s, nu = %s' % (which, hyp['nu']))
for m in [int(t) for t in sys.argv[3:]]:
    assert m % 2 == 0
    t0 = time.time()
    for sp in ((m - 4, 2, 2), (m - 20, 10, 10), (m - 22, 11, 11), (m - 24, 13, 11), (m - 26, 13, 13), (m - 202, 191, 11),
               (m - 202, 101, 101), (m - 402, 201, 201), (m - 204, 201, 3), (m - 5, 5), (m - 2, 1, 1)):
        k, v = tl.even_row(N, sp)
        cs = hl.case_of(sp)
        val = F(v, tl.M(m))
        ok = val <= hl.UB and (cs is None or val <= con[cs[0]])
        print('m = %d  %-22s %s  exact row / Z(m) = %.6f  %s  ok: %s' % (
            m, sp, k, float(val), 'family of (P2)' if cs is None else 'case %s, hand constant %.6f' % (cs[0], float(con[cs[0]])), ok))
        tl._rows.clear()
    mo = m + 1
    for sp in ((mo - 2, 1, 1), (mo - 2, 2), (mo - 5, 5), (mo - 6, 3, 3), (mo - 26, 13, 13), (mo - 4, 2, 2), (mo - 202, 192, 10),
               (mo - 202, 190, 12), (mo - 203, 202, 1), (mo - 207, 202, 5)):
        sp = tuple(sorted(sp, reverse=True))
        k, v, w = tl.odd_row(N, sp)
        cs = hl.case_of(sp)
        val, valo = F(v, tl.M(mo)), F(w, tl.M(mo))
        ok = val <= hl.WB and valo <= hl.VB and (cs is None or (val <= con[cs[0]] and valo <= con[cs[1]]))
        print('m = %d  %-22s %s  exact row / M(m) = %.6f, (O6) number / M(m) = %.6f  %s  ok: %s' % (
            mo, sp, k, float(val), float(valo),
            'family of (P2)' if cs is None else 'cases %s, %s, hand constants %.6f, %.6f' % (
                cs[0], cs[1], float(con[cs[0]]), float(con[cs[1]])), ok))
        tl._rows.clear()
    print('  (%.1f s)' % (time.time() - t0))
