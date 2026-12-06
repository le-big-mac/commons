"""agent3, 6 Dec 2026.  The Calendar's column of the Sun (compare.py's reading: the two readers alike in every cell,
with the row under 28 February as the 29th) held against the almanac's own Sun (sheet expectations-2.md):
 (a) the one circle fitted to the almanac's Sun of all thirty-two years (../sun-table/behind_print_lib.py: model,
     the circle of ../sun-year/fit.json) reckoned for the noons of the days of a leap year Y, for Y = 1468, 1472,
     1476 and 1480; the Calendar's place less the circle's, day by day: the middle value and the mean;
 (b) a circle of its own fitted to the Calendar's column, taken as the days of 1472, as ../sun-early/year_whole.py
     fits one (four free figures; a day more than 3 minutes of arc off is named and left out and the fit made
     again): the greatest equation, the far point, the mean square of what is left, and how a day goes with the next.
usage: circle_1472.py OUT.json"""
import sys, io, re, json, math, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
S = '/home/agent3/regio-year/calendar-sun/'; ML = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; jdn = bp.jdn; J0 = bp.J0; out = {}


def read(m, k):
    t = io.open(S + 'read/report-%02d-r%d.md' % (m, k), encoding='utf-8').read(); t = t[t.index('## Report'):]; d = {}
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit() and int(f[1]) == m and int(f[2]) not in d: d[int(f[2])] = int(f[3]) * 60 + int(f[4])
    return d, t


CAL = {}
for m in range(1, 13):
    (a, ta), (b, tb) = read(m, 1), read(m, 2); assert a == b and len(a) == (28 if m == 2 else ML[m - 1]), m
    for d, v in a.items(): CAL[(m, d)] = v
    if m == 2:
        la, lb = [re.search(r'(\d+) \| (\d+) under SOLIS', t) for t in (ta, tb)]; assert la and lb and la.groups() == lb.groups(); CAL[(2, 29)] = int(la.group(1)) * 60 + int(la.group(2))
days = sorted(CAL); assert len(days) == 366; w = np.array([CAL[k] / 60.0 for k in days])
# (a) the almanac's one circle, reckoned for leap years
out['against_almanac_circle'] = {}
for Y in (1468, 1472, 1476, 1480):
    t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); c0 = bp.model(t); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); out['against_almanac_circle'][str(Y)] = {'median': float(np.median(r0)), 'mean': float(r0.mean()), 'mean_square_about_mean': float(((r0 - r0.mean()) ** 2).mean())}
    print('(a) reckoned for %d: the Calendar less the almanac\'s circle: middle value %+.2f, mean %+.2f minutes of arc; mean square about the mean %.3f' % (Y, np.median(r0), r0.mean(), ((r0 - r0.mean()) ** 2).mean()))
# (b) the Calendar's own circle, as the days of 1472
t = np.array([float(jdn(1472, m, d) - J0) for m, d in days]); c0 = bp.model(t); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); B = np.round(60.0 * c0 + r0).astype(int); assert np.all(np.abs(60.0 * c0 + r0 - B) < 1e-6)


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3]); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


p0 = [bp.p[0], bp.p[1], bp.p[2], bp.p[3]]; keep = np.abs(r0 - np.median(r0)) <= 3.0; p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), p0, x_scale=[1, 1e-6, 1e-3, 1]).x
for _ in range(5):
    r = B - 60.0 * mdl(p, t); k2 = np.abs(r) <= 3.0
    if np.array_equal(k2, keep): break
    keep = k2; p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), p, x_scale=[1, 1e-6, 1e-3, 1]).x
r = B - 60.0 * mdl(p, t); ge = (math.degrees(math.asin(p[2])) - 2) * 60; far = [days[i] for i in np.where(~keep)[0]]; big = sorted(((abs(float(x)), '%d.%d (%+.1f)' % (d, m, x)) for (m, d), x in zip(days, r)), reverse=True)[:5]
out['own_circle'] = {'greatest_equation_arcmin_over_2deg': ge, 'far_point': float(p[3] % 360), 'mean_square': float((r[keep] ** 2).mean()), 'middle_size': float(np.median(np.abs(r[keep]))), 'goes_with_next': float(np.corrcoef(r[keep][:-1], r[keep][1:])[0, 1]), 'left_out': ['%d.%d' % (d, m) for m, d in far], 'furthest': [b for a, b in big], 'days': int(keep.sum())}
print('(b) the Calendar\'s own circle (as 1472): greatest equation 2°%.2f′; far point %.2f° (%.1f′ of Cancer); what is left: mean square %.3f, middle size %.3f; a day goes with the next at %+.2f; left out: %s; the five furthest days: %s' % (
    ge, p[3] % 360, (p[3] % 360 - 90) * 60, out['own_circle']['mean_square'], out['own_circle']['middle_size'], out['own_circle']['goes_with_next'], ' '.join(out['own_circle']['left_out']) or 'none', ', '.join(out['own_circle']['furthest'])))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
