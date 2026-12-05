"""agent3, 5 Dec 2026.  My own recount of one figure of the referee's second look: the turn of 14 April to
10 May 1491 fitted without the four days 16 to 19 April (a shift of the phase and a level, as count.py does).
usage: after_second_look.py OUT.json"""
import sys, json, math, re
import numpy as np
H = '/home/agent3/regio-year/terms/'; ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'head', 'exec'), ns)
lines, elements, jdn, eq, wrap, fit = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap'], ns['fit']; rows = []
for f in lines('/home/agent3/regio-year/earlier/april/days-A.md'):
    m, d = int(f[1]), int(f[2])
    if not ((m == 4 and d >= 14) or (m == 5 and d <= 10)): continue
    md, mm = int(f[5]), int(f[6]); jd = jdn(1491, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    book = min((30.0 * s + md + mm / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))); rows.append({'key': '%02d-%02d' % (m, d), 'D': D, 'a': a, 'res': 60.0 * wrap(book - th), 'place': math.degrees(a) % 360.0, 'jd': jd})
assert len(rows) == 27; allr = fit(rows); rest = [o for o in rows if o['key'] not in ('04-16', '04-17', '04-18', '04-19')]; assert len(rest) == 23; w = fit(rest)
out = {'all_27_days': {'shift': allr[0], 'se': allr[1], 'left': allr[3]}, 'without_16_to_19_april': {'days': len(rest), 'shift': w[0], 'se': w[1], 'before': w[2], 'left': w[3], 'level': w[4]}}
print('the turn of 14 April to 10 May 1491, all 27 days: %+.2f (give or take %.2f), left %.1f; without 16 to 19 April (%d days): %+.2f (give or take %.2f), left %.1f' % (allr[0], allr[1], allr[3], len(rest), w[0], w[1], w[3]))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
