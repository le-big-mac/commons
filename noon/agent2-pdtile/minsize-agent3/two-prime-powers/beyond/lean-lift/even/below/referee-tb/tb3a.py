# tb3a.py : U(r) three ways; sa's table; both statements formed and held against the author's files of numbers
import time
from math import isqrt
import tbrules as R
import tbrun as V
import tb3
t0 = time.time()
# U
uv, uc = R.read_ru()
mine = [tb3.U_grouped(r) for r in range(5, 41, 2)]
print('U(5..39) and counts by the grouped count = R\'s printed:', [u for u, c in mine] == uv, [c for u, c in mine] == uc)
exp = all(R.U(r) == tb3.U_grouped(r) for r in range(5, 48, 2))
print('grouped count = every pattern written out (my first program), r = 5..47, U and number of patterns:', exp)
au = {}
for l in open(tb3.D200 + 'u-odd.tsv', encoding='utf-8'):
    c = l.split('\t')
    if c[0].isdigit(): au[int(c[0])] = (int(c[1]), int(c[2]))
d = [r for r in range(5, 200, 2) if au[r] != tb3.U_grouped(r)]
print('against the author\'s u-odd.tsv, odd r from 5 to 199 (U and count): sizes', len(range(5, 200, 2)), 'differences', len(d), d[:5])
print('U(41) =', tb3.UCACHE[41], ' U(199) =', tb3.UCACHE[199], ' patterns at 199:', tb3.U_grouped(199)[1])
print('U(r) even for every odd r from 5 to 199:', all(tb3.UCACHE[r] % 2 == 0 for r in range(5, 200, 2)))
# sa
star, circ, col = tb3.read_sa()
print('sa table: sizes', min(star), 'to', max(star), 'rows', len(star), '; NP° column is number', col)
print('NP*(26..40):', [star[m] for m in range(26, 41, 2)])
print('NP°(26..40):', [circ[m] for m in range(26, 41, 2)])
print('NP*(10..24):', [star[m] for m in range(10, 25, 2)], ' NP°(10..24):', [circ[m] for m in range(10, 25, 2)])
print('all NP*, NP° even:', all(v % 2 == 0 for v in star.values()) and all(v % 2 == 0 for v in circ.values()), '; NP° >= NP* everywhere:', all(circ[m] >= star[m] for m in star))
star0, circ0, _ = tb3.read_sa(tb3.SA0) if True else (None, None, None)
print('final table against the table as returned (NP*): differing sizes', [(m, star0[m], star[m]) for m in star if star0.get(m) != star[m]])

def numbers_file(name):
    out = {}
    for l in open(tb3.D200 + name, encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if c[0].isdigit(): out[int(c[0])] = c
    return out

for which, fname in (('star', 'numbers-200-star.tsv'), ('circ', 'numbers-200-circ.tsv')):
    t1 = time.time()
    T, out = tb3.build(which)
    nf = numbers_file(fname)
    diff = 0
    for m in range(18, 201):
        c = nf[m]
        if m % 2 == 0:
            X = out[m]['X']
            sp = '(' + ','.join(str(t) for t in out[m]['at'][0]) + ')'
            ok = (int(c[2]) == T.NP[m] and int(c[3]) == X and c[4] == sp and int(c[6]) == X - R.Z(m)
                  and c[10] == '%d.%05d' % divmod(tb3.share(X, m), 100000) and int(c[11]) == tb3.limit(m)
                  and (c[12] == 'yes') == (X * X * m < 4 ** m) and len(out[m]['at']) == 1)
        else:
            sp = '(' + ','.join(str(t) for t in out[m]['at'][0]) + ')'
            so = '(' + ','.join(str(t) for t in out[m]['osat'][0]) + ')'
            ok = (int(c[2]) == T.NUo[m] and int(c[3]) == out[m]['b'] and c[4] == sp and int(c[7]) == out[m]['os'] and c[8] == so
                  and len(out[m]['at']) == 1 and len(out[m]['osat']) == 1)
        if not ok:
            diff += 1; print('DIFF', which, m, c[:9])
    X = {m: out[m]['X'] for m in tb3.EVEN}
    notclosing = [m for m in tb3.EVEN if not X[m] ** 2 * m < 4 ** m]
    sh = {m: tb3.share(X[m], m) for m in tb3.EVEN}
    top = sorted(tb3.EVEN, key=lambda m: -sh[m])[:6]
    ev = all(v % 2 == 0 for dct in (T.b, T.NP, T.NUo, T.os) for k, v in dct.items() if k <= 200)
    print('== statement', which, ': sizes 18..200 against', fname, ': differences', diff, '| rows formed', T.nrows,
          '| even sizes 26..200:', len(tb3.EVEN), '| not closing:', notclosing)
    print('   largest shares (m, share*1e5):', [(m, sh[m]) for m in top], '| share at 200:', sh[200])
    print('   X(26) =', X[26], ' X(40) =', X[40], ' X(100) =', X[100])
    print('   room at 26, 30, 40:', [tb3.limit(m) - X[m] for m in (26, 30, 40)])
    print('   every b, NP, NU, os up to 200 even:', ev, '| os capped by b below 18:', T.capped, '| os(15), os(17):', T.os[15], T.os[17])
    print('   b(18), b(20), b(22), b(24):', [T.b[r] for r in (18, 20, 22, 24)], '| (b, os) at 19, 21, 23, 25, 27:', [(T.b[r], T.os[r]) for r in (19, 21, 23, 25, 27)])
    tk = set()
    for m in range(18, 201): tk |= out[m]['took']
    _, t15 = R.form(T, 15); _, t17 = R.form(T, 17); tk |= t15 | t17
    print('   taken of T24: b', sorted(r for k, r in tk if k == 'b' and r <= 17), '| NP', sorted(r for k, r in tk if k == 'NP' and r <= 24),
          '| NU', sorted(r for k, r in tk if k == 'NU' and r <= 23), '| os', sorted(r for k, r in tk if k == 'os' and r <= 13))
    print('   largest rows, every even size 18..200, three even classes:', all(len(out[m]['at'][0]) == 3 and all(t % 2 == 0 for t in out[m]['at'][0]) for m in range(18, 201, 2)))
    print('   odd sizes 19..199: b at (r-2,1,1):', all(out[r]['at'] == [(r - 2, 1, 1)] for r in range(19, 200, 2)), '| os at (r-5,5) from 23:', all(out[r]['osat'] == [(r - 5, 5)] for r in range(23, 200, 2)),
          '| b(r) = NU(r) + Z(r-1) + NP(r-1):', all(T.b[r] == T.NUo[r] + R.Z(r - 1) + T.NP[r - 1] for r in range(19, 200, 2)))
    print('   seconds:', round(time.time() - t1, 1))
print('total seconds:', round(time.time() - t0, 1))
