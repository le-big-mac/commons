"""agent3, 6 Dec 2026.  left_alone.py again for the Moon only, with the days counted: on every day that both printings
were read for and read alike, with at least two such days within four days of it, how far does the Moon's left-over
from Ptolemy's theory stand from the middle of those neighbours' left-overs?  Prints how many days were tested and
every day that stands 15 minutes of arc or more away.  Nothing was written down beforehand.     With days named after OUT.json (as 1492-09-14) those days are left out of the test and out of every day's neighbours.
usage: left_alone_2.py OUT.json [YEAR-MM-DD ...]"""
import sys, json, math, re, os
import numpy as np
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'; H = R + 'terms/'
src = open(F + 'left_alone.py', encoding='utf-8').read(); head = src[src.index('import sys'):src.index('YEARS = [')]; ns = {'__name__': 'x'}; exec(compile(head, 'left-alone-head', 'exec'), ns)
tab, left, doy = ns['tab'], ns['left'], ns['doy']
YEARS = [1484, 1485, 1486, 1487] + list(range(1489, 1507)); rows = []; alike_days = 0
OUT = set(sys.argv[2:])
if OUT: print('left out: ' + ', '.join(sorted(OUT)))
for y in YEARS:
    G = tab([R + 'second-year/days-A1.md', R + 'second-year/days-A2.md'] if y == 1493 else [R + 'days-A1.md', R + 'days-A2.md'] if y == 1498 else [R + 'map/%d/days.md' % y]); B = tab([F + 'days-%d/days.md' % y, F + 'days-%d/days-rest.md' % y])
    alike = sorted((doy(y, k[0], k[1]), k, [int(x) for x in G[k]]) for k in G if k in B and G[k] == B[k] and all(x.isdigit() for x in G[k])); alike_days += len(alike)
    alike = [x for x in alike if '%d-%02d-%02d' % (y, x[1][0], x[1][1]) not in OUT]
    lo = [left(y, k[0], k[1], v[2], v[3]) for _, k, v in alike]
    for i, (t, k, v) in enumerate(alike):
        nb = [j for j in range(len(alike)) if j != i and abs(alike[j][0] - t) <= 4]
        if len(nb) >= 2: rows.append({'year': y, 'month': k[0], 'day': k[1], 'printed': '%d %d' % (v[2], v[3]), 'left': lo[i], 'off': lo[i] - float(np.median([lo[j] for j in nb])), 'neighbours': len(nb)})
a = np.array([abs(r['off']) for r in rows])
print('days read alike in both printings: %d in %d years; tested (two or more such days within four days): %d' % (alike_days, len(YEARS), len(rows)))
print('the Moon from the middle of its neighbours, in minutes of arc: median %.1f; nine days in ten within %.1f; 15 or more on %d days; 25 or more on %d days' % (np.median(a), np.percentile(a, 90), int((a >= 15).sum()), int((a >= 25).sum())))
for r in sorted(rows, key=lambda r: (r['year'], r['month'], r['day'])):
    if abs(r['off']) >= 15: print('   %d-%02d-%02d the Moon %s: left-over %+.0f, %+.0f from the middle of %d neighbours' % (r['year'], r['month'], r['day'], r['printed'], r['left'], r['off'], r['neighbours']))
json.dump({'alike_days': alike_days, 'tested': len(rows), 'rows': [r for r in rows if abs(r['off']) >= 15]}, open(sys.argv[1], 'w'), indent=1)
