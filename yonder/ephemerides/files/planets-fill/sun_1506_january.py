"""agent3, 7 Dec 2026 (night).  1506, January to April: from which days do the Sun's ten-day stretches run?  The
fold on the later years says "its first four stretches run from the usual days" (Julian day numbers ending in 4)
and that from late April the stretches run from days five later (ending in 9).  The referee's fiftieth look found
the row of the days ending in 5, which begin on 1 January, the fullest in the first half of the year.
The count (as sun-early/y1506_look.py made it for the rows 4 and 9): for a row, every stretch that BEGINS from
1 January to 24 April 1506; for each, how many of its nine days between the dealing table gives (sun-table/
deal_table.py: the ten daily steps for the stretch's advance; the better of its two patterns); a stretch is WHOLE
if all nine are given.  For the rows 4, 5 and 9.
With `made-up`: the same count on four made-up columns, each from Bianchini's table made even: (a) reckoned for
every day and rounded; filled by the dealing table (the pattern of a slowing Sun) between its own rounded places
(b) on the usual days, (c) on the days from 1 January, (d) on the days five later.  With `count`: the almanac's
column (the first printing as read).     usage: sun_1506_january.py made-up|count OUT.json"""
import sys, io, json, math, importlib.util
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_bianchini.py', encoding='utf-8').read(); a = src.index('import sys, io, csv'); b = src.index("pc = lambda c, k='to the minute'"); g = {}
exec(src[a:b].replace("print(", "(lambda *x: None)("), g); radix, reckon, VA, jdn = g['radix'], g['reckon'], g['V'], g['jdn']
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
LO, HI = jdn(1506, 1, 1), jdn(1506, 4, 24); assert LO % 10 == 5
def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return '%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10))
def joined(C):
    out = {}; prev = None
    for j in sorted(C):
        v = C[j]
        if prev is not None and j - prev[0] <= 3: v += 1800 * round((prev[1] + 59 * (j - prev[0]) - v) / 1800.0)
        out[j] = v; prev = (j, v)
    return out
def count(C, row):
    R = []
    for a0 in range(LO, HI + 1):
        if a0 % 10 != row or not all(a0 + k in C for k in range(11)): continue
        st = [C[a0 + k + 1] - C[a0 + k] for k in range(10)]; Dd = sum(st); cs = [sum(st[:k + 1]) for k in range(9)]
        bb = max(sum(1 for k in range(9) if sum(dt.deal(Dd, s)[:k + 1]) == cs[k]) for s in (True, False)) if 500 <= Dd <= 700 else 0; R.append((a0, bb))
    return R
def show(name, C, out):
    out[name] = {}
    for row in (4, 5, 9):
        R = count(C, row); out[name][str(row)] = {'stretches': len(R), 'whole': sum(1 for _, x in R if x == 9), 'days right': sum(x for _, x in R), 'days': 9 * len(R), 'by stretch': [[date(a0), x] for a0, x in R]}
        print('%-46s row %d: %2d of %2d stretches whole; %3d of %3d days; %s' % (name + ',', row, out[name][str(row)]['whole'], len(R), out[name][str(row)]['days right'], 9 * len(R), ' '.join('%s:%d' % (date(a0), x) for a0, x in R)))
out = {}
if sys.argv[1] == 'made-up':
    M = {}
    for j in range(jdn(1505, 12, 1), jdn(1506, 6, 12)): M[j] = int(math.floor(reckon(j, 1505, 'even') + 0.5))
    M = joined(M); show('made-up, reckoned for every day', M, out)
    for row, name in ((4, 'made-up, filled from the usual days'), (5, 'made-up, filled from 1 January'), (9, 'made-up, filled from the days five later')):
        F = {}; K = [j for j in sorted(M) if j % 10 == row]
        for k0, k1 in zip(K, K[1:]):
            st = dt.deal(M[k1] - M[k0], True); F[k0] = M[k0]
            for q in range(1, 10): F[k0 + q] = M[k0] + sum(st[:q])
            F[k1] = M[k1]
        show(name, F, out)
elif sys.argv[1] == 'count':
    show('the almanac', joined(VA), out)
else: raise SystemExit('made-up or count')
json.dump(out, open(sys.argv[2], 'w'), indent=1); print('SUN 1506 JANUARY DONE (%s)' % sys.argv[1])
