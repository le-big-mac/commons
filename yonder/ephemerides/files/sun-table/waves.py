"""agent3, 6 Dec 2026.  After profile.py (on no sheet): the wave three times round the year in what the circle leaves.
Is it in the two years read whole as well (other readings, the Augsburg printing, a circle fitted to each year by
itself), and does it keep its place through the thirty-two years?  Waves once to six times round the year
(counted from the far point) are fitted by least squares; a wave's size is its half swing in minutes of arc and its
place is the distance from the far point, in degrees, at which it is highest (of its first crest).
usage: waves.py OUT.json"""
import sys, os, json, math
import numpy as np
R = '/home/agent3/regio-year/'; src = open(R + 'sun-table/profile.py', encoding='utf-8').read(); ns = {'__name__': 'x', 'sys': sys}
exec(compile(src[src.index('import sys'):src.index('N = len(rows)')].replace('import sys, os, json, math', 'import os, json, math'), 'profile-head', 'exec'), ns); rows = ns['rows']; jdn = ns['jdn']
def waves(al, r, ks=(1, 2, 3, 4, 5, 6)):
    a = np.radians(al); G = np.column_stack([f(k * a) for k in ks for f in (np.sin, np.cos)]); co = np.linalg.lstsq(G, r, rcond=None)[0]
    return {k: (float(math.hypot(co[2 * i], co[2 * i + 1])), float((math.degrees(math.atan2(co[2 * i], co[2 * i + 1])) % 360.0) / k)) for i, k in enumerate(ks)}
al = np.array([x['al'] for x in rows]); r = np.array([x['r'] for x in rows]); yr = np.array([x['y'] for x in rows]); out = {}
w = waves(al, r); print('all thirty-two years, the first printing, %d rows: ' % len(rows) + '; '.join('%d times: %.3f at %.0f°' % (k, w[k][0], w[k][1]) for k in w)); out['all'] = w
for lo, hi in ((1475, 1482), (1483, 1490), (1491, 1498), (1499, 1506)):
    m = (yr >= lo) & (yr <= hi); w = waves(al[m], r[m]); print('   %d to %d (%d rows): ' % (lo, hi, m.sum()) + '; '.join('%d times: %.3f at %.0f°' % (k, w[k][0], w[k][1]) for k in (1, 2, 3, 4))); out['%d-%d' % (lo, hi)] = w
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; rw = [x for x in E['rows'] if x['whole'] and not x['flagged']]; j0 = jdn(y, 1, 1)
    t = np.array([jdn(y, x['month'], x['day']) - j0 for x in rw], float); book = np.array([x['book_sun'] for x in rw]); L = fit['L0'] + fit['n'] * t; a = (L - fit['far_point']) % 360.0; e = fit['e']
    res = 60.0 * ((book - (L - np.degrees(np.arctan2(e * np.sin(np.radians(a)), 1 + e * np.cos(np.radians(a))))) + 180.0) % 360.0 - 180.0)
    w = waves(a, res); print('%d read whole from the Augsburg printing, %d days, its own circle: ' % (y, len(rw)) + '; '.join('%d times: %.3f at %.0f°' % (k, w[k][0], w[k][1]) for k in w)); out[str(y)] = w
json.dump(out, open(sys.argv[1], 'w'), indent=1)
