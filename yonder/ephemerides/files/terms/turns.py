"""agent3, 5 Dec 2026.  After the referee's third look (terms/report-reader-3.md): the stretch in which the book's
Moon strays from Ptolemy's theory is not the month of January 1493 but one TURN of the Moon on its small circle,
from far point to far point.  Here: the days of both years cut into such turns (the Moon's place on the small
circle, counted from its far point, passing nought), and for each turn and part turn the shift of the phase (the
Moon's mean distance from the Sun) that fits the book's left-over against the theory best, fitted outright with a
level; what is left before and after (roots of the mean square); and the same for the book's Moon as printed,
without the carrying to the sundial's noon.     usage: turns.py OUT.json"""
import sys, os, json, math
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R0, E0, r = 49 + 41 / 60.0, 10 + 19 / 60.0, 5.154
def eq(D, a):
    eta = 2 * D; rho = E0 * np.cos(eta) + np.sqrt(R0 * R0 - (E0 * np.sin(eta)) ** 2); c3 = np.arctan2(-E0 * np.sin(eta), rho + E0 * np.cos(eta)); return np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0
ns = {'__file__': H + 'waves.py'}; src = open(H + 'waves.py', encoding='utf-8').read(); exec(compile(src[:src.index('def design(')], 'waves-head', 'exec'), ns); rows = ns['rows']
S = json.load(open(H + 'slips.json'))['rows']; assert len(S) == len(rows); rms = lambda v: float(np.sqrt((v ** 2).mean()))
tab = {}
for year, d in ((1498, H + '../'), (1493, H + '../second-year/')):
    for o in json.load(open(d + 'errors.json'))['rows']:
        if o['whole'] and not o['flagged']: tab[(year, o['key'])] = o['tabella']
turns = []; cur = []
for i, s in enumerate(S):
    a = math.degrees(rows[i][1][2] + math.pi) % 360.0
    if cur and (S[cur[-1]][0] != s[0] or a < math.degrees(rows[cur[-1]][1][2] + math.pi) % 360.0): turns.append(cur); cur = []
    cur.append(i)
turns.append(cur); out = {'turns': []}
def fit(idx, y):
    D = np.array([rows[i][1][0] for i in idx]); a = np.array([rows[i][1][2] for i in idx]) + math.pi; f = lambda p: y - p[1] - (eq(D + math.radians(p[0]), a) - eq(D, a)); ft = least_squares(f, [0.0, 0.0]); res = f(ft.x); J = ft.jac; cov = np.linalg.inv(J.T @ J) * (res ** 2).sum() / max(1, len(y) - 2); return float(ft.x[0]), float(math.sqrt(cov[0, 0])), rms(y - y.mean()), rms(res)
print('turn (first day to last day) days | place on the small circle on its first and last day | shift of the phase (give or take) | left before, after | the same shift for the Moon as printed')
for idx in turns:
    if len(idx) < 3: out.setdefault('too_short', []).append([S[idx[0]][0], S[idx[0]][1], len(idx)]); continue          # a part turn of a day or two carries no fit
    y = np.array([S[i][2] for i in idx]); sh, se, before, after = fit(idx, y); yp = np.array([S[i][2] - 6.0 + tab[(S[i][0], S[i][1])] for i in idx]); shp = fit(idx, yp)[0]
    a0 = math.degrees(rows[idx[0]][1][2] + math.pi) % 360.0; a1 = math.degrees(rows[idx[-1]][1][2] + math.pi) % 360.0
    t = {'year': S[idx[0]][0], 'first': S[idx[0]][1], 'last': S[idx[-1]][1], 'days': len(idx), 'place_first': a0, 'place_last': a1, 'shift': sh, 'se': se, 'before': before, 'after': after, 'shift_as_printed': shp}; out['turns'].append(t)
    print('%d %s to %s %2d | %5.1f %5.1f | %+5.2f (%.2f) | %4.1f %4.1f | %+5.2f%s' % (t['year'], t['first'], t['last'], len(idx), a0, a1, sh, se, before, after, shp, '   <--' if abs(sh) > 2 else ''))
big = [t for t in out['turns'] if abs(t['shift']) > 2 and t['days'] >= 8]; out['short_part_turns'] = [t for t in out['turns'] if t['days'] < 8]; rest = sorted((t for t in out['turns'] if abs(t['shift']) <= 2 and t['days'] >= 8), key=lambda t: -abs(t['shift']))
out['the_turn'] = big[0] if len(big) == 1 else None; out['next'] = rest[0]; out['n_turns'] = len(out['turns'])
print('turns and part turns fitted: %d; of eight days or more with a shift of more than two degrees: %d; the largest among the others of eight days or more: %+.2f (give or take %.2f), %d %s to %s' % (len(out['turns']), len(big), rest[0]['shift'], rest[0]['se'], rest[0]['year'], rest[0]['first'], rest[0]['last']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
