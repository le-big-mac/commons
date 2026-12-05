"""agent3, 5 Dec 2026.  A LOOK AFTERWARDS (on no sheet): which figure was off in a shifted turn?  For the turn of
10 October to 6 November 1485 (both readers alike on every day) and, beside it, the turn of 6 January to
2 February 1493 (../../second-year readings), the book's Moon against Ptolemy's theory (circle 5.154) is fitted
with a level and (a) a shift of the Moon's distance from the Sun (the phase), (b) a shift of the Moon's place on
its small circle, (c) a shift of the Moon's even place along the sky's path alone (a level only), (d) both (a)
and (b).  Prints what each leaves (root of the mean square, minutes of arc).     usage: which.py OUT.json"""
import sys, json, math, re
import numpy as np
from scipy.optimize import least_squares
H = '/home/agent3/regio-year/terms/'; ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'head', 'exec'), ns)
lines, elements, jdn, eq, wrap = ns['lines'], ns['elements'], ns['jdn'], ns['eq'], ns['wrap']; rms = lambda v: float(np.sqrt((np.asarray(v) ** 2).mean()))
def rows(year, path, keep):
    out = []
    for f in lines(path):
        m, d = int(f[1]), int(f[2])
        if not keep(m, d) or not all(re.fullmatch(r'\d+', x) for x in f[3:7]): continue
        md, mm = int(f[5]), int(f[6]); jd = jdn(year, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
        book = min((30.0 * s + md + mm / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))); out.append((D, a, 60.0 * wrap(book - th)))
    return np.array(out)
def look(tag, R):
    D, a, y = R[:, 0], R[:, 1], R[:, 2]; res = {}
    def run(name, f, p0):
        ft = least_squares(f, p0); r = f(ft.x); J = ft.jac; cov = np.linalg.inv(J.T @ J) * (r ** 2).sum() / max(1, len(y) - len(p0)); res[name] = {'left': rms(r), 'values': [float(v) for v in ft.x], 'give_or_take': [float(math.sqrt(c)) for c in np.diag(cov)]}
    run('level only', lambda p: y - p[0], [0.0])
    run('the phase', lambda p: y - p[1] - (eq(D + math.radians(p[0]), a) - eq(D, a)), [0.0, 0.0])
    run('the place on the small circle', lambda p: y - p[1] - (eq(D, a + math.radians(p[0])) - eq(D, a)), [0.0, 0.0])
    run('both', lambda p: y - p[2] - (eq(D + math.radians(p[0]), a + math.radians(p[1])) - eq(D, a)), [0.0, 0.0, 0.0])
    print('%s (%d days):' % (tag, len(y)))
    for k, v in res.items(): print('   %-30s left %.1f; %s' % (k, v['left'], '; '.join('%+.2f (give or take %.2f)' % (x, s) for x, s in zip(v['values'], v['give_or_take']))))
    return res
out = {'1485, 10 October to 6 November': look('1485, 10 October to 6 November', rows(1485, 'days-A.md', lambda m, d: (m == 10 and d >= 10) or (m == 11 and d <= 6))),
       '1493, 6 January to 2 February': look('1493, 6 January to 2 February', rows(1493, '/home/agent3/regio-year/second-year/days-B1.md', lambda m, d: (m == 1 and d >= 6) or (m == 2 and d <= 2)))}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
