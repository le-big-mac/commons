"""agent3, 6 Dec 2026.  After the referee's fifteenth look: its counts made again by a program of my own, for the page.
 (1) How the thirty-two years' levels go together about their line (a year with the next), and what that makes of the
     give-or-take of the year's length: by the usual widening for such a going-together, and by drawing the years'
     left-overs about the line again in runs of 3, 5 and 8 years (2,000 drawings each, seed 1498).  The levels are
     taken with the difference between the two modern time scales by the polynomial of delta_t.py.
 (2) A year's end against the next year's start: the December rows' level against the next January's; the jump at
     New Year and the drift within a year (December less January of the same year).
 (3) The drift within each year by a straight line through its left-overs from the one fit, in minutes of arc a year.
 (4) A circle fitted to each year by itself (four free numbers, as sun-circle/sun_circle.py does): each year's greatest equation.
usage: after_referee.py FIT.json OUT.json"""
import sys, os, json, math
import numpy as np
from scipy.optimize import least_squares
R = '/home/agent3/regio-year/'; F = json.load(open(sys.argv[1])); src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']; J0 = jdn(1491, 1, 1); YEARS = list(range(1475, 1507))
dsrc = open(R + 'sun-year/delta_t.py', encoding='utf-8').read(); ns2 = {}; exec(compile(dsrc[dsrc.index('def dt(y):'):dsrc.index('per_s = ')], 'dt', 'exec'), ns2); dt = ns2['dt']
p = [F['L0_1491'], F['n'], F['e'], F['far_point_1491'], F['far_point_yearly']]
def model(tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))
def load(y):
    paths = [R + 'first-printing/days-%d/days.md' % y, R + 'first-printing/days-%d/days-rest.md' % y] if os.path.exists(R + 'first-printing/days-%d/days.md' % y) else [R + 'map/%d/days.md' % y]; rows = {}
    for q in paths:
        if not os.path.exists(q): continue
        for ln in open(q, encoding='utf-8').read().splitlines():
            f = [x.strip() for x in ln.split('|')]
            if ln.startswith('day |') and len(f) >= 5 and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): rows.setdefault((int(f[1]), int(f[2])), int(f[3]) + int(f[4]) / 60.0)
    k = sorted(rows); tt = np.array([jdn(y, m, d) - J0 for m, d in k], float); w = np.array([rows[x] for x in k]); r = 60.0 * ((w - model(tt) + 15.0) % 30.0 - 15.0); ok = np.abs(r) <= 3.0
    return [x for x, o in zip(k, ok) if o], tt[ok], w[ok], r[ok]
D = {y: load(y) for y in YEARS}; out = {}
# (1)
per_s = 60.0 * F['n'] / 86400.0; lead = np.array([F['lead_by_year'][str(y)] - (dt(y + 0.5) - 200.0) * per_s for y in YEARS]); mid = np.array([y + 0.5 for y in YEARS])
def line(x, v):
    G = np.column_stack([np.ones(len(x)), x - 1491.0]); c = np.linalg.lstsq(G, v, rcond=None)[0]; r = v - G @ c; sd = math.sqrt(float(r @ r) / (len(x) - 2)); return c, r, sd / math.sqrt(((x - x.mean()) ** 2).sum())
sec = lambda slope: -slope / 60.0 / 365.25 / F['n'] * F['year_days'] * 86400
c, r, se = line(mid, lead); rho = float(np.corrcoef(r[:-1], r[1:])[0, 1]); wide = abs(sec(se)) * math.sqrt((1 + rho) / (1 - rho)); rng = np.random.default_rng(1498); G = np.column_stack([np.ones(32), mid - 1491.0]); runs = {}
for B in (3, 5, 8):
    got = []
    for _ in range(2000):
        st = rng.integers(0, 32 - B + 1, size=int(math.ceil(32 / B))); rr = np.concatenate([r[s:s + B] for s in st])[:32]; got.append(np.linalg.lstsq(G, G @ c + rr, rcond=None)[0][1])
    runs[B] = abs(sec(float(np.std(got))))
