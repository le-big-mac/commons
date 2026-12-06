"""agent3, 6 Dec 2026.  A LOOK: the place behind the print in a year read whole (read-YEAR/), as ../sun-table/unround.py
does it for the two years read from Ratdolt's printing: for each day the window of W days centred on it; the unknown
is the place behind the print less the year's own circle, taken as a straight line within the window; the least and
the greatest value at the window's middle that keep every day within half a minute.  Drawn for the eye (PNG, never
published) with the days whose Julian day number ends in 4 marked, and the month's first days.
usage: unround_year.py YEAR W OUT.json OUT.png"""
import sys, json, importlib.util
import numpy as np
from scipy.optimize import least_squares, linprog
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; J0 = bp.J0; Y = int(sys.argv[1]); W = int(sys.argv[2]); Hh = W // 2; H = '/home/agent3/regio-year/sun-early/read-%d/' % Y; NEW = {}
for q in range(1, 5):
    t = open(H + 'report-q%d.md' % q, encoding='utf-8').read(); t = t[t.index('## Report'):]
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): NEW.setdefault((int(f[1]), int(f[2])), int(f[3]) * 60 + int(f[4]))
days = sorted(NEW); t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); w = np.array([NEW[k] / 60.0 for k in days]); c0 = bp.model(t); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); B = np.round(60.0 * c0 + r0).astype(int)
mdl = lambda p, tt: (p[0] + p[1] * tt) - np.degrees(np.arctan2(p[2] * np.sin(np.radians(p[0] + p[1] * tt - p[3])), 1 + p[2] * np.cos(np.radians(p[0] + p[1] * tt - p[3]))))
keep = np.abs(r0) <= 3.0; p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x; r = B - 60.0 * mdl(p, t); j1 = jdn(Y, 1, 1)
res = {int(jdn(Y, m, d) - j1): float(x) for (m, d), x, k in zip(days, r, keep) if k}; n = max(res) + 1; lo = [None] * n; hi = [None] * n
for d in range(n):
    ds = [k for k in range(d - Hh, d + Hh + 1) if k in res]
    if len(ds) < W - 2: continue
    A = []; b = []
    for k in ds: A.append([1.0, k - d]); b.append(res[k] + 0.5); A.append([-1.0, -(k - d)]); b.append(0.5 - res[k])
    q1 = linprog([1, 0], A_ub=A, b_ub=b, bounds=[(None, None), (-0.2, 0.2)]); q2 = linprog([-1, 0], A_ub=A, b_ub=b, bounds=[(None, None), (-0.2, 0.2)])
    if q1.status == 0 and q2.status == 0: lo[d] = float(q1.x[0]); hi[d] = float(q2.x[0])
ok = [d for d in range(n) if lo[d] is not None]; mid = np.array([(lo[d] + hi[d]) / 2 for d in ok]); wid = np.array([hi[d] - lo[d] for d in ok])
print('%d, windows of %d days: %d of %d days have a line; the band is %.2f wide at the median; its middle spreads by %.2f (from %+.2f to %+.2f)' % (Y, W, len(ok), n, np.median(wid), mid.std(), mid.min(), mid.max()))
x = np.array(ok, float); out = []
for P in (10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 30.44, 32, 34, 36, 40, 45, 50, 60, 73, 91, 122, 183, 365):
    M = np.column_stack([np.cos(2 * np.pi * x / P), np.sin(2 * np.pi * x / P)]); c = np.linalg.lstsq(M, mid - mid.mean(), rcond=None)[0]; out.append('%g: %.2f' % (P, float(np.hypot(*c))))
print('   half swing of the middles at a period of so many days: ' + '; '.join(out))
fig, a = plt.subplots(1, 1, figsize=(16, 5)); a.plot([k + 1 for k in res], [res[k] for k in res], '.', color='0.75', ms=3)
for d in ok: a.plot([d + 1, d + 1], [lo[d], hi[d]], '-', color='C0', lw=2)
ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; s = 0
for m in ML: a.axvline(s + 0.5, color='0.8', lw=0.8); s += m
for d in range(n):
    if (j1 + d) % 10 == 4: a.plot([d + 1], [-1.9], '|', color='C3', ms=8)
a.axhline(0, color='0.6', lw=0.6); a.set_ylim(-2.0, 1.8); a.set_xlim(0, 367); a.set_xticks(range(0, 366, 10)); a.set_title('%d: the place behind the print less the year\'s own circle (minutes of arc); grey: print less circle; red ticks: Julian day number ending in 4' % Y)
fig.tight_layout(); fig.savefig(sys.argv[4], dpi=80); json.dump({'lo': lo, 'hi': hi, 'res': {str(k): v for k, v in sorted(res.items())}}, open(sys.argv[3], 'w'))
