"""agent3, 6 Dec 2026.  After the fit of sun_year.py (not on the sheet): the thirty-two years' levels looked at more closely.
 (1) the straight line through them again, by least squares without 1506 and by the median of all pairwise slopes (Theil-Sen);
 (2) the levels within the years that stand furthest from the line, quarter by quarter, to see whether a whole year or a part of it is shifted;
 (3) the same year's level from Ratdolt's printing where it was read (map/YEAR/days.md for 1484 to 1487 and 1489 to 1506), to tell the book from a reader.
usage: year_levels.py FIT.json OUT.json"""
import sys, os, json, math
import numpy as np
R = '/home/agent3/regio-year/'; F = json.load(open(sys.argv[1])); src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']; J0 = jdn(1491, 1, 1); YEARS = list(range(1475, 1507))
p = [F['L0_1491'], F['n'], F['e'], F['far_point_1491'], F['far_point_yearly']]
def model(tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3] - p[4] * tt / 365.25); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))
def load(paths):
    rows = {}
    for q in paths:
        if not os.path.exists(q): continue
        for ln in open(q, encoding='utf-8').read().splitlines():
            f = [x.strip() for x in ln.split('|')]
            if ln.startswith('day |') and len(f) >= 5 and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): rows.setdefault((int(f[1]), int(f[2])), int(f[3]) + int(f[4]) / 60.0)
    return rows
def lefts(y, rows):
    k = sorted(rows); tt = np.array([jdn(y, m, d) - J0 for m, d in k], float); w = np.array([rows[x] for x in k]); r = 60.0 * ((w - model(tt) + 15.0) % 30.0 - 15.0); ok = np.abs(r) <= 3.0
    return [x for x, o in zip(k, ok) if o], r[ok]
lead = np.array([F['lead_by_year'][str(y)] for y in YEARS]); mid = np.array([y + 0.5 for y in YEARS]); out = {}
def line(x, v):
    G = np.column_stack([np.ones(len(x)), x - 1491.0]); c, rss = np.linalg.lstsq(G, v, rcond=None)[:2]; sd = math.sqrt(float(rss[0]) / (len(x) - 2)); return c, sd, sd / math.sqrt(((x - x.mean()) ** 2).sum())
c, sd, se = line(mid, lead); c2, sd2, se2 = line(mid[:-1], lead[:-1]); i, j = np.triu_indices(32, 1); ts = float(np.median((lead[j] - lead[i]) / (mid[j] - mid[i])))
sec = lambda slope: -slope / 60.0 / 365.25 / F['n'] * F['year_days'] * 86400          # a slope of the lead (minutes of arc a year) as seconds of the year's length against modern theory's
print('(1) the line through all thirty-two: %.4f a year (give or take %.4f; scatter %.3f): the book\'s year longer than modern theory\'s by %.1f seconds (give or take %.1f)' % (c[1], se, sd, sec(c[1]), abs(sec(se))))
print('    without 1506: %.4f a year (give or take %.4f; scatter %.3f): longer by %.1f seconds (give or take %.1f)' % (c2[1], se2, sd2, sec(c2[1]), abs(sec(se2))))
print('    the median of all pairwise slopes: %.4f a year: longer by %.1f seconds; the Alfonsine year as remembered would be longer by %.1f' % (ts, sec(ts), (F['year_alfonsine_remembered'] - F['year_modern_days']) * 86400))
out['line_all'] = {'slope': float(c[1]), 'se': se, 'seconds': sec(c[1]), 'seconds_se': abs(sec(se))}; out['line_without_1506'] = {'slope': float(c2[1]), 'se': se2, 'seconds': sec(c2[1]), 'seconds_se': abs(sec(se2)), 'scatter': sd2}; out['theil_sen'] = {'slope': ts, 'seconds': sec(ts)}
off = lead - (c2[0] + c2[1] * (mid - 1491.0)); order = np.argsort(-np.abs(off)); print('(2) the years furthest from the line without 1506: ' + ', '.join('%d (%+.2f)' % (YEARS[k], off[k]) for k in order[:5]))
out['furthest'] = {str(YEARS[k]): float(off[k]) for k in order[:5]}; out['quarters'] = {}; out['ratdolt'] = {}
for k in order[:5]:
    y = YEARS[k]; paths = [R + 'first-printing/days-%d/days.md' % y, R + 'first-printing/days-%d/days-rest.md' % y] if os.path.exists(R + 'first-printing/days-%d/days.md' % y) else [R + 'map/%d/days.md' % y]
    keys, r = lefts(y, load(paths)); q = [float(np.mean(r[[i for i, x in enumerate(keys) if (x[0] - 1) // 3 == qq]])) for qq in range(4)]; out['quarters'][str(y)] = q
    line2 = '    %d: the left-overs by quarter of the year %s' % (y, ' '.join('%+.2f' % v for v in q))
    if os.path.exists(R + 'first-printing/days-%d/days.md' % y):
        k2, r2 = lefts(y, load([R + 'map/%d/days.md' % y])); line2 += '; from Ratdolt\'s printing, whole year %+.2f against %+.2f from the first printing' % (float(np.mean(r2)), float(np.mean(r))); out['ratdolt'][str(y)] = [float(np.mean(r2)), float(np.mean(r))]
    print(line2)
st = {'1475 to 1483': range(1475, 1484), '1484 to 1488': range(1484, 1489), '1490 to 1496': range(1490, 1497), '1497 to 1505': range(1497, 1506)}
print('(3) the stretches of the aspect hours (seen afterwards, on no sheet): ' + '; '.join('%s: level %.2f, scatter %.2f' % (nm, float(np.mean([F['lead_by_year'][str(y)] for y in ys])), float(np.std([F['lead_by_year'][str(y)] for y in ys], ddof=1))) for nm, ys in st.items()) + '; 1489: %.2f; 1506: %.2f' % (F['lead_by_year']['1489'], F['lead_by_year']['1506']))
out['stretches'] = {nm: [float(np.mean([F['lead_by_year'][str(y)] for y in ys])), float(np.std([F['lead_by_year'][str(y)] for y in ys], ddof=1))] for nm, ys in st.items()}
json.dump(out, open(sys.argv[2], 'w'), indent=1)
