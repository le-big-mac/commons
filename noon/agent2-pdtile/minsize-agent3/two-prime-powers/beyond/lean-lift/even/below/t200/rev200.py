# rev200.py -- numbers added at the revision after the referees' reports (new file names only; no file of the first
# return is written).  (a) the quotients from 150 on (referee ta's point 6), (b) the rows (m-4,2,2) in parts,
# (c) os(r) = NU(r) + 8 b(r-5) from 19 on, (d) the label "O5 (O3 number)", (e) referee tb's other starts and lighter
# forms, formed again.  Writes rev200.json (strings for the text) and prints.
import json, gzip
from math import comb
import inputs200, core200
import rowsb200 as Bf
from core200 import Z, fmt5, share5, xmax, Sw, ALL_ON

given = inputs200.t24_given()
gB, gNP, gNU, gOS = given
star, circ = inputs200.sa_rows()
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])
EV = list(range(26, 201, 2))
J = {}
q6 = lambda a, b: '%.6f' % (a / b)
M = lambda r: comb(r, r // 2)


def load(tag):
    d = {}
    for line in open('numbers-200-%s.tsv' % tag).read().split('\n'):
        if not line or line.startswith('#') or line.startswith('size'):
            continue
        f = line.split('\t')
        d[int(f[0])] = f
    return d


FILES = {'star': load('star'), 'circ': load('circ')}
for nm, NP in (('star', star), ('circ', circ)):
    res = core200.recursion(given, NP, U, 200)          # both functions, with the second rows
    H = res['H']
    d = FILES[nm]
    for s in range(18, 201):                             # the run is the run of the theorem: same numbers as the file
        if s % 2 == 0:
            assert res[s]['X'] == int(d[s][3]) and res[s]['NP'] == int(d[s][2])
        else:
            assert (res[s]['b'], res[s]['os'], res[s]['NU']) == (int(d[s][3]), int(d[s][7]), int(d[s][2]))
    # (a) quotients from 150 on
    oz = {m: (res[m]['X'] - Z(m), Z(m)) for m in range(150, 201, 2)}
    falls = all(oz[m][0] * oz[m - 2][1] < oz[m - 2][0] * oz[m][1] for m in range(152, 201, 2))
    J[nm + ':OZ150'] = q6(*oz[150]); J[nm + ':OZ200'] = q6(*oz[200]); J[nm + ':OZfalls'] = 'yes' if falls else 'NO'
    npz = {m: res[m]['NP'] / Z(m) for m in range(150, 201, 2)}
    lo = min(npz, key=npz.get); hi = max(npz, key=npz.get)
    J[nm + ':NPZ'] = 'between %.6f (at %d) and %.6f (at %d); %.6f at 200' % (npz[lo], lo, npz[hi], hi, npz[200])
    for key, col in (('BM', 'b'), ('OSM', 'os'), ('UM', 'NU')):
        sh = {r: (res[r][col], M(r)) for r in range(151, 200, 2)}
        fl = all(sh[r][0] * sh[r - 2][1] < sh[r - 2][0] * sh[r][1] for r in range(153, 200, 2))
        J[nm + ':' + key] = '%s at 151, %s at 199; falls at every step: %s' % (q6(*sh[151]), q6(*sh[199]), 'yes' if fl else 'NO')
    J[nm + ':XMAX'] = '%s at 150, %s at 200' % (q6(xmax(150) - Z(150), Z(150)), q6(xmax(200) - Z(200), Z(200)))
    for m in range(150, 201, 2):
        assert res[m]['X'] <= xmax(m)
    # (b) the row (m-4,2,2) and the two top rows
    sw = Sw(ALL_ON)
    for m in (150, 200):
        H.cur = m
        lab, E, II, III, N, row = Bf.even_pieces((m - 4, 2, 2), H, sw)
        assert III == 4 * (H.bv[m - 4] - Z(m - 4))
        zm = Z(m)
        c = 4 * Z(m - 4) / zm
        fix = (N + E + II) / zm / (1 - c)
        J['%s:ROW%d' % (nm, m)] = ('NP %s, E %s, S′ %s, III %s of Z(%d), in all %s; III = 4·O(%d) = %.6f·O(%d)/Z(%d); '
                                   '|E| is %.4f and 4·O(%d) is %.4f of the row\'s number; (NP + E + S′)/Z(%d) divided by (1 − %.6f) is %.6f, '
                                   'and O(%d)/Z(%d) of the table is %s' % (
                                       q6(N, zm), q6(E, zm), q6(II, zm), q6(III, zm), m, q6(row, zm), m - 4, c, m - 4, m - 4,
                                       E / row, m - 4, III / row, m, c, fix, m, m, q6(res[m]['X'] - zm, zm)))
        top, sec = res[m]['row'], res[m]['second']
        J['%s:SEC%d' % (nm, m)] = 'top row (%s), second row (%s) with share %s against %s; (top − second)/Z(%d) = %.6f' % (
            ','.join(map(str, res[m]['toprow'])), ','.join(map(str, sec[1])), fmt5(share5(zm + sec[0], m)),
            fmt5(share5(res[m]['X'], m)), m, (top - sec[0]) / zm)
        J['%s:GAP%d' % (nm, m)] = '%.6f' % ((top - sec[0]) / zm)
        J['%s:SECROW%d' % (nm, m)] = '(%s)' % ','.join(map(str, sec[1]))
        J['%s:SECSH%d' % (nm, m)] = fmt5(share5(zm + sec[0], m))
    # (c) os(r) = NU(r) + 8 b(r-5) at every odd r from 19 to 199 (b(14), b(16) of the "Given" at 19, 21)
    assert gB[5] == 8
    for r in range(19, 200, 2):
        assert res[r]['os'] == res[r]['NU'] + 8 * H.bv[r - 5], r
    J[nm + ':OS19'] = 'os(19) = %d = %d + 8·%d, os(21) = %d = %d + 8·%d' % (res[19]['os'], res[19]['NU'], H.bv[14], res[21]['os'], res[21]['NU'], H.bv[16])
    # (d) the rows labelled "O5 (O3 number)"
    n53 = n53r5 = 0
    for line in gzip.open('rows-%s.tsv.gz' % nm, 'rt'):
        f = line.split('\t')
        if f[2] == 'O5 (O3 number)':
            n53 += 1
            sp = [int(w) for w in f[1].strip('()').split(',')]
            assert sp[2] == 1 and sp[0] % 2 == 1 and sp[1] % 2 == 1 and int(f[3]) > 0
        if f[2] == 'O5 (R5 number)':
            n53r5 += 1
    J[nm + ':N53'] = str(n53)
    assert n53r5 == 0
    print(nm, {k: v for k, v in J.items() if k.startswith(nm)})


# (e) other starts and lighter forms (referee tb's point 6), formed again: function A alone
def rec2(NP, start, osgiven=True, override=None):
    H = core200.Hand()
    for r in range(1, start):
        H.bv[r] = gB[r]
    for r in range(2, 25, 2):
        H.npv[r] = gNP[r]
    for r in range(1, 24, 2):
        H.nuv[r] = gNU[r]
    for m in range(26, 201, 2):
        H.npv[m] = NP[m]
    for r in range(25, 200, 2):
        H.nuv[r] = U[r]
    for (kind, r), v in (override or {}).items():
        assert r <= 24
        (H.npv if kind == 'NP' else H.nuv)[r] = v
    for r in range(3, start, 2):
        if osgiven and r <= 13:
            H.osv[r] = gOS[r]
        else:
            best, bestos, n, took = core200.form_odd(H, r, ALL_ON, both=False)
            H.osv[r] = bestos[0]
            assert bestos[0] <= H.bv[r]
    X = {}
    for s in range(start, 201):
        if s % 2:
            best, bestos, n, took = core200.form_odd(H, s, ALL_ON, both=False)
            H.bv[s] = best[0]; H.osv[s] = bestos[0]
        else:
            best, n, took, rows = core200.form_even(H, s, ALL_ON, both=False)
            X[s] = Z(s) + best[0]; H.bv[s] = X[s]
    fail = [m for m in EV if not X[m] * X[m] * m < 4 ** m]
    worst = max(EV, key=lambda m: share5(X[m], m))
    return X, fail, worst, fmt5(share5(X[worst], worst))


X, fail, worst, sh = rec2(star, 18)
assert all(X[m] == int(FILES['star'][m][3]) for m in range(18, 201, 2)) and not fail
X, fail, worst, sh = rec2(circ, 18)
assert all(X[m] == int(FILES['circ'][m][3]) for m in range(18, 201, 2)) and not fail
print('rec2 started at 18 gives the two files of numbers: asserted')
out = []


def tell(key, word, X, fail, worst, sh):
    s = '%s: %s; largest share %s at %d' % (word, 'every even size from 26 to 200 closes' if not fail else 'does NOT close at %s' % fail, sh, worst)
    J[key] = s
    out.append(s)
    print(s)


for st in (16, 14, 12, 10, 8, 6, 4):
    tell('L:star:%d' % st, '(I*), T24\'s lemma numbers, started at %d' % st, *rec2(star, st))
for st in (16, 14, 12, 10, 8, 6, 4):
    tell('L:circ:%d' % st, '(I°), T24\'s lemma numbers, started at %d' % st, *rec2(circ, st))
low = dict([(('NP', r), star[r]) for r in range(10, 25, 2)] + [(('NU', r), U[r]) for r in range(5, 24, 2)])
for st in (18, 12, 10):
    tell('L:low:%d' % st, 'Remark L\'s form (NP*(10..24), U(5..23)), no os given, started at %d' % st, *rec2(star, st, osgiven=False, override=low))
for keep in ((20, 24), (20, 22), (20,), (22, 24), ()):
    ov = dict([(('NP', r), circ[r]) for r in range(10, 25, 2) if r not in keep] + [(('NU', r), U[r]) for r in range(5, 24, 2)])
    tell('L:circlow:%s' % '-'.join(map(str, keep)), '(I°) with U(5..23) for NU and NP°(r) at every even r from 10 to 24 but %s (T24\'s kept there), started at 18' % (list(keep),),
         *rec2(circ, 18, override=ov))
json.dump(J, open('rev200.json', 'w'), ensure_ascii=False, indent=1)
