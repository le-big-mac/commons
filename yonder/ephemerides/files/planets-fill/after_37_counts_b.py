"""agent3, 7 Dec 2026.  The bends of Mercury's column by the part of the round, counted the way the sealed program
mercury_kinks.py counts them (its own text for the readings, the second differences and the rounds): each day once,
between one round's start and the next, a round's first and last row left out.  after_37_counts.py, part (c), took
a day once for every round it falls in (a round that runs across a new year stands in two years' lists, and its two
starts may differ by a day), and so its ratios stand a little off those of the sealed count; its rows by year,
parts (a) and (b), are not touched by this.
For the tables' own days (no shift): in each part of the round (days 3 to 41, where the table goes by threes; days
42 to 75, by twos; days 76 to 114, by threes) the plain size (mean) of the second difference on all days, the share
of row days, and the plain size on row days over that on other days; and the same over all parts.
usage: after_37_counts_b.py OUT.json"""
import sys, io, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_kinks.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, statistics, contextlib, importlib.util'); b = src.index("for s in range(-3, 4):"); g = {}
import contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src[a:b], g)
D2, starts, GRID = g['D2'], g['starts'], g['GRID']; part_of = lambda k: 'days 3 to 41' if k < 42 else 'days 42 to 75' if k < 76 else 'days 76 to 114'
rows = {}; inside = {}; twice = 0
for x, y in zip(starts, starts[1:]):
    for k in range(GRID[1], GRID[-1]):
        j = x + k
        if j in inside: twice += 1
        inside[j] = part_of(k)
        if k in GRID[1:-1]: rows[j] = part_of(k)
out = {'rounds': len(starts), 'days_that_fall_in_two_rounds': twice, 'parts': {}}; allon, alloff = [], []
for p in ('days 3 to 41', 'days 42 to 75', 'days 76 to 114'):
    on = [abs(D2[j]) for j in rows if rows[j] == p and j in D2]; off = [abs(D2[j]) for j in inside if inside[j] == p and j not in rows and j in D2]; allon += on; alloff += off
    out['parts'][p] = {'row_days': len(on), 'other_days': len(off), 'plain_size': round(statistics.mean(on + off), 2), 'share_of_row_days': round(len(on) / float(len(on) + len(off)), 3), 'row_days_over_other_days': round(statistics.mean(on) / statistics.mean(off), 3)}
    print('%s: %d row days and %d other days; the bend has plain size %.2f minutes; %.2f of the days are row days; row days over other days %.3f' % (p, len(on), len(off), statistics.mean(on + off), len(on) / float(len(on) + len(off)), statistics.mean(on) / statistics.mean(off)))
out['all'] = {'row_days': len(allon), 'other_days': len(alloff), 'row_days_over_other_days': round(statistics.mean(allon) / statistics.mean(alloff), 3)}
print('all parts: %d row days and %d other days; row days over other days %.3f (the sealed count: %.3f); %d days fall in two rounds and are taken with the later' % (len(allon), len(alloff), statistics.mean(allon) / statistics.mean(alloff), json.load(open(D + 'mercury-kinks.json'))['by_shift']['0']['ratio_of_means'], twice))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('AFTER 37 COUNTS B DONE')