c2, r2, se2 = line(mid[:-1], lead[:-1]); rho2 = float(np.corrcoef(r2[:-1], r2[1:])[0, 1])
true_year = F['year_days'] - sec(c[1]) / 86400.0; alf = F['year_alfonsine_remembered']
print('(1) the line through the thirty-two levels (time scales by the polynomial): from %.2f in mid-1475 to %.2f in mid-1506, a fall of %.2f; the book\'s year longer than the true year by %.1f seconds; without 1506 by %.1f' % (c[0] + c[1] * (1475.5 - 1491), c[0] + c[1] * (1506.5 - 1491), -c[1] * 31, sec(c[1]), sec(c2[1])))
print('    a year\'s level goes with the next year\'s at %.2f about the line (%.2f without 1506); the give-or-take if the years were independent: %.1f seconds; widened for that going-together: %.1f; with the years\' left-overs drawn again in runs of 3, 5 and 8 years: %.1f, %.1f, %.1f' % (rho, rho2, abs(sec(se)), wide, runs[3], runs[5], runs[8]))
print('    the Alfonsine year as remembered is longer than the true year by %.1f seconds; the book\'s is %.1f short of it (%.1f without 1506)' % ((alf - true_year) * 86400, (alf - F['year_days']) * 86400, (alf - true_year) * 86400 - sec(c2[1])))
out['line'] = {'lead_1475': float(c[0] + c[1] * (1475.5 - 1491)), 'lead_1506': float(c[0] + c[1] * (1506.5 - 1491)), 'fall': float(-c[1] * 31), 'seconds': sec(c[1]), 'seconds_without_1506': sec(c2[1]), 'rho': rho, 'se_independent': abs(sec(se)), 'se_widened': wide,
               'se_runs': {str(k): v for k, v in runs.items()}, 'alfonsine_longer_than_true': (alf - true_year) * 86400, 'short_of_alfonsine': (alf - F['year_days']) * 86400, 'short_without_1506': (alf - true_year) * 86400 - sec(c2[1]), 'fall_se_arcmin': 31 * abs(sec(se)) / 86400.0 * 0 + 31 * se * math.sqrt((1 + rho) / (1 - rho))}
# (2)
jan = {y: float(np.mean([v for (m, d), v in zip(D[y][0], D[y][3]) if m == 1])) for y in YEARS}; dec = {y: float(np.mean([v for (m, d), v in zip(D[y][0], D[y][3]) if m == 12])) for y in YEARS}
ends = np.array([dec[y] for y in YEARS[:-1]]); starts = np.array([jan[y + 1] for y in YEARS[:-1]]); jump = starts - ends; drift = np.array([dec[y] - jan[y] for y in YEARS])
print('(2) a year\'s December level goes with the next January\'s at %.2f; the jump at New Year has a middle size of %.2f minutes of arc, the drift from January to December of one year %.2f' % (float(np.corrcoef(ends, starts)[0, 1]), float(np.median(np.abs(jump))), float(np.median(np.abs(drift)))))
out['new_year'] = {'goes_with': float(np.corrcoef(ends, starts)[0, 1]), 'jump_median': float(np.median(np.abs(jump))), 'drift_median': float(np.median(np.abs(drift)))}
# (3)
sl = {}
for y in YEARS:
    k, tt, w, rr = D[y]; x = (tt - tt.mean()) / 365.25; sl[y] = float(np.polyfit(x, rr, 1)[0])
big = sorted(YEARS, key=lambda y: -abs(sl[y]))[:5]; early = [abs(sl[y]) for y in range(1475, 1483)]; late = [abs(sl[y]) for y in range(1483, 1506)]
print('(3) the drift within a year by a straight line, minutes of arc a year: the largest ' + ', '.join('%d %+.1f' % (y, sl[y]) for y in big) + '; 1479 %+.1f; middle size %.1f in 1475 to 1482 and %.1f in 1483 to 1505' % (sl[1479], float(np.median(early)), float(np.median(late))))
out['drift'] = {'by_year': {str(y): sl[y] for y in YEARS}, 'largest': [[y, sl[y]] for y in big], 'median_1475_1482': float(np.median(early)), 'median_1483_1505': float(np.median(late))}
# (4)
def circle(y):
    k, tt, w, rr = D[y]; t0 = tt - (jdn(y, 1, 1) - J0)
    def f(q):
        L = q[0] + q[1] * t0; a = np.radians(L - q[3]); return 60.0 * ((w - (L - np.degrees(np.arctan2(q[2] * np.sin(a), 1 + q[2] * np.cos(a)))) + 15.0) % 30.0 - 15.0)
    q0 = [p[0] + p[1] * (jdn(y, 1, 1) - J0), p[1], p[2], p[3] + p[4] * (y - 1491)]; q = least_squares(f, q0, x_scale=[1, 1e-5, 1e-3, 1]).x; return 60 * (math.degrees(math.asin(q[2])) - 2)
ge = {y: circle(y) for y in YEARS}; v = np.array([ge[y] for y in YEARS])
print('(4) a circle fitted to each year by itself: the greatest equation 2° and ' + ' '.join('%.1f' % ge[y] for y in YEARS) + ' minutes of arc')
print('    their middle 2°%.2f′, scatter %.2f minutes of arc; 1493: 2°%.2f′; 1498: 2°%.2f′; 1480: 2°%.2f′; 1482: 2°%.2f′; 1506: 2°%.2f′' % (float(np.median(v)), float(np.std(v, ddof=1)), ge[1493], ge[1498], ge[1480], ge[1482], ge[1506]))
out['circles'] = {'by_year': {str(y): ge[y] for y in YEARS}, 'median': float(np.median(v)), 'mean': float(np.mean(v)), 'scatter': float(np.std(v, ddof=1))}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
