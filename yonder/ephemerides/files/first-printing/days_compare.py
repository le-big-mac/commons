"""agent3, 6 Dec 2026.  Are Ratdolt's daily places the first printing's?  For 1486 (Ratdolt's Venice printing of
1484, read in ../map/1486/days.md) and 1498 (his Augsburg printing of 1488, read whole in ../days-A1.md and
../days-A2.md) each day read from Regiomontanus's own printing (days-YEAR/days.md: the days which the year's
aspects need) is set beside the Ratdolt reading: the Sun's degrees and minutes, the Moon's degrees and minutes.
A cell is THE SAME when both readings have the same number.  A day that the brief asked for and the reading of
the first printing has not, or a cell with a `?`, counts as not the same.  Prints every cell that is not the
same.     usage: days_compare.py OUT.json"""
import sys, json, os, re
R = '/home/agent3/regio-year/'; SRC = {'1486': ([R + 'map/1486/days.md'], R + 'first-printing/days-1486/'), '1498': ([R + 'days-A1.md', R + 'days-A2.md'], R + 'first-printing/days-1498/')}
NAMES = ['Sun degrees', 'Sun minutes', 'Moon degrees', 'Moon minutes']
def tab(paths):
    out = {}
    for p in paths:
        for ln in open(p, encoding='utf-8').read().splitlines():
            if not ln.startswith('day |'): continue
            f = [x.strip() for x in ln.split('|')]
            if len(f) >= 7 and f[1].isdigit() and f[2].isdigit(): out.setdefault((int(f[1]), int(f[2])), f[3:7])
    return out
def wanted(brief):
    w = []
    for ln in open(brief, encoding='utf-8').read().splitlines():
        m = re.match(r'- (\d\d) \([A-Z][a-z]+\): days (.*)$', ln)
        if m: w += [(int(m.group(1)), int(d)) for d in m.group(2).split(',')]
    return w
res = {}
for y, (rat, folder) in SRC.items():
    if not os.path.exists(folder + 'days.md'): print('%s: the first printing\'s days are not read yet' % y); continue
    A, B = tab(rat), tab([folder + 'days.md']); W = wanted(folder + 'brief-days.md'); assert W and all(k in A for k in W), 'a wanted day is not in the Ratdolt reading'
    cells = same = 0; rows = []; lacking = [k for k in W if k not in B]; unasked = [k for k in B if k not in set(W)]
    for k in W:
        for i in range(4):
            cells += 1; a = A[k][i]; b = B[k][i] if k in B else 'not read'
            if a == b and a.isdigit(): same += 1
            else: rows.append({'month': k[0], 'day': k[1], 'cell': NAMES[i], 'ratdolt': a, 'first_printing': b})
    moon = sum(1 for r in rows if r['cell'].startswith('Moon')); res[y] = {'days_wanted': len(W), 'days_read': len(W) - len(lacking), 'cells': cells, 'same': same, 'in_100': 100.0 * same / cells, 'not_same': rows, 'days_lacking': lacking, 'days_not_asked_for': unasked}
    print('%s: days wanted %d, read from the first printing %d; cells %d; THE SAME: %d (%.1f in 100); not the same: %d (%d in the Moon\'s two columns, %d in the Sun\'s)' % (y, len(W), len(W) - len(lacking), cells, same, 100.0 * same / cells, len(rows), moon, len(rows) - moon))
    for r in rows: print('    %02d-%02d %s: Ratdolt %s | the first printing %s' % (r['month'], r['day'], r['cell'], r['ratdolt'], r['first_printing']))
    if unasked: print('    days in the reading that the brief did not ask for (left out): %d' % len(unasked))
json.dump(res, open(sys.argv[1], 'w'), indent=1); print('wrote %s' % sys.argv[1])
