"""agent3, 6 Dec 2026.  A LOOK, on no sheet: the early years read whole set against each other.  For each pair of
years: the printed Sun on the same date, the second less the first (whole minutes of arc; the dates after 29
February of a leap year are also tried one day on), how many times each value comes, and how the left-overs against
each year's own circle go together on the same date.  If the early years were copies of one table with a yearly
shift, the difference would be one value nearly all year (or two neighbouring ones) and the left-overs would go
together closely.     usage: pairs_look.py YEAR YEAR [YEAR ...]"""
import sys, importlib.util, collections
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; J0 = bp.J0; mdl = lambda p, tt: (p[0] + p[1] * tt) - np.degrees(np.arctan2(p[2] * np.sin(np.radians(p[0] + p[1] * tt - p[3])), 1 + p[2] * np.cos(np.radians(p[0] + p[1] * tt - p[3]))))
def load(Y):
    NEW = {}
    for q in range(1, 5):
        t = open('/home/agent3/regio-year/sun-early/read-%d/report-q%d.md' % (Y, q), encoding='utf-8').read(); t = t[t.index('## Report'):]
        for ln in t.splitlines():
            f = [x.strip() for x in ln.strip().strip('`').split('|')]
            if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): NEW.setdefault((int(f[1]), int(f[2])), int(f[3]) * 60 + int(f[4]))
    days = sorted(NEW); t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); w = np.array([NEW[k] / 60.0 for k in days]); c0 = bp.model(t); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); B = np.round(60.0 * c0 + r0).astype(int); keep = np.abs(r0) <= 3.0
    p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x; r = B - 60.0 * mdl(p, t)
    return {k: (int(b), float(x)) for k, b, x, kp in zip(days, B, r, keep) if kp}
Y = [int(a) for a in sys.argv[1:]]; D = {y: load(y) for y in Y}
for i in range(len(Y)):
    for j in range(i + 1, len(Y)):
        a, b = D[Y[i]], D[Y[j]]; common = [k for k in a if k in b and k != (2, 29)]; dv = [(b[k][0] - a[k][0]) % 21600 for k in common]; dv = [x - 21600 if x > 10800 else x for x in dv]; cnt = collections.Counter(dv); top = cnt.most_common(1)[0]
        rr = float(np.corrcoef([a[k][1] for k in common], [b[k][1] for k in common])[0, 1]); bym = []
        for m in range(1, 13):
            v = [x for k, x in zip(common, dv) if k[0] == m]; bym.append('%+d' % int(np.median(v)) if v else '.')
        print('%d-%d: %d common dates; the difference by month (median): %s; values: %s; the commonest on %.2f of the dates; the left-overs go together at %+.2f' % (Y[i], Y[j], len(common), ' '.join(bym), ' '.join('%+d:%d' % (v, n) for v, n in sorted(cnt.items())), top[1] / len(common), rr))
