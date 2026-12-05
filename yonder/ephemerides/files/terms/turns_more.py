"""agent3, 5 Dec 2026.  A look: are there other shifted turns?  For the four years of the map (1489, 1497, 1499,
1506) only the days that the aspects needed were read (some 147 a year, in pairs); for each such day the book's
Moon AS PRINTED is held against Ptolemy's theory (the circle 5.154) at the clock's noon at Nuremberg, the sign of
the zodiac taken as the one that puts the book's Moon nearest the theory's.  The days are cut into turns of the
Moon on its small circle (far point to far point, by the mean elements), and for each turn with six read days or
more the shift of the phase that fits best is found, with a level.  As a test the same is done first for 1498 and
1493 from every day's reading: the turn of 6 January to 2 February 1493 must come out, and no other.
usage: turns_more.py OUT.json"""
import sys, os, json, math, re
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + '/'
R0, E0, r = 49 + 41 / 60.0, 10 + 19 / 60.0, 5.154
def eq(D, a):
    eta = 2 * D; rho = E0 * np.cos(eta) + np.sqrt(R0 * R0 - (E0 * np.sin(eta)) ** 2); c3 = np.arctan2(-E0 * np.sin(eta), rho + E0 * np.cos(eta)); return np.degrees(np.arctan2(r * np.sin(c3 - a), rho + r * np.cos(c3 - a))) * 60.0
def elements(jd):
    T = (jd - 2451545.0) / 36525.0; L = 218.3164477 + 481267.88123421 * T; D = 297.8501921 + 445267.1114034 * T; Mp = 134.9633964 + 477198.8675055 * T; return L % 360.0, math.radians(D % 360.0), math.radians(Mp % 360.0)
def jdn(y, m, d): return 367 * y - int(7 * (y + 5001 + int((m - 9) / 7)) / 4) + int(275 * m / 9) + d + 1729777
def lines(path): return [[f.strip() for f in ln.split('|')] for ln in open(path, encoding='utf-8').read().splitlines() if ln.startswith('day |')]
wrap = lambda x: (x + 180.0) % 360.0 - 180.0; rms = lambda v: float(np.sqrt((v ** 2).mean()))
def year_rows(year, paths):
    seen = {}; out = []
    for p in paths:
        for f in lines(p):
            if not all(re.fullmatch(r'\d+', x) for x in f[3:7]): continue
            m, d, md, mm = int(f[1]), int(f[2]), int(f[5]), int(f[6])
            if not (0 <= md <= 29 and 0 <= mm <= 59): continue
            seen[(m, d)] = (md, mm)
    for (m, d), (md, mm) in sorted(seen.items()):
        jd = jdn(year, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
        book = min((30.0 * s + md + mm / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))); out.append({'key': '%02d-%02d' % (m, d), 'D': D, 'a': a, 'res': 60.0 * wrap(book - th), 'place': math.degrees(a) % 360.0, 'jd': jd})
    return out
def turns_of(rows):
    T = []; cur = []
    for o in rows:
        if cur and (o['place'] < cur[-1]['place'] or o['jd'] - cur[-1]['jd'] > 20): T.append(cur); cur = []
        cur.append(o)
    T.append(cur); return T
def fit(t):
    D = np.array([o['D'] for o in t]); a = np.array([o['a'] for o in t]); y = np.array([o['res'] for o in t]); f = lambda p: y - p[1] - (eq(D + math.radians(p[0]), a) - eq(D, a)); ft = least_squares(f, [0.0, 0.0]); res = f(ft.x); J = ft.jac; cov = np.linalg.inv(J.T @ J) * (res ** 2).sum() / max(1, len(y) - 2); return float(ft.x[0]), float(math.sqrt(cov[0, 0])), rms(y - np.median(y)), rms(res), float(ft.x[1])
SRC = {1498: [H + '../days-A1.md', H + '../days-A2.md'], 1493: [H + '../second-year/days-B1.md', H + '../second-year/days-B2.md'], 1489: [H + '../map/1489/days.md'], 1497: [H + '../map/1497/days.md'], 1499: [H + '../map/1499/days.md'], 1506: [H + '../map/1506/days.md']}
out = {}
for year in (1498, 1493, 1489, 1497, 1499, 1506):
    rows = year_rows(year, SRC[year]); T = [t for t in turns_of(rows) if len(t) >= 6]; res = []
    for t in T:
        sh, se, before, after, lvl = fit(t); res.append({'first': t[0]['key'], 'last': t[-1]['key'], 'days': len(t), 'shift': sh, 'se': se, 'before': before, 'after': after, 'level': lvl})
    out[str(year)] = res; big = [x for x in res if abs(x['shift']) > 2.0 and abs(x['shift']) > 4 * x['se']]
    print('%d: %d days read; %d turns with six read days or more; middling left-over after the turn\'s own level and shift %.1f minutes of arc; shifts of more than two degrees (and four times their give-or-take): %s' % (year, len(rows), len(res), float(np.median([x['after'] for x in res])), '; '.join('%s to %s %+.1f (%.1f), %d days, left %.1f -> %.1f' % (x['first'], x['last'], x['shift'], x['se'], x['days'], x['before'], x['after']) for x in big) or 'none'))
    print('      all shifts: ' + ' '.join('%+.1f' % x['shift'] for x in res))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
