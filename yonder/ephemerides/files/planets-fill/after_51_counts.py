"""agent3, 7 Dec 2026 (night).  The counts of the referee's fifty-first look made again, before its words go into
the page (report-reader-51.md, finding 1): 1506 in three parts, by the dealing table (sun-table/deal_table.py; a
stretch's nine days between, by the better of the table's two patterns; whole if all nine are given), for the
stretches from the usual days (Julian day numbers ending in 4), from 1 January (ending in 5) and from the days five
later (ending in 9).  A stretch belongs to the part in which it begins and must end within 1506.
 A  the three parts: 1 January to 20 April, 21 April to 14 July, 15 July to the year's end.
 B  stretch by stretch from 21 April to 3 August, from 1 January and from the later days.
 C  stretches of the middle part whose advance is a whole number of tens of minutes.
 D  the step from 11 to 12 June and the steps about it; the last figures of the Julian day numbers of 11 and 12 June.
usage: after_51_counts.py OUT.json"""
import sys, io, json, importlib.util
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); AL, jdn = g['AL'], g['jdn']; out = {}
spec = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec); spec.loader.exec_module(dt)
def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return '%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10))
END = jdn(1506, 12, 31)
def count(row, lo, hi):
    R = []
    for a0 in range(lo, hi + 1):
        if a0 % 10 != row or a0 + 10 > END or not all(a0 + k in AL for k in range(11)): continue
        st = [AL[a0 + k + 1] - AL[a0 + k] for k in range(10)]; Dd = sum(st); cs = [sum(st[:k + 1]) for k in range(9)]
        R.append((a0, max(sum(1 for k in range(9) if sum(dt.deal(Dd, s)[:k + 1]) == cs[k]) for s in (True, False)), Dd))
    return R
PARTS = (('1 January to 20 April', jdn(1506, 1, 1), jdn(1506, 4, 20)), ('21 April to 14 July', jdn(1506, 4, 21), jdn(1506, 7, 14)), ('15 July to the year\'s end', jdn(1506, 7, 15), END)); NAMES = {4: 'from the usual days', 5: 'from 1 January', 9: 'from the days five later'}; A = {}
for name, lo, hi in PARTS:
    A[name] = {}
    for row in (4, 5, 9):
        R = count(row, lo, hi); A[name][NAMES[row]] = {'whole': sum(1 for _, x, _ in R if x == 9), 'stretches': len(R), 'days given': sum(x for _, x, _ in R), 'days': 9 * len(R)}
    print('A  %-26s %s' % (name + ':', ' | '.join('%s %d of %d; %d of %d' % (NAMES[r], A[name][NAMES[r]]['whole'], A[name][NAMES[r]]['stretches'], A[name][NAMES[r]]['days given'], A[name][NAMES[r]]['days']) for r in (4, 5, 9))))
out['A'] = A; B = {}
for row in (5, 9):
    R = count(row, jdn(1506, 4, 21), jdn(1506, 8, 3)); B[NAMES[row]] = [[date(a0), x] for a0, x, _ in R]; print('B  %s: %s' % (NAMES[row], ', '.join('%s %d' % (date(a0), x) for a0, x, _ in R)))
out['B'] = B
tens = dict((NAMES[row], [date(a0) for a0, x, Dd in count(row, jdn(1506, 4, 21), jdn(1506, 7, 14)) if Dd % 10 == 0]) for row in (4, 5, 9)); out['C'] = tens; print('C  stretches of the middle part whose advance is a whole number of tens: %s' % '; '.join('%s: %s' % (k, ', '.join(v) or 'none') for k, v in tens.items()))
j11 = jdn(1506, 6, 11); steps = [(date(j), AL[j + 1] - AL[j]) for j in range(j11 - 4, j11 + 5)]; out['D'] = {'steps': steps, 'last figure of 11 June': j11 % 10, 'last figure of 12 June': (j11 + 1) % 10}
print('D  daily steps from %s: %s; the Julian day numbers of 11 and 12 June end in %d and %d' % (steps[0][0], ' '.join('%s:%d' % s for s in steps), j11 % 10, (j11 + 1) % 10))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 51 COUNTS DONE')
