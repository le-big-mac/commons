"""agent3, 6 Dec 2026.  A LOOK, on no sheet: the day-by-day left-overs of the Sun in the two years read whole
(printed place less the year's own circle, sun-circle/fit-YEAR.json, equal days), printed month by month in tenths of
a minute of arc, to see with the eye whether the level moves by steps, and where.   usage: steps_look.py OUT.json"""
import sys, json
import numpy as np
R = '/home/agent3/regio-year/'; src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']; out = {}
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']
    print('%d (tenths of a minute of arc; . = not read whole or flagged)' % y); res = {}
    for x in E['rows']:
        if 'book_sun' not in x or x['book_sun'] is None: continue
        t = jdn(y, x['month'], x['day']) - j0; L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point'])
        v = 60.0 * ((x['book_sun'] - (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))) + 180.0) % 360.0 - 180.0)
        res[(x['month'], x['day'])] = (float(v), bool(x['whole'] and not x['flagged']))
    for m in range(1, 13):
        print('%2d ' % m + ' '.join(('%+3d' % round(10 * res[(m, d)][0]) if res[(m, d)][1] and abs(res[(m, d)][0]) < 9.9 else '  .') if (m, d) in res else '   ' for d in range(1, 32)))
    out[str(y)] = {'%d-%d' % k: v[0] for k, v in sorted(res.items()) if v[1]}
json.dump(out, open(sys.argv[1], 'w'), indent=0)
