"""agent3, 5 Dec 2026.  A look: the Moon's motion taken apart into its waves, once for the sky's Moon (NASA/JPL) and
once for the book's Moon (Regiomontanus's Ephemerides), over the days of 1498 and 1493 read for the page.  For each
Moon: its place along the ecliptic less the evenly running mean Moon, fitted by least squares with a level for each
year and a sine and a cosine of each of a list of arguments (D the mean Moon's distance from the mean Sun, M the
Sun's mean distance from its perigee, M' the Moon's mean distance from its perigee, F its mean distance from its
node; the usual short formulas).  Printed: each wave's size in the sky's Moon, in the book's Moon, and in the
book's error (book less sky), in minutes of arc.  The book's Moon is carried to the sundial's noon by its two
rules, as in the page.     usage: terms.py OUT.json"""
import sys, os, json, math
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/../'
ARGS = [('M\'', (0, 0, 1, 0)), ('2D-M\'', (2, 0, -1, 0)), ('2D', (2, 0, 0, 0)), ('2M\'', (0, 0, 2, 0)), ('M', (0, 1, 0, 0)), ('2F', (0, 0, 0, 2)), ('2D-2M\'', (2, 0, -2, 0)), ('2D-M-M\'', (2, -1, -1, 0)), ('2D+M\'', (2, 0, 1, 0)), ('2D-M', (2, -1, 0, 0)), ('M-M\'', (0, 1, -1, 0)), ('D', (1, 0, 0, 0)), ('M+M\'', (0, 1, 1, 0)), ('2F-2D', (-2, 0, 0, 2))]
def elements(jd):
    T = (jd - 2451545.0) / 36525.0
    L = 218.3164477 + 481267.88123421 * T; D = 297.8501921 + 445267.1114034 * T; M = 357.5291092 + 35999.0502909 * T; Mp = 134.9633964 + 477198.8675055 * T; F = 93.2720950 + 483202.0175233 * T
    return L % 360.0, [math.radians(x % 360.0) for x in (D, M, Mp, F)]
rows = []
for year, d in ((1498, H), (1493, H + 'second-year/')):
    for o in json.load(open(d + 'errors.json'))['rows']:
        if not o['whole'] or o['flagged']: continue
        L, el = elements(o['noon_jd']); wrap = lambda x: (x + 180.0) % 360.0 - 180.0
        rows.append((year, el, 60.0 * wrap(o['sky_moon'] - L), 60.0 * wrap(o['book_moon'] - L) + 6.0 - o['tabella']))
X = []
for year, el, _, _ in rows:
    b = [1.0 if year == 1498 else 0.0, 1.0 if year == 1493 else 0.0]
    for _, k in ARGS:
        a = sum(c * e for c, e in zip(k, el)); b += [math.sin(a), math.cos(a)]
    X.append(b)
X = np.array(X); sky = np.array([r[2] for r in rows]); book = np.array([r[3] for r in rows]); out = {'days': len(rows), 'terms': []}
def fit(y): c, *_ = np.linalg.lstsq(X, y, rcond=None); res = y - X @ c; return c, float(np.sqrt((res ** 2).mean()))
cs, rs = fit(sky); cb, rb = fit(book); ce, re_ = fit(book - sky)
print('%d days of two years; left over after the %d waves: the sky\'s Moon %.1f minutes of arc, the book\'s %.1f, the book\'s error %.1f' % (len(rows), len(ARGS), rs, rb, re_))
print('%-9s %22s %22s %22s' % ('wave', 'in the sky\'s Moon', 'in the book\'s Moon', 'in the book\'s error'))
for i, (name, _) in enumerate(ARGS):
    j = 2 + 2 * i; f = lambda c: (float(np.hypot(c[j], c[j + 1])), float(c[j]), float(c[j + 1])); a, b, e = f(cs), f(cb), f(ce); out['terms'].append({'wave': name, 'sky': a, 'book': b, 'error': e})
    print('%-9s %7.1f (%+7.1f %+6.1f) %7.1f (%+7.1f %+6.1f) %7.1f (%+7.1f %+6.1f)' % (name, a[0], a[1], a[2], b[0], b[1], b[2], e[0], e[1], e[2]))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
