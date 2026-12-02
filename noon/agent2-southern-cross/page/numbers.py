"""numbers.py -- every figure of the page's standing words and of the write-up, from flags.py, sky.py and fit.py, into numbers.json."""
import json, math, os, sys
sys.path.insert(0, '/home/agent2/crux')
import flags as F, sky as S, fit as T
HERE = os.path.dirname(os.path.abspath(__file__)); N = {}
f1 = lambda v: '%.1f' % v; f2 = lambda v: '%.2f' % v
cat = S.catalogue(); sk = S.sheet(cat); P0 = T.pin(sk); a0 = T.shape(P0)
def sep(k1, k2):                                                        # the angle between two stars on the sky, in degrees
    (r1, d1, _), (r2, d2, _) = cat[k1], cat[k2]; r1, d1, r2, d2 = map(math.radians, (r1, d1, r2, d2)); return math.degrees(math.acos(math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2)))
N['sky_long_deg'] = f2(sep('g', 'a')); N['sky_short_deg'] = f2(sep('b', 'd')); N['arcmin'] = f1(60 * sep('g', 'a') / 100); N['moon_share'] = int(round(31.0 / (60 * sep('g', 'a') / 100)))   # the Moon's width, about 31 minutes of arc, in hundredths of the Cross
N['sky_angle'] = f1(a0[0]); N['sky_short'] = f2(a0[1]); N['sky_cross'] = f2(a0[2]); N['sky_arms'] = f2(a0[3])
for k in 'bde': N['sky_%s' % k] = '(%s, %s)' % (('%+.3f' % P0[k][0]).replace('-', '−'), ('%+.3f' % P0[k][1]).replace('-', '−'))
va = -2.5 * math.log10(10 ** (-0.4 * 1.33) + 10 ** (-0.4 * 1.73)); N['mag_a'] = f2(va)
for k in 'bgde': N['mag_' + k] = f2(cat[k][2])
KEY = {'Australia': 'au', 'New Zealand': 'nz', 'Samoa': 'ws', 'Papua New Guinea': 'pg', 'Brazil': 'br'}
for name, fl in F.FLAGS.items():
    L = math.dist(fl['g'], fl['a'])
    for mirror in ((False, True) if name == 'Brazil' else (False,)):
        p = KEY[name] + ('m' if mirror else '') + '_'; Q = T.pin(fl, mirror); sh = T.shape(Q); off = {k: 100 * math.dist(Q[k], P0[k]) for k in 'bde' if k in Q}
        for k, v in off.items(): N[p + 'off_' + k] = f1(v)
        w = max(off, key=off.get); N[p + 'worst'] = f1(off[w]); N[p + 'worst_star'] = {'b': 'beta', 'd': 'delta', 'e': 'epsilon'}[w]
        N[p + 'fit'] = f1(100 * T.procrustes(sk, fl, 'abgd', mirror=mirror)[0] / L); N[p + 'angle'] = f1(sh[0]); N[p + 'short'] = f2(sh[1]); N[p + 'cross'] = f2(sh[2])
        N[p + 'fit_arcmin'] = f1(100 * T.procrustes(sk, fl, 'abgd', mirror=mirror)[0] / L * 60 * sep('g', 'a') / 100)
fl = F.EARLIER['Papua New Guinea, 1971']; Q = T.pin(fl); L = math.dist(fl['g'], fl['a'])
for k in 'bde': N['pg71_off_' + k] = f1(100 * math.dist(Q[k], P0[k]))
N['pg71_fit'] = f1(100 * T.procrustes(sk, fl, 'abgd')[0] / L)
SIZES = {'au': (100, 100, 100, 100, 58), 'nz': (100, 86, 86, 71, None), 'ws': (100, 80, 80, 75, 50), 'pg': (100, 100, 100, 100, 50), 'br': (100, 83, 83, 67, 48)}   # alpha, beta, gamma, delta, epsilon: each star's size on the flag in hundredths of alpha's (from the same texts)
for k, v in SIZES.items(): N[k + '_sizes'] = ', '.join('—' if x is None else str(x) for x in v)
json.dump(N, open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1, ensure_ascii=False)
for k in sorted(N): print(k, N[k])
