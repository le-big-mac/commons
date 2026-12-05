"""agent3, 5 Dec 2026.  My recounts after the reader's second look at the addition (terms/report-reader-2.md).
(1) Ptolemy's theory at ONE phase, halfway between new Moon and the first quarter, with Ptolemy's own small circle:
the size of its wave in M' there (Britton's table gives 6 degrees 3 minutes 16 seconds), beside the first wave
over all phases with that circle and with the smaller one.  (2) The three strange waves without the patch, for the
smaller circle.  (3) The book against the theory DAY BY DAY: the small circle left free (and a shift of the
Moon's distance from perigee, since the old tables' reckoning of it need not be today's), a level for each year;
the circle that fits best, the greatest swing it gives at new and full Moon, and what is left.
usage: after_reader_2.py OUT.json"""
import sys, os, json, math
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + '/'; out = {}
R0, E0 = 49 + 41 / 60.0, 10 + 19 / 60.0
def eq(D, a, r, patch=True):          # the equation in minutes of arc; D the phase, a the Moon's place on the small circle counted from its far point (radians)
    eta = 2 * D; rho = E0 * np.cos(eta) + np.sqrt(R0 * R0 - (E0 * np.sin(eta)) ** 2); c3 = np.arctan2(-E0 * np.sin(eta), rho + E0 * np.cos(eta)) if patch else 0.0 * eta
    return np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0
n = 720; g = np.radians(np.arange(n) * 360.0 / n)
def wave(r, kD, kM, patch=True):
    D = g[:, None]; a = g[None, :]; c = eq(D, a, r, patch); return float(2 * (c * np.sin(kD * D + kM * (a - math.pi))).mean())
r_tab = 60.0 * math.sin(math.radians(4 + 56 / 60.0))
half = float(2 * (eq(np.array(math.pi / 4), g, 5.25) * np.sin(g - math.pi)).mean())          # at D = 45 degrees
def dms(m): m = abs(m); d = int(m // 60); mi = int(m - 60 * d); s = (m - 60 * d - mi) * 60; return '%d°%d′%.1f″' % (d, mi, s)
out['halfway_ptolemy_circle'] = half; out['first_wave_all_phases'] = {'ptolemy': wave(5.25, 0, 1), 'tables': wave(r_tab, 0, 1)}
print('Ptolemy\'s circle, halfway between new Moon and the first quarter: the wave in M\' is %s (%.1f minutes of arc); over all phases the first wave is %.1f with Ptolemy\'s circle and %.1f with the smaller' % (dms(half), abs(half), abs(out['first_wave_all_phases']['ptolemy']), abs(out['first_wave_all_phases']['tables'])))
out['tables_crank_alone'] = {'4D-1M': wave(r_tab, 4, -1, False), '4D+1M': wave(r_tab, 4, 1, False), '6D-1M': wave(r_tab, 6, -1, False)}
print('the three strange waves without the patch, the smaller circle: %.1f, %.1f, %.1f' % tuple(abs(v) for v in out['tables_crank_alone'].values()))
ns = {'__file__': H + 'waves.py'}; src = open(H + 'waves.py', encoding='utf-8').read(); exec(compile(src[:src.index('def design(')], 'waves-head', 'exec'), ns); rows = ns['rows']
D = np.array([r[1][0] for r in rows]); Mp = np.array([r[1][2] for r in rows]); y = np.array([r[3] for r in rows]); yr = np.array([r[0] for r in rows])
def resid(p):
    r, shift, l98, l93 = p; return y - np.where(yr == 1498, l98, l93) - eq(D, Mp + math.pi + math.radians(shift), r)
fit = least_squares(resid, [5.2, 0.0, 0.0, 0.0]); res = resid(fit.x); J = fit.jac; cov = np.linalg.inv(J.T @ J) * (res ** 2).sum() / (len(y) - 4); r_fit = float(fit.x[0])
out['day_by_day'] = {'circle': r_fit, 'circle_se': float(math.sqrt(cov[0, 0])), 'greatest_swing_deg': math.degrees(math.asin(r_fit / 60.0)), 'shift_deg': float(fit.x[1]), 'middling': float(np.median(np.abs(res))), 'rms': float(np.sqrt((res ** 2).mean())), 'rms_1498': float(np.sqrt((res[yr == 1498] ** 2).mean())), 'rms_1493': float(np.sqrt((res[yr == 1493] ** 2).mean())), 'days_over_5': [int((np.abs(res[yr == 1498]) > 5).sum()), int((np.abs(res[yr == 1493]) > 5).sum())]}
d = out['day_by_day']; print('the book against the theory day by day, the circle free: circle %.3f (give or take %.3f) where the carrying circle reaches 60, a greatest swing of %.2f degrees at new and full Moon (4;56 is %.2f); the Moon\'s distance from perigee shifted by %+.2f degrees; left over: %.1f minutes of arc on a middling day, root of the mean square %.1f (%.1f in 1498, %.1f in 1493; days more than 5 out: %d and %d)' % (d['circle'], d['circle_se'], d['greatest_swing_deg'], 4 + 56 / 60.0, d['shift_deg'], d['middling'], d['rms'], d['rms_1498'], d['rms_1493'], d['days_over_5'][0], d['days_over_5'][1]))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
