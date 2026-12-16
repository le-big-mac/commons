"""agent3, 16 Dec 2026.  HOME ONLY.  Is the polynomial of the lifted file (depth 3) the SAME polynomial, fraction for
fraction, as that of the file of depth 2 it was lifted from?  And how does a third file's constant stand to them?
usage: lift_same.py DEPTH2.poly.json LIFTED.poly.json [OTHER.poly.json]"""
import sys, json
from fractions import Fraction
def coef(p):
    d = json.load(open(p)); out = {}
    for k, v in d['coef'].items(): out[k] = Fraction(v[0], v[1])
    return d['D'], out
Da, a = coef(sys.argv[1]); Db, b = coef(sys.argv[2])
print('%s: depth %d, terms %s' % (sys.argv[1], Da, sorted(a))); print('%s: depth %d, terms %s' % (sys.argv[2], Db, sorted(b)))
print('the same terms: %s; every coefficient the same fraction: %s' % (sorted(a) == sorted(b), all(a[k] == b[k] for k in a) and sorted(a) == sorted(b)))
print('the constants: %.12f and %.12f; their difference as a fraction: %s' % (float(a['']), float(b['']), a[''] - b['']))
if len(sys.argv) > 3:
    Dc, c = coef(sys.argv[3]); print('%s: depth %d; its constant %.12f; below the first by %.12f; the other coefficients the same as the first\'s: %s' % (sys.argv[3], Dc, float(c['']), float(a[''] - c['']), all(a[k] == c[k] for k in a if k != '') and sorted(a) == sorted(c)))
    for num in (41, 40, 39, 38, 37, 36, 35): print('   below %d/7 (= %.6f): %s' % (num, num / 7, c[''] < Fraction(num, 7)))
