# fprime_test.py -- TEST of the hand estimates (f')1, (f')2a, (f')2b: at given even sizes, EVERY first split of
# one even and two odd classes (each at least three) that is not heavy, by the integer program, with its case;
# the largest share of each case against the estimate of p3-circ.out.  (With "low" after a size: only the rows
# with z <= m/20, the cases 2a and 2b.)
# usage: fprime_test.py which m1[low] m2[low] ...
import sys, time
from l2lib import *

which = sys.argv[1]
args = sys.argv[2:]
sizes = [int(a.replace('low', '')) for a in args]
T = load(which, maxsize=max(sizes))
EST = {"(f')1": Fr(150417, 10**6), "(f')2a": Fr(239028, 10**6), "(f')2b": Fr(76865, 10**6)}
ok = True
for a in args:
    low = a.endswith('low')
    m = int(a.replace('low', ''))
    assert m % 2 == 0 and m > 600
    t0 = time.time()
    unit = T.M[m]; own = T.NP[m]
    best = {}; cnt = {}
    zmax = m // 20 if low else m // 2
    for z in range(3, zmax + 1, 2):
        for y in range(z, m - z - 1, 2):
            x = m - y - z
            if x < 2:
                break
            sp = tuple(sorted((x, y, z), reverse=True))
            if heavy(sp):
                continue
            k, n = even_row(T, sp)
            assert k == 'e2o'
            case = "(f')1" if 20 * z > m else ("(f')2a" if z <= x else "(f')2b")
            cnt[case] = cnt.get(case, 0) + 1
            if n > best.get(case, (-1,))[0]:
                best[case] = (n, (x, y, z))
    for case in sorted(best):
        sh = Fr(own + best[case][0], unit)
        if sh > EST[case]:
            ok = False
        print('m = %d%s\t%s\trows %d\tlargest share %s at (x,y,z) = %s\testimate %s\t%s'
              % (m, ' (z <= m/20 only)' if low else '', case, cnt[case], dec(sh), best[case][1], dec(EST[case]), 'below' if sh <= EST[case] else 'ABOVE THE ESTIMATE'))
    print('# m = %d: seconds %.1f' % (m, time.time() - t0))
    sys.stdout.flush()
print('# RESULT:', 'no row above the estimate of its case' if ok else 'A ROW IS ABOVE THE ESTIMATE OF ITS CASE')
