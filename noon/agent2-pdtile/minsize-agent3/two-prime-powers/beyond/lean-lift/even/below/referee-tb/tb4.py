# tb4.py : second look at T200. The quotients from 150 on, the row (196,2,2) of 200 in parts, os from 19 on, the label count,
# and the runs of Remark S that the author added (referee tb's program)
import gzip
from fractions import Fraction as F
from math import comb
import tbrules as R
import tb3
EV = tb3.EVEN
def q6(fr):               # a fraction to six places, rounded to the nearest
    n = (fr * 10 ** 6 + F(1, 2)).__floor__()
    return '%d.%06d' % divmod(n, 10 ** 6)
def M(r): return comb(r, r // 2)
res = {}
for w in ('star', 'circ'):
    T, out = tb3.build(w, keep=True); res[w] = (T, out)
    X = {m: out[m]['X'] for m in range(18, 201, 2)}
    OZ = {m: F(X[m] - R.Z(m), R.Z(m)) for m in range(150, 201, 2)}
    NPZ = {m: F(T.NP[m], R.Z(m)) for m in range(150, 201, 2)}
    bM = {r: F(T.b[r], M(r)) for r in range(151, 200, 2)}; oM = {r: F(T.os[r], M(r)) for r in range(151, 200, 2)}; uM = {r: F(T.NUo[r], M(r)) for r in range(151, 200, 2)}
    fall = lambda d: all(d[k + 2] < d[k] for k in sorted(d)[:-1])
    lo = min(NPZ, key=lambda m: NPZ[m]); hi = max(NPZ, key=lambda m: NPZ[m])
    print('== (%s) ==' % w)
    print('O/Z: at 150 %s, at 200 %s, falls at every step: %s' % (q6(OZ[150]), q6(OZ[200]), fall(OZ)))
    print('NP/Z from 150 to 200: least %s at %d, largest %s at %d; at 200 %s' % (q6(NPZ[lo]), lo, q6(NPZ[hi]), hi, q6(NPZ[200])))
    print('b/M: at 151 %s, at 199 %s, falls: %s | os/M: %s, %s, falls: %s | U/M: %s, %s, falls: %s' % (q6(bM[151]), q6(bM[199]), fall(bM), q6(oM[151]), q6(oM[199]), fall(oM), q6(uM[151]), q6(uM[199]), fall(uM)))
    print('largest O/Z at which a size closes: at 150 %s, at 200 %s' % (q6(F(tb3.limit(150) - R.Z(150), R.Z(150))), q6(F(tb3.limit(200) - R.Z(200), R.Z(200)))))
    # rows of 200
    rows = sorted(out[200]['rows'], key=lambda t: -t[1])
    top, second = rows[0], rows[1]
    print('200: top row %s, second row %s with share %d against %d; (top - second)/Z = %s' % (top[0], second[0], tb3.share(R.Z(200) + second[1], 200), tb3.share(R.Z(200) + top[1], 200), q6(F(top[1] - second[1], R.Z(200)))))
    r150 = {sp: n for sp, n, o, p in out[150]['rows']}
    a150 = (top[0][0] - 50,) + top[0][1:]; b150 = (second[0][0] - 50,) + second[0][1:]
    if w == 'star':
        print('150: (138,6,6) and (146,2,2): difference / Z(150) = %s ; top row of 150: %s' % (q6(F(r150[(138, 6, 6)] - r150[(146, 2, 2)], R.Z(150))), out[150]['at']))
    p = [pp for sp, n, o, pp in out[200]['rows'] if sp == (196, 2, 2)][0]; n196 = [n for sp, n, o, pp in out[200]['rows'] if sp == (196, 2, 2)][0]
    Z200 = R.Z(200)
    parts = (F(T.NP[200], Z200), F(p['E'], Z200), F(p['II'], Z200), F(p['III'], Z200))
    assert p['III'] == 4 * (X[196] - R.Z(196))
    c = F(4 * R.Z(196), Z200)
    print('(196,2,2) of 200 in parts of Z(200): NP %s, E %s, S\' %s, III %s, in all %s | 4*Z(196)/Z(200) = %s | E / number = %.4f, III / number = %.4f | (NP+E+S\')/Z/(1 - that) = %s | O(200)/Z(200) = %s'
          % (q6(parts[0]), q6(parts[1]), q6(parts[2]), q6(parts[3]), q6(F(n196, Z200)), q6(c), p['E'] / n196, p['III'] / n196, q6((parts[0] + parts[1] + parts[2]) / (1 - c)), q6(OZ[200])))
    print('top rows from 170 to 200:', sorted(set((m - out[m]['at'][0][0],) + out[m]['at'][0][1:] for m in range(170, 201, 2))), '| first size with (m-4,2,2) on top:', min([m for m in EV if out[m]['at'][0][1:] == (2, 2) and out[m]['at'][0][0] == m - 4] or [None]))
    print('os(r) = NU(r) + 8*b(r-5) at every odd r from 19 to 199:', all(T.os[r] == T.NUo[r] + 8 * T.b[r - 5] for r in range(19, 200, 2)), '| os(19), os(21):', T.os[19], T.NUo[19] + 8 * T.b[14], T.os[21], T.NUo[21] + 8 * T.b[16])
# labels in the author's row file
cnt = {}
with gzip.open(tb3.D200 + 'rows-star.tsv.gz', 'rt', encoding='utf-8') as f:
    f.readline()
    for l in f:
        c = l.split('\t')
        if c[2].startswith('O5'): cnt[c[2]] = cnt.get(c[2], 0) + 1
print('labels beginning with O5 in rows-star.tsv.gz:', cnt, '| rows (a, c, 1) with a, c odd, odd sizes 19..199, by my count:', sum(1 for r in range(19, 200, 2) for sp in R.splits(r) if len(sp) == 3 and sp[2] == 1 and sp[0] % 2 == 1))
# Remark S: the author's added runs
def summ(out):
    X = {m: out[m]['X'] for m in EV}
    lost = [m for m in EV if not X[m] ** 2 * m < 4 ** m]
    sh = {m: tb3.share(X[m], m) for m in EV}
    mx = max(EV, key=lambda m: sh[m])
    return lost, (mx, sh[mx])
star, circ, _ = tb3.read_sa(); U = tb3.UCACHE; nuU = {r: U[r] for r in range(5, 25, 2)}
for first in (6, 4):
    print('(I°) from %d: lost %s largest share %s' % ((first,) + summ(tb3.build('circ', first=first)[1])))
for keep in ([22, 24], [20], []):
    low = {m: circ[m] for m in range(10, 25, 2) if m not in keep}
    print('(I°) keeping of T24 only NP%s, NP° elsewhere from 10, U for NU: lost %s largest share %s' % ((keep,) + summ(tb3.build('circ', np_low=low, nu_low=nuU)[1])))
lowS = {m: star[m] for m in range(10, 25, 2)}
print('(I*) Remark L form from 10, no os given: lost %s largest share %s' % summ(tb3.build('star', first=10, np_low=lowS, nu_low=nuU, os_given=False)[1]))
print('shares of (I°) at 26..38:', [tb3.share(res['circ'][1][m]['X'], m) for m in range(26, 39, 2)])
