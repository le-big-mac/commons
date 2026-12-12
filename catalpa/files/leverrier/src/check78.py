# check78.py: my reading of Le Verrier's table of no. 78 (data/lv78.tsv) held to what the memoir itself prints.
# (1) No. 79 (page 142) sums the equations, each times its number of observations, over four spans of years, and prints
#     the four sums: every column of my reading must give them again.
# (2) In each equation the coefficient of d(n) is that of d(epsilon) times the years from 1800.0: so B/A dates the row.
import csv, os, datetime
H = os.path.expanduser
rows = [r for r in csv.DictReader((l for l in open(H('~/leverrier/data/lv78.tsv')) if not l.startswith('#')), delimiter='\t')]
for r in rows:
    for k in ('page', 'span', 'year', 'month', 'day', 'nobs'): r[k] = int(r[k])
    for k in 'ABCDK': r[k] = float(r[k])
    d = datetime.date(r['year'], r['month'], r['day']); y0 = datetime.date(r['year'], 1, 1); y1 = datetime.date(r['year'] + 1, 1, 1)
    r['t'] = r['year'] + (d - y0).days / (y1 - y0).days
print(f'{len(rows)} rows: {sum(1 for r in rows if r["span"] == 0)} of early sightings ({sum(r["nobs"] for r in rows if r["span"] == 0)} observations), {sum(1 for r in rows if r["span"] > 0)} modern ({sum(r["nobs"] for r in rows if r["span"] > 0)} observations)')
PRINTED = {1: (65, 70.964, -778.49, -88.428, -95.012, -1661.2), 2: (66, 74.350, 448.59, 76.171, -112.588, -2313.4),
           3: (63, 64.889, 1386.42, 118.545, 22.212, -1709.1), 4: (66, 62.167, 2484.39, 6.747, 125.161, 4006.7)}
print('\n(1) the four sums of no. 79: mine less printed (number of observations; A; B; C; D; K)')
for s, P in PRINTED.items():
    rs = [r for r in rows if r['span'] == s]
    mine = [sum(r['nobs'] for r in rs)] + [sum(r['nobs'] * r[k] for r in rs) for k in 'ABCDK']
    print(f'  span {s} ({rs[0]["year"]} to {rs[-1]["year"]}, {len(rs)} rows): mine ' + ' '.join(f'{x:.3f}' for x in mine) + ' | less printed: ' + ' '.join(f'{a - b:+.3f}' for a, b in zip(mine, P)))
print('\n(2) the date by B/A less the date as read (years); rows off by more than 0.03:')
worst = 0
for r in rows:
    d = 1800.0 + r['B'] / r['A'] - r['t']; worst = max(worst, abs(d)); tol = 0.006 / abs(r['A']) + 0.0006 * abs(r['B'] / r['A']) + 0.02
    if abs(d) > 0.03: print(f'  {r["year"]}-{r["month"]:02d}-{r["day"]:02d} (page {r["page"]}, {r["nobs"]} obs): A {r["A"]}, B {r["B"]}: B/A gives {1800 + r["B"] / r["A"]:.3f}, the date is {r["t"]:.3f}: {d:+.3f}')
print(f'  largest difference: {worst:.3f} year')

# (3) No. 79, page 143: with his solved corrections (d-epsilon +39.587, d-n -3.2908, d-e +28.971, e d-varpi +12.083 seconds) the
#     mean excess of computed over observed longitude, in 26 groups of years, with the number of observations in each.
SOL = dict(A=39.587, B=-3.2908, C=28.971, D=12.083)
GROUPS = [(10, 20.5), (9, 10.8), (10, 2.0), (11, -8.1), (10, -7.8), (9, -10.5), (6, -10.1), (12, -6.7), (11, -3.4), (10, -0.4), (11, 3.1), (11, 3.8), (11, 4.4),
          (11, 4.5), (9, 6.0), (12, 3.8), (9, 1.7), (11, -7.6), (11, -7.3), (9, -4.5), (10, -4.7), (11, -2.1), (10, 0.7), (9, 1.5), (9, 3.1), (8, 6.5)]
LABELS = ['1781-1782', '1783-1784', '1785-1788', '1789-1790', '1791-1792', '1793-1794', '1795-1796', '1797-1801', '1802-1804', '1804-1806', '1807-1808', '1808-1810', '1811-1813',
          '1813-1815', '1816-1817', '1818-1820', '1821-1823', '1824-1827', '1828-1830', '1835-1835', '1835-1836', '1837-1838', '1839-1840', '1841-1842', '1842-1844', '1844-1845']
mod = [r for r in rows if r['span'] > 0]
for r in mod: r['res'] = sum(SOL[k] * r[k] for k in 'ABCD') + r['K']
print(f'\n(3) the 26 group means of page 143 (computed less observed, his corrected elements): printed numbers of observations sum to {sum(g[0] for g in GROUPS)}')
# the groups part the 260 observations in order; a row of several observations may fall across two groups (one does: April 1808)
left = [[r, r['nobs']] for r in mod]; j = 0; worst3 = 0
for lab, (n, m) in zip(LABELS, GROUPS):
    got = []; need = n
    while need > 0:
        take = min(need, left[j][1]); got.append((left[j][0], take)); left[j][1] -= take; need -= take
        if left[j][1] == 0: j += 1
    mean = sum(w * r['res'] for r, w in got) / n; d = mean - m; worst3 = max(worst3, abs(d))
    split = [f'{r["year"]}-{r["month"]:02d} ({w} of {r["nobs"]})' for r, w in got if w != r['nobs']]
    print(f'  {lab}: {n:2d} obs, printed {m:+6.1f} | my rows {got[0][0]["year"]}-{got[0][0]["month"]:02d} to {got[-1][0]["year"]}-{got[-1][0]["month"]:02d}: {mean:+7.2f} | mine less printed {d:+.2f}' + ('   <--' if abs(d) > 0.15 else '') + (('   split: ' + ', '.join(split)) if split else ''))
print(f'  rows used: {j} of {len(mod)}; largest difference {worst3:.2f}')
