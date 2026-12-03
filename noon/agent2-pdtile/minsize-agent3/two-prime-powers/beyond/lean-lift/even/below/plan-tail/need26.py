# need26.py : with sb's own numbers (mode bs) the table fails at forty in the row (14,14,12), which takes NP(26) twice.
# How large may NP(26) be so that every even size up to 120 closes, all else as in mode bs?  And with sa's NP*(26)?
import tailtab as tt
from math import isqrt


def run(f, m_to):
    T, _, _ = tt.start_state()
    res = []
    for m in range(25, m_to + 1):
        if m % 2:
            u = tt.U_of(m)
            u -= u % 2
            T.NUo[m] = u
            best = bos = -1
            for sp, kind, v, w in T.odd_rows(m):
                best = max(best, v)
                bos = max(bos, w)
            T.b[m] = u + best
            T.os[m] = min(u + bos, T.b[m])
        else:
            T.NP[m] = f(m)
            Zm = tt.Z(m)
            best = max(e + s + iii for sp, kind, e, s, iii, by in T.even_rows(m))
            X = Zm + T.NP[m] + best
            T.b[m] = X
            res.append((m, X * X * m < 4 ** m, tt.share_up(X, m)))
    return res


fbs = tt.np_choice('bs')
fa = tt.np_choice('a')


def with26(v):
    return lambda m: v if m == 26 else fbs(m)


r = run(with26(fa(26)), 120)
print('RESULT mode bs with sa\'s NP*(26) = %d in the place of J\'s %d: fails at %s; largest share %.5f at %d' % (
    fa(26), fbs(26), [m for m, ok, s in r if not ok] or 'none', max(s for m, ok, s in r), max(r, key=lambda t: t[2])[0]))
lo, hi = fa(26), fbs(26)      # closes at lo, fails at hi
while hi - lo > 2:
    mid = (lo + hi) // 4 * 2
    if all(ok for m, ok, s in run(with26(mid), 120)):
        lo = mid
    else:
        hi = mid
print('RESULT largest even NP(26) with which mode bs closes at every even size up to 120: %d (fails with %d); as a share of J\'s number %.4f, of C(26,13) %.5f, of 2^26 %.7f' % (
    lo, hi, lo / fbs(26), lo / tt.Z(26), lo / 2 ** 26))
