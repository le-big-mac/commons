"""panel_table.py -- every counted magazine-year's lead, unrounded, from panel/panel-YEAR.tsv by a plain count of its own (the table at the foot of
score-2.out rounds to whole days): a magazine is counted with three or more units, the same issue with the same date taken once; its lead is
the middle of its units' leads (of two middle ones, the mean)."""
import collections
U = '/home/agent2/postdates/'; Y = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]; T = collections.defaultdict(dict)
for y in Y + [1941, 1942, 1943, 1944]:          # the fourteen years of sheet 2 (panel/) and the four between of sheet 3 (panelwar/)
    seen = collections.defaultdict(list)
    for l in open(U + ('panel/panel-%d.tsv' if y in Y else 'panelwar/panel-%d.tsv') % y, encoding='utf-8'):
        if l[0] == '#' or not l.strip(): continue
        f = l.rstrip('\n').split('\t'); key = (f[2], f[3], f[4])
        if key not in [k for k, v in seen[f[0]]]: seen[f[0]].append((key, int(f[5])))
    for m, us in seen.items():
        if len(us) < 3: continue
        v = sorted(x for k, x in us); h = len(v) // 2; T[m][y] = (v[h] if len(v) % 2 else (v[h - 1] + v[h]) / 2, len(v))
for m in sorted(T): print('%-34s %s' % (m[:34], '  '.join('%d: %g (%d)' % (y, T[m][y][0], T[m][y][1]) for y in sorted(T[m]))))
print('%d magazines; %d magazine-years in the fourteen years of sheet 2, %d in the four years between' % (len(T), sum(1 for m in T for y in T[m] if y in Y), sum(1 for m in T for y in T[m] if y not in Y)))
