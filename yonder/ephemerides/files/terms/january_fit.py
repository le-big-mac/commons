"""agent3, 5 Dec 2026.  January 1493: the book's Moon against Ptolemy's theory with the phase (the Moon's mean
distance from the Sun) shifted by one amount for the whole month, fitted outright (not by small steps), with a
level; the circle is the one that fits both years best (5.154).  And the same for every other month, to see how
far January 1493 stands out.     usage: january_fit.py OUT.json"""
import sys, os, json, math
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R0, E0, r = 49 + 41 / 60.0, 10 + 19 / 60.0, 5.154
def eq(D, a):
    eta = 2 * D; rho = E0 * np.cos(eta) + np.sqrt(R0 * R0 - (E0 * np.sin(eta)) ** 2); c3 = np.arctan2(-E0 * np.sin(eta), rho + E0 * np.cos(eta)); return np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0
ns = {'__file__': H + 'waves.py'}; src = open(H + 'waves.py', encoding='utf-8').read(); exec(compile(src[:src.index('def design(')], 'waves-head', 'exec'), ns); rows = ns['rows']
S = json.load(open(H + 'slips.json'))['rows']; assert len(S) == len(rows); rms = lambda v: float(np.sqrt((v ** 2).mean())); out = {'months': []}
for year in (1493, 1498):
    for m in range(1, 13):
        idx = [i for i, s in enumerate(S) if s[0] == year and int(s[1][:2]) == m]; D = np.array([rows[i][1][0] for i in idx]); a = np.array([rows[i][1][2] for i in idx]) + math.pi; y = np.array([S[i][2] for i in idx])
        f = lambda p: y - p[1] - (eq(D + math.radians(p[0]), a) - eq(D, a)); fit = least_squares(f, [0.0, 0.0]); res = f(fit.x); J = fit.jac; cov = np.linalg.inv(J.T @ J) * (res ** 2).sum() / (len(y) - 2)
        out['months'].append({'year': year, 'month': m, 'days': len(y), 'before': rms(y - y.mean()), 'shift': float(fit.x[0]), 'se': float(math.sqrt(cov[0, 0])), 'after': rms(res), 'most': float(np.abs(y).max())})
J = [x for x in out['months'] if (x['year'], x['month']) == (1493, 1)][0]; rest = sorted((x for x in out['months'] if x is not J), key=lambda x: -abs(x['shift']))
out['january_1493'] = J; out['next'] = rest[0]
print('January 1493: the phase %+.2f degrees (give or take %.2f); left over %.1f minutes of arc before (about its level), %.1f after; the book\'s Moon is at most %.0f minutes of arc from the theory that month' % (J['shift'], J['se'], J['before'], J['after'], J['most']))
print('the next largest shift among the other %d months: %+.2f (give or take %.2f) in %d-%02d; then %+.2f, %+.2f' % (len(rest), rest[0]['shift'], rest[0]['se'], rest[0]['year'], rest[0]['month'], rest[1]['shift'], rest[2]['shift']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
