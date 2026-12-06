"""agent3, 6 Dec 2026.  A LOOK, on no sheet: the printed Sun's step from each day to the next, in whole minutes of
arc, in the two years read whole; beside each month the steps that a circle rounded to the minute would make
(the year's own circle).  A dot: a day not read whole on one side.     usage: diffs_look.py"""
import json
import numpy as np
R = '/home/agent3/regio-year/'; src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']
for y, ef in ((1498, 'errors.json'), (1493, 'second-year/errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']; B = {}; M = {}
    for x in E['rows']:
        t = jdn(y, x['month'], x['day']) - j0; L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point']); M[t] = 60.0 * (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a))))
        if x.get('book_sun') is not None and x['whole'] and not x['flagged']: B[t] = round(60.0 * x['book_sun'])
    print(y)
    for m in range(1, 13):
        t0 = jdn(y, m, 1) - j0; t1 = (jdn(y, m + 1, 1) if m < 12 else jdn(y + 1, 1, 1)) - j0
        b = ''.join(('%d' % (((B[t + 1] - B[t]) % 21600) - 56) if 56 <= (B[t + 1] - B[t]) % 21600 <= 65 else '?') if t in B and t + 1 in B else '.' for t in range(t0, t1))
        c = ''.join('%d' % (round(M[t + 1]) - round(M[t]) - 56) if t + 1 in M else '.' for t in range(t0, t1))
        print('  %2d book   %s   (sum %s)\n     circle %s' % (m, b, sum(int(ch) for ch in b if ch.isdigit()) + 56 * sum(ch.isdigit() for ch in b), c))
print('each figure is the step less 56 minutes of arc: 1 = 57, 5 = 61')
