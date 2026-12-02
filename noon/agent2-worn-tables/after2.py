"""after2.py TONES.csv TABLES.csv SETFILE -- more looks AFTER the scoring (none of it on the first sheet).
(3) The shape of the fall: for every long table of logarithms, least squares of L on one of three curves of the leaf's number N (in units of its
    leading digit, 1 to 10.8), with a level for each side: 1/N (use, by Benford's law), log N, and N itself (a straight fall through the leaves).
    Which leaves the least unexplained, copy by copy; and over all copies together (each copy's L less its sides' levels under the fit).
(4) The leaves just before the table: the four fetched leaves nearest before the table, each less its side's level at the table's head (L1 as
    fitted in analysis.py), set against the grade."""
import csv, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/wear')
import analysis as A
tones, tables, setf = sys.argv[1:4]; only = set(open(setf).read().split())
T = {r['identifier']: r for r in csv.DictReader(open(tables)) if r['found'] == 'table'}
by = {}
for r in csv.DictReader(open(tones)):
    if r['identifier'] in only: by.setdefault(r['identifier'], []).append(r)
F = {'1/N': lambda n: 1 / n, 'log N': np.log10, 'N': lambda n: n}
wins = {k: 0 for k in F}; winsg = {k: 0 for k in F}; rss_all = {k: 0.0 for k in F}; tot = 0.0; near = []
for it, rows in by.items():
    t = T.get(it)
    if not t or t['kind'] != 'log' or int(t['hits']) < 24: continue
    tb = [r for r in rows if r['role'] == 'table']
    if len(tb) < 12: continue
    n = np.array([float(r['argument']) / 100000 for r in tb]); L = np.array([float(r['L']) for r in tb]); par = np.array([int(r['leaf']) % 2 for r in tb])
    if n.max() / n.min() < 4: continue                                   # a table found only in part says little of the shape
    rs = {}
    for k, f in F.items():
        x = f(n); b = A.slope(x, L, par); res = 0.0
        for g in set(par.tolist()):
            s = par == g; res += (((L[s] - L[s].mean()) - b * (x[s] - x[s].mean())) ** 2).sum()
        rs[k] = res
    best = min(rs, key=rs.get); wins[best] += 1; lev, eff = A.levels(100000 / (n * 100000), L, par)
    grade = eff[4] - eff[0] if not (math.isnan(eff[4]) or math.isnan(eff[0])) else float('nan')
    if not math.isnan(grade) and grade >= 1.0:
        winsg[best] += 1
        for k in F: rss_all[k] += rs[k]
        bf = sorted((r for r in rows if r['role'] == 'before' and int(r['leaf']) % 2 in lev), key=lambda r: -int(r['leaf']))[:4]
        if len(bf) >= 3: near.append((it, float(np.mean([float(r['L']) - lev[int(r['leaf']) % 2] for r in bf])), grade, int(t['first'])))
print('(3) which curve leaves the least unexplained: over all long tables with a span of four or more:', wins)
print('    over those with a grade of 1 or more:', winsg, '; their unexplained sums of squares together:', {k: round(v) for k, v in rss_all.items()})
print('(4) the four leaves nearest before the table, less the head, over %d copies with a grade of 1 or more:' % len(near))
ink = 0.53
r = sorted((b - ink) / g for _, b, g, _ in near)
print('    (nearest-before less head, less %.2f for ink) / grade: median %.2f; quartiles %.2f and %.2f; at or above 0.5 in %d of %d; at or below nought in %d' % (ink, np.median(r), np.percentile(r, 25), np.percentile(r, 75), sum(v >= 0.5 for v in r), len(r), sum(v <= 0 for v in r)))
for it, b, g, f in sorted(near, key=lambda q: -q[2])[:40]: print('    %-30s first %3d  grade %+5.2f  nearest-before less head %+5.2f' % (it[:30], f, g, b))
