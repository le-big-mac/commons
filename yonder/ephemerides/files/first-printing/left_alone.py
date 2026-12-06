"""agent3, 6 Dec 2026.  A test the referee named: misprints of the first printing that NOBODY mended.  On the days
that both printings were read for (the aspects' days of twenty-two years), where the two readings give the same
four numbers, is there a single cell that breaks the run of its column?  Such a cell is a fault that the hand left
alone and Ratdolt printed as it stood.

THE MOON: its left-over from Ptolemy's theory (the head of ../terms/turns_more.py, as which_right.py takes it)
against the middle left-over of the days within four days of it on which the two readings are alike; a cell is
NAMED when it stands 25 minutes of arc or more from that middle and at least two such neighbours stand within 12 of
it (so that a whole shifted stretch is not named day by day).  THE SUN: its place against the straight line through
the nearest alike day before and after (both within three days); NAMED at 6 minutes of arc or more.
usage: left_alone.py OUT.json"""
import sys, json, math, re, os
import numpy as np
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'; H = R + 'terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
elements, jdn, eq, wrap = ns['elements'], ns['jdn'], ns['eq'], ns['wrap']
def num(x): return str(int(x)) if re.fullmatch(r'\d+', x) else x
def tab(paths):
    out = {}
    for p in paths:
        if not os.path.exists(p): continue
        for ln in open(p, encoding='utf-8').read().splitlines():
            if not ln.startswith('day |'): continue
            f = [x.strip() for x in ln.split('|')]
            if len(f) >= 7 and f[1].isdigit() and f[2].isdigit(): out.setdefault((int(f[1]), int(f[2])), [num(x) for x in f[3:7]])
    return out
def left(y, m, d, deg, mi):
    jd = jdn(y, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    return 60.0 * wrap(min((30.0 * s + deg + mi / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))) - th)
def doy(y, m, d): return int(jdn(y, m, d) - jdn(y, 1, 1))
YEARS = [1484, 1485, 1486, 1487] + list(range(1489, 1507)); named = []; cells = 0
for y in YEARS:
    G = tab([R + 'second-year/days-A1.md', R + 'second-year/days-A2.md'] if y == 1493 else [R + 'days-A1.md', R + 'days-A2.md'] if y == 1498 else [R + 'map/%d/days.md' % y]); B = tab([F + 'days-%d/days.md' % y, F + 'days-%d/days-rest.md' % y])
    alike = sorted((doy(y, k[0], k[1]), k, [int(x) for x in G[k]]) for k in G if k in B and G[k] == B[k] and all(x.isdigit() for x in G[k])); cells += 4 * len(alike)
    lo = [left(y, k[0], k[1], v[2], v[3]) for _, k, v in alike]
    for i, (t, k, v) in enumerate(alike):
        nb = [j for j in range(len(alike)) if j != i and abs(alike[j][0] - t) <= 4]
        if len(nb) >= 2:
            ref = float(np.median([lo[j] for j in nb])); dv = lo[i] - ref; calm = sum(1 for j in nb if abs(lo[j] - ref) <= 12)
            if abs(dv) >= 25 and calm >= 2: named.append({'year': y, 'month': k[0], 'day': k[1], 'body': 'Moon', 'printed': '%d %d' % (v[2], v[3]), 'off': dv, 'neighbours': len(nb)})
        b4 = [j for j in range(i) if 0 < t - alike[j][0] <= 3]; af = [j for j in range(i + 1, len(alike)) if 0 < alike[j][0] - t <= 3]
        if b4 and af:
            jb, ja = b4[-1], af[0]; sv = lambda j: alike[j][2][0] * 60.0 + alike[j][2][1]; n = alike[ja][0] - alike[jb][0]; rate = (((sv(ja) - sv(jb) - 59.0 * n + 900.0) % 1800.0) - 900.0 + 59.0 * n) / n; exp = sv(jb) + (t - alike[jb][0]) * rate; ds = ((v[0] * 60.0 + v[1] - exp + 900.0) % 1800.0) - 900.0
            if abs(ds) >= 6: named.append({'year': y, 'month': k[0], 'day': k[1], 'body': 'Sun', 'printed': '%d %d' % (v[0], v[1]), 'off': ds, 'neighbours': 2})
for r in named: print('%d-%02d-%02d the %s %s: %+.0f minutes of arc from its neighbours' % (r['year'], r['month'], r['day'], r['body'], r['printed'], r['off']))
print('cells alike in the two readings: %d (four a day); named: %d (the Moon %d, the Sun %d)' % (cells, len(named), sum(1 for r in named if r['body'] == 'Moon'), sum(1 for r in named if r['body'] == 'Sun')))
json.dump({'named': named, 'cells_alike': cells, 'years': YEARS}, open(sys.argv[1], 'w'), indent=1)
