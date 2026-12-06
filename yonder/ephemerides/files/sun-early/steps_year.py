"""agent3, 6 Dec 2026.  A LOOK: a year read whole (read-YEAR/report-q*.md), month by month: the printed Sun's daily
steps less 56 minutes of arc, beside the steps of the year's own circle rounded to the minute; and the left-overs
(print less the year's own circle) in tenths of a minute of arc.     usage: steps_year.py YEAR"""
import sys, json, math, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; J0 = bp.J0; Y = int(sys.argv[1]); H = '/home/agent3/regio-year/sun-early/read-%d/' % Y; NEW = {}
for q in range(1, 5):
    t = open(H + 'report-q%d.md' % q, encoding='utf-8').read(); t = t[t.index('## Report'):]
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): NEW.setdefault((int(f[1]), int(f[2])), int(f[3]) * 60 + int(f[4]))
days = sorted(NEW); t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); w = np.array([NEW[k] / 60.0 for k in days]); c0 = bp.model(t); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); B = np.round(60.0 * c0 + r0).astype(int)
mdl = lambda p, tt: (p[0] + p[1] * tt) - np.degrees(np.arctan2(p[2] * np.sin(np.radians(p[0] + p[1] * tt - p[3])), 1 + p[2] * np.cos(np.radians(p[0] + p[1] * tt - p[3]))))
keep = np.abs(r0) <= 3.0; p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x; C = 60.0 * mdl(p, t); r = B - C; V = dict(zip(days, B)); CC = dict(zip(days, np.round(C).astype(int))); RR = dict(zip(days, r))
ML = [31, 29 if Y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; nxt = lambda m, d: (m, d + 1) if d < ML[m - 1] else (m + 1, 1)
print('%d: steps less 56 (book over circle), then the left-overs in tenths of a minute of arc' % Y)
for m in range(1, 13):
    b = ''.join((lambda s: str(s) if 0 <= s <= 9 else '?')(V[nxt(m, d)] - V[(m, d)] - 56) if (m, d) in V and nxt(m, d) in V else '.' for d in range(1, ML[m - 1] + 1)); c = ''.join(str(CC[nxt(m, d)] - CC[(m, d)] - 56) if (m, d) in CC and nxt(m, d) in CC else '.' for d in range(1, ML[m - 1] + 1))
    print('%2d book   %s\n   circle %s\n   left   %s' % (m, b, c, ' '.join('%+3d' % round(10 * RR[(m, d)]) if (m, d) in RR and abs(RR[(m, d)]) < 9.9 else '  .' for d in range(1, ML[m - 1] + 1))))
