"""agent3, 6 Dec 2026.  The twenty years 1487 to 1506 read whole (sheet expectations-late.md): from the files that
year_whole.py wrote (whole-YEAR.json): for each year the table's share of the days between at the ending 4, the best
of the other endings, the common days with the earlier reading and the cells left unread; the twenty years together;
and the circle of ALL the tenth days (Julian day number ending in 4) of 1486 to 1506 as read whole: five free
figures as ../sun-table/tenth_fit.py, a level for each year taken out, the give-or-take from whole years drawn again
(300 drawings, seed 1486).     usage: late_all.py OUT.json"""
import sys, io, json, math
import numpy as np
from scipy.optimize import least_squares
src = io.open('/home/agent3/regio-year/sun-early/pairs_look.py', encoding='utf-8').read(); lib = src[:src.index('Y = [int(a) for a in sys.argv[1:]]')]; ns = {}; exec(compile(lib, 'pairs_look_head', 'exec'), ns); load = ns['load']; bp = ns['bp']; jdn = bp.jdn; J0 = bp.J0
ALF = 365 + 5 / 24.0 + 49 / 1440.0 + 16 / 86400.0; out = {'years': {}}; R = 0; Dd = 0
for y in range(1487, 1507):
    W = json.load(open('whole-%d.json' % y)); e4 = W['endings']['4']; best_other = max(W['endings'][str(e)]['share'] for e in range(10) if e != 4); R += e4['right']; Dd += e4['days']
    out['years'][str(y)] = {'share': W['share_at_4'], 'right': e4['right'], 'days': e4['days'], 'whole': e4['whole'], 'stretches': e4['stretches'], 'best_other': best_other, 'same': W['same'], 'common': W['common'], 'unread': W['unread'], 'ge': W['greatest_equation_arcmin_over_2deg']}
    print('%d: the table gives %3d of %3d days between (%.3f; all nine in %2d of %2d stretches); best other ending %.3f; common days the same %d of %d; unread %d' % (y, e4['right'], e4['days'], W['share_at_4'], e4['whole'], e4['stretches'], best_other, W['same'], W['common'], W['unread']))
ys = out['years']; out['years_090'] = sum(v['share'] >= 0.90 for v in ys.values()); out['years_best'] = sum(v['share'] > v['best_other'] for v in ys.values()); out['together'] = R / Dd; out['right'] = R; out['days'] = Dd
print('1487 to 1506: 0.90 or more in %d of 20 years; the ending 4 the best in %d of 20; together %d of %d days between (%.3f)' % (out['years_090'], out['years_best'], R, Dd, R / Dd))
# the circle of all the tenth days of 1486 to 1506
rows = []
for y in range(1486, 1507):
    for (m, d), (b, r) in load(y).items():
        j = jdn(y, m, d)
        if j % 10 == 4 and (m, d) != (2, 29): rows.append((y, float(j - J0), float(b)))
Y = np.array([a[0] for a in rows]); T = np.array([a[1] for a in rows]); B = np.array([a[2] for a in rows]); XS = [1, 1e-6, 1e-3, 1, 1e-2]
def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))
def fit(t, b, yy, start):
    p = least_squares(lambda q: b - 60.0 * mdl(q, t), start, x_scale=XS).x; r = b - 60.0 * mdl(p, t); lv = {y: r[yy == y].mean() for y in set(yy)}; r = r - np.array([lv[y] for y in yy])
    L = p[0] + p[1] * t; a = np.radians(L - p[3] - p[4] * t / 365.25); c = np.linalg.lstsq(np.column_stack([np.cos(3 * a), np.sin(3 * a)]), r, rcond=None)[0]
    return p, {'ge': (math.degrees(math.asin(p[2])) - 2) * 60, 'year_less_alfonsine_s': (360.0 / p[1] - ALF) * 86400, 'mean_square': float((r * r).mean()), 'wave3_minus_sine': float(-c[1]), 'far_point_yearly': float(p[4])}
p, o = fit(T, B, Y, list(bp.p)); rng = np.random.default_rng(1486); got = []
for _ in range(300):
    yy = rng.choice(np.arange(1486, 1507), 21); k = np.concatenate([np.where(Y == y)[0] for y in yy]); yb = np.concatenate([np.full((Y == y).sum(), i) for i, y in enumerate(yy)]); got.append(fit(T[k], B[k], yb, p)[1])
for key in ('ge', 'year_less_alfonsine_s', 'wave3_minus_sine'): o[key + '_se'] = float(np.std([g[key] for g in got]))
o['rows'] = len(rows); out['tenth_days_1486_1506'] = o
print('the tenth days of 1486 to 1506, %d rows: greatest equation 2°%.2f′ (give or take %.2f); the year less the Alfonsine year as I remember it %+.1f s (give or take %.1f); mean square left %.3f; the wave three times round %+.3f (give or take %.3f)' % (o['rows'], o['ge'], o['ge_se'], o['year_less_alfonsine_s'], o['year_less_alfonsine_s_se'], o['mean_square'], o['wave3_minus_sine'], o['wave3_minus_sine_se']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
