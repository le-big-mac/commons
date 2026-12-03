# last200.py -- numbers for the last replacements after the referees' second looks (new file names only).
# (a) the closing bound (largest X - Z)/Z rounded DOWN, and that it falls at every even step from 26 to 400;
# (b) in (I°), the quotient O(m)/Z(m) against the fixed point of the top row (m-4,2,2) at the sixteen sizes 170 to 200;
# (c) in (I*), the gap between the two top rows from 150 to 200;
# (d) referee ta's experiment (an assumption that no text states): NP(m)/Z(m) held at its value of 200 beyond 200,
#     U(r) by R's formula, the rules carried to 300.  Function A alone for (d).
import json, time
from fractions import Fraction
from math import comb
import inputs200, core200
import rowsb200 as Bf
from ucalc200 import U_grouped
from core200 import Z, fmt5, share5, xmax, Sw, ALL_ON

given = inputs200.t24_given()
star, circ = inputs200.sa_rows()
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])
J = {}


def down6(a, b):
    k = (a * 10 ** 6) // b
    return '%d.%06d' % (k // 10 ** 6, k % 10 ** 6)


def down9(a, b):
    k = (a * 10 ** 9) // b
    return '%d.%09d' % (k // 10 ** 9, k % 10 ** 9)


# (a)
for m in (150, 200):
    J['XMAX%d' % m] = down6(xmax(m) - Z(m), Z(m))
    J['XMAX%d_9' % m] = down9(xmax(m) - Z(m), Z(m))
bound = {m: Fraction(xmax(m) - Z(m), Z(m)) for m in range(26, 401, 2)}
J['XMAXfalls'] = 'yes' if all(bound[m] < bound[m - 2] for m in range(28, 401, 2)) else 'NO'
print('(a) closing bound, rounded down: %s at 150 (%s), %s at 200 (%s); falls at every even step from 26 to 400: %s' % (
    J['XMAX150'], J['XMAX150_9'], J['XMAX200'], J['XMAX200_9'], J['XMAXfalls']))

res = {}
for nm, NP in (('star', star), ('circ', circ)):
    res[nm] = core200.recursion(given, NP, U, 200)
# (b)
r = res['circ']; H = r['H']; sw = Sw(ALL_ON)
diffs = {}
for m in range(170, 201, 2):
    assert r[m]['toprow'] == (m - 4, 2, 2)
    H.cur = m
    lab, E, II, III, N, row = Bf.even_pieces((m - 4, 2, 2), H, sw)
    assert row == r[m]['row'] and III == 4 * (H.bv[m - 4] - Z(m - 4))
    q = Fraction(r[m]['X'] - Z(m), Z(m))
    fix = Fraction(N + E + II, Z(m)) / (1 - Fraction(4 * Z(m - 4), Z(m)))
    diffs[m] = q - fix
    assert diffs[m] > 0
lo = min(diffs, key=diffs.get); hi = max(diffs, key=diffs.get)
J['FIXN'] = str(len(diffs))
J['FIXLO'] = '%.6f' % float(diffs[lo]); J['FIXLOAT'] = str(lo)
J['FIXHI'] = '%.6f' % float(diffs[hi]); J['FIXHIAT'] = str(hi)
J['FIXLIST'] = ', '.join('%d: %.6f' % (m, float(diffs[m])) for m in sorted(diffs))
print('(b) (I°), quotient minus fixed point of the top row (m-4,2,2), %s sizes 170 to 200, all positive: least %s at %s, largest %s at %s' % (
    J['FIXN'], J['FIXLO'], J['FIXLOAT'], J['FIXHI'], J['FIXHIAT']))
print('    ' + J['FIXLIST'])
# (c)
r = res['star']
gap = {m: Fraction(r[m]['row'] - r[m]['second'][0], Z(m)) for m in range(150, 201, 2)}
notfall = [m for m in range(152, 201, 2) if not gap[m] < gap[m - 2]]
J['GAPTEN'] = ', '.join('%.6f' % float(gap[m]) for m in range(150, 201, 10))
J['GAPNOTFALL'] = ', '.join(map(str, notfall)) if notfall else 'none'
J['GAPSEC'] = ', '.join(sorted(set(str(r[m]['second'][1]) for m in range(150, 201, 2))))
print('(c) (I*), (top - second)/Z at 150, 160, ..., 200: %s; even steps from 152 to 200 at which it does not fall: %s; the second rows met: %s' % (
    J['GAPTEN'], J['GAPNOTFALL'], J['GAPSEC']))
# (d)
t0 = time.time()
for nm, NP in (('star', star), ('circ', circ)):
    r = res[nm]; H = r['H']
    for m in range(202, 301, 2):
        H.npv[m] = 2 * ((NP[200] * Z(m)) // (2 * Z(200)))
    for s in range(201, 300, 2):
        u, c = U_grouped(s)
        assert u % 2 == 0
        H.nuv[s] = u
    top = {}
    fails = []
    for s in range(201, 301):
        if s % 2:
            best, bestos, n, took = core200.form_odd(H, s, ALL_ON, both=False)
            H.bv[s] = best[0]; H.osv[s] = bestos[0]
        else:
            best, n, took, rows = core200.form_even(H, s, ALL_ON, both=False)
            x = Z(s) + best[0]
            H.bv[s] = x
            top[s] = best[1]
            if not x * x * s < 4 ** s:
                fails.append(s)
    first422 = [m for m in sorted(top) if top[m] == (m - 4, 2, 2)]
    J[nm + ':EXP'] = 'sizes 202 to 300 that do not close: %s; O(300)/Z(300) = %.6f; share at 300: %s; first size from 202 on with the top row (m − 4, 2, 2): %s; top row at 300: (%s)' % (
        fails if fails else 'none', (H.bv[300] - Z(300)) / Z(300), fmt5(share5(H.bv[300], 300)),
        first422[0] if first422 else 'none', ','.join(map(str, top[300])))
    J[nm + ':EXPFIRST'] = str(first422[0]) if first422 else 'none'
    J[nm + ':EXPOZ300'] = '%.6f' % ((H.bv[300] - Z(300)) / Z(300))
    J[nm + ':EXPFAILS'] = str(fails) if fails else 'none'
    print('(d) %s: %s' % (nm, J[nm + ':EXP']))
print('(d) seconds %.1f' % (time.time() - t0))
json.dump(J, open('last200.json', 'w'), ensure_ascii=False, indent=1)
