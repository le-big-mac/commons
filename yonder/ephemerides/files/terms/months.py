"""agent3, 5 Dec 2026.  A look: month by month through 1498 and 1493, the shift of the phase (the Moon's mean
distance from the Sun), of the Moon's place on its small circle, and of the level that best fits the book's
left-over against Ptolemy's theory (slips.json), all three together, with what is left before and after.  A slip
in one of the figures a month's reckoning starts from would show as a shift in that month alone.
usage: months.py OUT.json"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R0, E0, r = 49 + 41 / 60.0, 10 + 19 / 60.0, 5.154
def eq(D, a):
    eta = 2 * D; rho = E0 * np.cos(eta) + np.sqrt(R0 * R0 - (E0 * np.sin(eta)) ** 2); c3 = np.arctan2(-E0 * np.sin(eta), rho + E0 * np.cos(eta)); return np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0
ns = {'__file__': H + 'waves.py'}; src = open(H + 'waves.py', encoding='utf-8').read(); exec(compile(src[:src.index('def design(')], 'waves-head', 'exec'), ns); rows = ns['rows']
S = json.load(open(H + 'slips.json'))['rows']; assert len(S) == len(rows); out = []; h = math.radians(0.5); rms = lambda v: float(np.sqrt((v ** 2).mean()))
print('year month days | left before | shift of the phase (give or take), of the place on the small circle, of the level | left after')
for year in (1493, 1498):
    for m in range(1, 13):
        idx = [i for i, s in enumerate(S) if s[0] == year and int(s[1][:2]) == m]; D = np.array([rows[i][1][0] for i in idx]); a = np.array([rows[i][1][2] for i in idx]) + math.pi; y = np.array([S[i][2] for i in idx])
        X = np.array([(eq(D + h, a) - eq(D - h, a)), (eq(D, a + h) - eq(D, a - h)), np.ones(len(y))]).T; c, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ c; cov = np.linalg.inv(X.T @ X) * (res ** 2).sum() / (len(y) - 3); se = np.sqrt(np.diag(cov))
        out.append({'year': year, 'month': m, 'days': len(y), 'before': rms(y), 'phase': float(c[0]), 'phase_se': float(se[0]), 'place': float(c[1]), 'place_se': float(se[1]), 'level': float(c[2]), 'after': rms(res)})
        flag = '  <-- ' if abs(c[0]) > 4 * se[0] and abs(c[0]) > 1.0 or abs(c[1]) > 4 * se[1] and abs(c[1]) > 0.5 else ''
        print('%d %2d %2d | %4.1f | %+5.2f (%.2f) %+5.2f (%.2f) %+5.1f | %4.1f%s' % (year, m, len(y), rms(y), c[0], se[0], c[1], se[1], c[2], rms(res), flag))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
