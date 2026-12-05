"""agent3, 5 Dec 2026.  The Moon taken apart into its waves, once for the sky's Moon (NASA/JPL) and once for the
book's Moon (Regiomontanus's Ephemerides), over the 727 days of 1498 and 1493 that the page counts.  For each Moon:
its place along the ecliptic at the sundial's noon at Nuremberg (the book's Moon carried there by the book's two
rules, as in the page) less the evenly running mean Moon, fitted by least squares with a level for each year and a
sine and a cosine of each of 48 arguments built from D (the mean Moon's distance from the mean Sun), M (the Sun's
mean distance from its perigee), M' (the Moon's mean distance from its perigee) and F (its mean distance from its
node), by the usual short formulas for those four.  A wave's size is the root of the sum of the squares of its
two parts; its length in days is that of its argument.  As a check on the fit's steadiness it is made again on every other day (the two halves).  One year alone
cannot carry the fit: several pairs of waves keep nearly in step within a year.  Writes every wave of two
minutes of arc or more in either Moon, the left-overs, and the levels.     usage: waves.py OUT.json"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/../'
RATE = (445267.1114034, 35999.0502909, 477198.8675055, 483202.0175233)          # degrees a century: D, M, M', F
def elements(jd):
    T = (jd - 2451545.0) / 36525.0
    L = 218.3164477 + 481267.88123421 * T; D = 297.8501921 + RATE[0] * T; M = 357.5291092 + RATE[1] * T; Mp = 134.9633964 + RATE[2] * T; F = 93.2720950 + RATE[3] * T
    return L % 360.0, [math.radians(x % 360.0) for x in (D, M, Mp, F)]
ARGS = []
for d in (0, 1, 2, 3, 4, 6):
    for mp in (-3, -2, -1, 0, 1, 2, 3):
        if (d, mp) == (0, 0) or (d == 0 and mp < 0): continue
        ARGS.append((d, 0, mp, 0))
ARGS += [(0, 1, 0, 0), (0, 0, 0, 2), (2, -1, -1, 0), (2, -1, 0, 0), (0, 1, -1, 0), (0, 1, 1, 0), (2, 0, 0, -2), (0, 2, 0, 0), (2, 1, -1, 0), (2, 1, 0, 0)]
assert len(ARGS) == len(set(ARGS)) == 48
def name(k): return ' '.join(('%+d%s' % (c, s)).replace('+1', '+').replace('-1', '-') for c, s in zip(k, ('D', 'M', "M'", 'F')) if c).lstrip('+')
def days(k): return abs(36525.0 * 360.0 / sum(c * r for c, r in zip(k, RATE)))
rows = []; wrap = lambda x: (x + 180.0) % 360.0 - 180.0
for year, d in ((1498, H), (1493, H + 'second-year/')):
    for o in json.load(open(d + 'errors.json'))['rows']:
        if not o['whole'] or o['flagged']: continue
        L, el = elements(o['noon_jd']); a = 60.0 * wrap(o['sky_moon'] - L); b = 60.0 * wrap(o['book_moon'] - L) + 6.0 - o['tabella']; rows.append((year, el, a, b, b - a))
def design(rs, two):
    return np.array([([1.0 if r[0] == 1498 else 0.0, 1.0 if r[0] == 1493 else 0.0] if two else [1.0]) + [f(sum(c * e for c, e in zip(k, r[1]))) for k in ARGS for f in (math.sin, math.cos)] for r in rs])
def fit(rs, col, two):
    X = design(rs, two); y = np.array([r[col] for r in rs]); c, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ c; off = 2 if two else 1
    return {'levels': [float(v) for v in c[:off]], 'size': [float(np.hypot(c[off + 2 * i], c[off + 2 * i + 1])) for i in range(len(ARGS))], 'sin': [float(c[off + 2 * i]) for i in range(len(ARGS))], 'rms': float(np.sqrt((res ** 2).mean())), 'middling': float(np.median(np.abs(res))), 'n': len(rs)}
S, B, E = fit(rows, 2, True), fit(rows, 3, True), fit(rows, 4, True)          # the sky's Moon, the book's, and the book's error (the book's less the sky's)
half = lambda k: (fit([r for n, r in enumerate(rows) if n % 2 == k], 2, True), fit([r for n, r in enumerate(rows) if n % 2 == k], 3, True)); (S0, B0), (S1, B1) = half(0), half(1)          # every other day, as a check on the fit's steadiness
out = {'days': len(rows), 'waves_fitted': len(ARGS), 'sky': {k: S[k] for k in ('levels', 'rms', 'middling')}, 'book': {k: B[k] for k in ('levels', 'rms', 'middling')}, 'rows': []}
se = lambda f: f['rms'] * math.sqrt(2.0 / f['n'])
print('%d days of 1498 and 1493; %d waves fitted to each Moon; left over (root of the mean square): the sky\'s Moon %.2f minutes of arc, the book\'s %.2f (middling size %.1f); a wave\'s size is good to about %.2f (sky) and %.2f (book) by the fit\'s own scatter' % (len(rows), len(ARGS), S['rms'], B['rms'], B['middling'], se(S), se(B)))
print('the book\'s mean Moon less the sky\'s: %+.1f minutes of arc in 1498, %+.1f in 1493' % (B['levels'][0] - S['levels'][0], B['levels'][1] - S['levels'][1])); out['mean_moon_apart'] = [B['levels'][0] - S['levels'][0], B['levels'][1] - S['levels'][1]]
print('%-12s %6s | %8s %8s | on every other day: sky, sky; book, book' % ('wave', 'days', 'sky', 'book'))
order = sorted(range(len(ARGS)), key=lambda i: -max(S['size'][i], B['size'][i])); worst = 0.0
for i in order:
    if max(S['size'][i], B['size'][i]) < 2.0: continue
    r = {'wave': name(ARGS[i]), 'k': list(ARGS[i]), 'days': days(ARGS[i]), 'sky': S['size'][i], 'book': B['size'][i], 'error': E['size'][i], 'sky_sin': S['sin'][i], 'book_sin': B['sin'][i], 'sky_halves': [S0['size'][i], S1['size'][i]], 'book_halves': [B0['size'][i], B1['size'][i]]}
    worst = max(worst, abs(B0['size'][i] - B1['size'][i]), abs(S0['size'][i] - S1['size'][i])); out['rows'].append(r); print('%-12s %6.1f | %8.1f %8.1f | %6.1f %6.1f ; %6.1f %6.1f | in the book\'s error %5.1f' % (r['wave'], r['days'], r['sky'], r['book'], S0['size'][i], S1['size'][i], B0['size'][i], B1['size'][i], r['error']))
out['error'] = {'rms': E['rms'], 'middling': E['middling']}; out['largest_below_two'] = max(max(S['size'][i], B['size'][i]) for i in order if max(S['size'][i], B['size'][i]) < 2.0); out['halves_apart_at_most'] = worst
print('the two halves (every other day) differ in no wave listed by more than %.1f minutes of arc; the largest wave not listed is %.1f' % (worst, out['largest_below_two']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print(sys.argv[1], os.path.getsize(sys.argv[1]), 'bytes')
