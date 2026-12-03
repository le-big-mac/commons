# Referee's table: tau(m), tau*(m), the even number, F5, F2, the bound of Lemma 4 (b), for even m in a range.
import sys
from fractions import Fraction as Fr
from math import comb
import rlib as L

m0, m1 = int(sys.argv[1]), int(sys.argv[2])
detail = [int(x) for x in sys.argv[3:]]


def f7(x):
    return '%.7f' % float(x)


def name(pat):
    return '*'.join(('%d' % p if j == 1 else '%d^%d' % (p, j)) for p, j in pat)


print('sum of the base weights over the list of eighteen (7 at 1/1024): %.9f = %s' % (
    float(sum(L.base_weight(p) for p in L.LIST18)), sum(L.base_weight(p) for p in L.LIST18)))
print('the same with 7 at 4097/8388608: %.9f' % float(sum(L.base_weight(p, True) for p in L.LIST18)))
print('rho = %.9f = %s' % (float(L.RHO), L.RHO))
print()
print('m | tau | tau/c_m | tau* | tau*/c_m | even number | tau*<=0.0034766 | tau*/c_m<=0.035 | tau/c_m<=0.035 | '
      'pattern 5 in tau* (where) | F5 (list) | F2 (lists) | F2 = c_(m-9)/128 | L4b(m,2)')
prev = None
for m in range(m0, m1 + 1, 2):
    t, terms = L.tau(m)
    ts, five = L.tau_star(m, terms)
    cm = L.c(m)
    even = 2 * ((ts * 2 ** (m - 1)).numerator // (ts * 2 ** (m - 1)).denominator)
    f5, l5 = L.F5(m)
    f2, l2 = L.F2(m)
    print('%d | %s | %.6f | %s | %.6f | %d | %s | %s | %s | %.7f %s | %d %s | %.9f %s | %s | %.7f' % (
        m, f7(t), float(t / cm), f7(ts), float(ts / cm), even,
        'yes' if ts <= Fr(34766, 10 ** 7) else 'no', 'yes' if ts <= Fr(35, 1000) * cm else 'no',
        'yes' if t <= Fr(35, 1000) * cm else 'no',
        float(five[0]), five[1], f5, l5, float(f2), l2, f2 == L.c(m - 9) / 128, float(L.L4b(m, 2))))
    if prev is not None:
        assert t <= prev, ('tau increases', m)
    prev = t
    if m in detail:
        print('   terms at m = %d in units of 1e-6 * 2^m:' % m)
        for pat, v, arg in terms:
            print('      %-10s %10.3f at (k, N) = %s' % (name(pat), float(v) * 1e6, arg))
        print('      rest       %10.3f' % (float(L.RHO) * 1e6))
        print('      GHAT(%d) = %.6e at %s' % (m, float(L.Ghat(m)[0]), L.Ghat(m)[1]))
        for k in range(2, 8):
            tN, a = L.Tmax(m, ((5, 1),), konly=k)
            print('      pattern 5, k = %d: max_N t = %.7f at %s; Lemma 4 (b) = %.7f (PhiA %.7f, C0 %.7f, PhiC %.7f)%s' % (
                k, float(tN), a, float(L.L4b(m, k)), float(L.PhiA(m, k)), float(L.C0(m, k)), float(L.PhiC(m, k)),
                '; F2 = %.7f' % float(L.F2(m)[0]) if k == 2 else ''))
    sys.stdout.flush()
print('tau non-increasing on the range: asserted')
