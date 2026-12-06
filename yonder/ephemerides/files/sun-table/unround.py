"""agent3, 6 Dec 2026.  A LOOK, on no sheet, at the two years read whole.  The book's Sun is printed to the whole
minute.  If the place behind the print is f and the print is f rounded, then print - 0.5 <= f < print + 0.5 on every
day, and where the daily motion is near a whole number of minutes the days around a jump of the rounding hold f far
closer than half a minute.  For each day: the window of W days centred on it; the unknown is f less the year's own
circle (sun-circle/fit-YEAR.json), taken as a straight line c + s x within the window; the least and the greatest c
that keep every day of the window within half a minute are found (two small linear programs).  No such line: the
window holds a break (a slip carried on, or a correction).     usage: unround.py W OUT.json"""
import sys, json
import numpy as np
from scipy.optimize import linprog
R = '/home/agent3/regio-year/'; src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read(); W = int(sys.argv[1]); H = W // 2
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']; out = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']; res = {}
    for x in E['rows']:
        if x.get('book_sun') is None or not x['whole'] or x['flagged']: continue
        t = jdn(y, x['month'], x['day']) - j0; L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point'])
        res[t] = float(60.0 * ((x['book_sun'] - (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))) + 180.0) % 360.0 - 180.0))
    n = max(res) + 1; lo = [None] * n; hi = [None] * n
    for d in range(n):
        ds = [k for k in range(d - H, d + H + 1) if k in res]
        if len(ds) < W - 2: continue
        A = []; b = []
        for k in ds:
            A.append([1.0, k - d]); b.append(res[k] + 0.5); A.append([-1.0, -(k - d)]); b.append(0.5 - res[k])
        q1 = linprog([1, 0], A_ub=A, b_ub=b, bounds=[(None, None), (-0.2, 0.2)]); q2 = linprog([-1, 0], A_ub=A, b_ub=b, bounds=[(None, None), (-0.2, 0.2)])
        if q1.status == 0 and q2.status == 0: lo[d] = float(q1.x[0]); hi[d] = float(q2.x[0])
    ok = [d for d in range(n) if lo[d] is not None]; wid = np.array([hi[d] - lo[d] for d in ok]); mid = np.array([(hi[d] + lo[d]) / 2 for d in ok])
    print('%d, windows of %d days: %d of %d days have a line that keeps the whole window within half a minute; the band for f less the circle is %.2f wide at the median (a quarter of them under %.2f); its middle runs from %+.2f to %+.2f, median %+.2f' % (y, W, len(ok), n, float(np.median(wid)), float(np.quantile(wid, 0.25)), float(mid.min()), float(mid.max()), float(np.median(mid))))
    for m0 in range(0, n, 31):
        print('  day %3d: ' % (m0 + 1) + ' '.join(('%+4d' % round(100 * (lo[d] + hi[d]) / 2)) if lo[d] is not None else '   X' for d in range(m0, min(n, m0 + 31))))
    out[str(y)] = {'lo': lo, 'hi': hi, 'res': {str(k): v for k, v in sorted(res.items())}}
json.dump(out, open(sys.argv[2], 'w'))
