"""test-core.py PRODUCT MLO -- hold the page's core (core.js on data.json) against lib.py on the product itself, at every setting the
page can be put in: the number of cruises, the three trends, the give-or-take of the trend of pH (twice lib.py's widened error),
whether the fall is clear, both ends of the line, and the words made from them."""
import sys, os, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import load, fit, window
t, d = load(sys.argv[1]); ph = d['pHcalc_insitu']; co = d['pCO2calc_insitu']
mlo = {int(l.split()[0]): float(l.split()[1]) for l in open(sys.argv[2]) if l.strip() and not l.startswith('#')}
ys = sorted(mlo)
def air(tt): return float(np.interp(tt, [y + 0.5 for y in ys], [mlo[y] for y in ys]) * (1 - 0.0306))
js = json.loads(subprocess.run(['node', os.path.join(HERE, 'dump.js')], capture_output=True, text=True, check=True).stdout)
WORD = {5: 'five', 10: 'ten', 20: 'twenty'}
def num4(v):
    s = '%.4f' % abs(v); return '%.5f' % abs(v) if s == '0.0000' else s
def signed1(v):
    s = '%.1f' % abs(v); return ('' if s == '0.0' else ('−' if v < 0 else '+')) + s
bad = 0; seen = 0; worst = 0.0; least = 9.0; ups = {}; dims = {}; nearest = 9.0
want = [(L, a) for L in (5, 10, 20) for a in range(1989, 2026 - L)] + [(0, 1989)]
assert [(s['L'], s['a']) for s in js['states']] == want, 'the settings are not the ones expected'
for s in js['states']:
    L, a = s['L'], s['a']; seen += 1
    if L: tw, pw = window(t, ph, a, a + L); _, cw = window(t, co, a, a + L); A, B = a, a + L; x1, x2 = A, B
    else:
        ok = ~np.isnan(ph); tw, pw, cw = t, ph, co; A, B = 1989, 2025; x1, x2 = float(t[ok][0]), float(t[ok][-1])
    rp = fit(tw, pw); rc = fit(tw, cw)
    line = lambda x: rp['level'] + rp['trend'] * (x - 2000)
    pairs = [(s['n'], rp['n'], 0), (s['ph'], rp['trend'], 1e-9), (s['about'], 2 * rp['trend_se_ar'], 1e-9), (s['sea'], rc['trend'], 1e-7), (s['air'], (air(B) - air(A)) / (B - A), 1e-10),
             (s['x1'], x1, 0), (s['x2'], x2, 0), (s['y1'], line(x1), 1e-9), (s['y2'], line(x2), 1e-9), (s['b'], B, 0)]
    for got, exp, tol in pairs:
        worst = max(worst, abs(got - exp) / max(tol, 1e-300) if tol else 0.0)
        if abs(got - exp) > tol: bad += 1; print('DIFFERENT at', L, a, got, exp)
    years = '%d to %d' % (a, a + L - 1) if L else 'All of it, 1988 to 2024'; about = ' a year, give or take %s' % num4(2 * rp['trend_se_ar'])
    clear = rp['trend'] + 2 * rp['trend_se_ar'] < 0; nearest = min(nearest, abs(rp['trend'] + 2 * rp['trend_se_ar']))
    if s['clear'] != clear: bad += 1; print('CLEAR DIFFERS at', L, a)
    bold = years + (': the pH fell by %s%s.' % (num4(rp['trend']), about) if clear else (': no clear fall (\u2212%s%s).' % (num4(rp['trend']), about) if rp['trend'] < 0 else ': no fall to be seen (+%s%s).' % (num4(rp['trend']), about)))
    small = '%d cruises. Carbon dioxide over the same years, in microatmospheres a year: %s in the water, %s in the air.' % (rp['n'], signed1(rc['trend']), signed1((air(B) - air(A)) / (B - A)))
    if s['words'] != [bold, small]: bad += 1; print('WORDS DIFFER at', L, a, s['words'], [bold, small])
    if L and not clear: dims.setdefault(L, []).append(a)
    least = min(least, abs(rp['trend']))
    if L and rp['trend'] >= 0: ups.setdefault(L, []).append(a)
for L in (5, 10, 20):
    n = 2026 - L - 1989; up = ups.get(L, []); dim = dims.get(L, [])
    # a bar is hidden behind its mark when half its length, in the lower picture (98 units for 0.012 of pH a year), is under the mark's 3 units
    hidden = all(2 * fit(*window(t, ph, a, a + L))['trend_se_ar'] / 0.012 * 98 < 3 for a in range(1989, 2026 - L))
    if not dim: exp = 'In all %d windows of %s years the bar stays below the line of no change%s: the fall is clear.' % (n, WORD[L], ' (the bars are shorter than the marks)' if hidden else '')
    else: exp = 'In %d of the %d windows of %s years the bar reaches the line of no change: no clear fall (hollow marks).' % (len(dim), n, WORD[L])
    if js['counts'][str(L)] != exp: bad += 1; print('COUNT DIFFERS', L, js['counts'][str(L)], '|', exp)
    assert set(up) <= set(dim)
    print('  windows of %d years: %d; no clear fall in %d%s; pH not falling in %d%s' % (L, n, len(dim), (': ' + ', '.join(map(str, dim))) if dim else '', len(up), (': ' + ', '.join(map(str, up))) if up else ''))
print('%d settings compared; %d different; the largest difference is %.3f of what is allowed; the smallest trend of pH in any setting is %.6f a year; the nearest any setting comes to the edge of "clear" is %.6f' % (seen, bad, worst, least, nearest))
