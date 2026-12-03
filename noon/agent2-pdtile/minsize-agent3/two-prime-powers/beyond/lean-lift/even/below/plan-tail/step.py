# step.py : the induction step, tried by program.
# Inputs of a row of size m: for sizes r <= YS the numbers of the table (state-MODE.pkl); for every size r > YS only the
# HYPOTHESIS: O(r) <= U*Z(r) (r even), b(r) <= W*M(r), os(r) <= WOS*M(r) (r odd), NP(r) <= NUc*Z(r) (r even),
# NU(r) <= UO*M(r) (r odd); each as the integer part (lowered to an even number).  Since every rule is monotone in its
# inputs, the largest row at m formed from these inputs bounds the largest row of any table that satisfies the hypothesis.
# The step holds at m if every row is <= U*Z(m) (m even), <= W*M(m) and (os) <= WOS*M(m) (m odd).
# usage: step.py MODE YS U W WOS NUc UO M_FROM M_TO STEP [OUT]
import sys, pickle
from fractions import Fraction
import tailtab as tt

mode, YS = sys.argv[1], int(sys.argv[2])
U, W, WOS, NUc, UO = [Fraction(t) for t in sys.argv[3:8]]
m_from, m_to, stp = int(sys.argv[8]), int(sys.argv[9]), int(sys.argv[10])
import __main__
__main__.Tab = tt.Tab
with open('state-%s.pkl' % mode, 'rb') as fh:
    T, mreached = pickle.load(fh)
assert mreached >= YS


def fl(fr, x):
    v = fr.numerator * x // fr.denominator
    return v - v % 2


H = tt.Tab()
for r in range(0, YS + 1):
    if r in T.b:
        H.b[r] = T.b[r]
    if r in T.NP:
        H.NP[r] = T.NP[r]
    if r in T.NUo:
        H.NUo[r] = T.NUo[r]
    if r in T.os:
        H.os[r] = T.os[r]
for r in range(YS + 1, m_to + 1):
    if r % 2 == 0:
        H.b[r] = tt.Z(r) + fl(U, tt.Z(r))
        H.NP[r] = fl(NUc, tt.Z(r))
    else:
        H.b[r] = fl(W, tt.M(r))
        H.os[r] = fl(WOS, tt.M(r))
        H.NUo[r] = fl(UO, tt.M(r))

print('# mode %s, table sizes <= %d; hypothesis beyond: U=%s W=%s WOS=%s nu=%s u=%s' % (mode, YS, U, W, WOS, NUc, UO))
print('# even m: m, largest row/Z(m), row, ok; then the largest by kind: heavy (y+z<=YS or c<=YS) and other')
print('# odd m:  m, largest row/M(m), row, ok, largest os number/M(m), row, ok')
allok = True
first_bad = None
for m in range(m_from, m_to + 1, stp):
    if m % 2 == 0:
        Zm = tt.Z(m)
        npm = H.NP[m]
        best = (-1, None)
        kinds = {}
        for sp, kind, e, s, iii, by in H.even_rows(m):
            v = npm + e + s + iii
            heavy = (len(sp) == 1) or (sum(sp[1:]) <= YS)
            k = (kind, 'heavy' if heavy else 'other')
            if v > kinds.get(k, (-1, None))[0]:
                kinds[k] = (v, sp)
            if v > best[0]:
                best = (v, sp)
        ok = best[0] * U.denominator <= U.numerator * Zm
        allok &= ok
        if not ok and first_bad is None:
            first_bad = m
        print('%d\t%.5f\t%s\t%s\t%s' % (m, best[0] / Zm, best[1], 'ok' if ok else 'NO',
                                        '  '.join('%s/%s %.5f %s' % (k[0], k[1], v[0] / Zm, v[1]) for k, v in sorted(kinds.items()))))
    else:
        Mm = tt.M(m)
        u = H.NUo[m]
        best = (-1, None)
        bos = (-1, None)
        for sp, kind, v, w in H.odd_rows(m):
            if v > best[0]:
                best = (v, sp)
            if w > bos[0]:
                bos = (w, sp)
        ok1 = (u + best[0]) * W.denominator <= W.numerator * Mm
        ok2 = (u + bos[0]) * WOS.denominator <= WOS.numerator * Mm
        allok &= ok1 and ok2
        if not (ok1 and ok2) and first_bad is None:
            first_bad = m
        print('%d\t%.5f\t%s\t%s\t%.5f\t%s\t%s' % (m, (u + best[0]) / Mm, best[1], 'ok' if ok1 else 'NO',
                                                  (u + bos[0]) / Mm, bos[1], 'ok' if ok2 else 'NO'))
print('RESULT step holds at every m of %d..%d (step %d): %s%s' % (m_from, m_to, stp, allok,
                                                                 '' if allok else '; first failure at %d' % first_bad))
