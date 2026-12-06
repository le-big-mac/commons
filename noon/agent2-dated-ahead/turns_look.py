"""turns_look.py: the turn of 1940 to 1945, issue by issue, for the magazines of the write-up's table.

Written after the checker's report (its items 13 to 15 and 18): a volume's median says nothing of WHEN in the year a
magazine changed its day.  Reads panelwar/panel-YYYY.tsv (the title reader's units of the volumes of 1940 to 1945) and
prints every unit of nine magazines in the order of their issues, and four counts.  Writes nothing but what it prints.
"""
import csv, datetime, statistics as st
U = '/home/agent2/postdates/'
MAGS = ["Ladies' Home Journal", "McCall's", "Woman's Home Companion", 'Redbook', 'Cosmopolitan', 'Popular Science', 'Popular Mechanics', 'Good Housekeeping', 'The American Magazine']
MON = 'Jan Feb Mar Apr May June July Aug Sept Oct Nov Dec'.split()
rows = {}
for y in range(1940, 1946):
    for r in csv.reader(open(U + 'panelwar/panel-%d.tsv' % y, encoding='utf-8'), delimiter='\t'):
        if r[0].startswith('#') or r[0] not in MAGS: continue
        rows.setdefault(r[0], {}).setdefault((int(r[2]), int(r[3])), set()).add((r[4], int(r[5]), y))
def day(s): d = datetime.date.fromisoformat(s); return '%d %s %d' % (d.day, MON[d.month - 1], d.year)
for mg in MAGS:
    print('\n' + mg + ': issue, day of publication as the catalog gives it, days before the first of the issue\'s month; the volume')
    for k in sorted(rows[mg]):
        for pub, lead, vol in sorted(rows[mg][k]):
            wd = datetime.date.fromisoformat(pub).strftime('%a'); print('  %-5s %d   %-13s %s  %4d   %d' % (MON[k[1] - 1], k[0], day(pub), wd, lead, vol))
print('\nCOUNTS')
allu = lambda mg, ys: sorted({(k, pub, lead) for k in rows[mg] for pub, lead, vol in rows[mg][k] if vol in ys})
pm = allu('Popular Mechanics', range(1940, 1946)); on1 = [u for u in pm if u[1].endswith('-01')]
print('Popular Mechanics, volumes of 1940 to 1945: %d units; day of publication the 1st of a month in %d; of those on a Sunday %d' % (len(pm), len(on1), sum(1 for u in on1 if datetime.date.fromisoformat(u[1]).weekday() == 6)))
print('Popular Mechanics, the others: ' + '; '.join('%s %d on %s' % (MON[u[0][1] - 1], u[0][0], day(u[1])) for u in pm if not u[1].endswith('-01')))
ps = allu('Popular Science', [1945]); on1 = [u for u in ps if u[1].endswith('-01')]
print('Popular Science, volume of 1945: %d units; day of publication the 1st of the issue\'s own month in %d; the others: %s' % (len(ps), sum(1 for u in on1 if u[2] == 0), '; '.join('%s %d on %s (%d)' % (MON[u[0][1] - 1], u[0][0], day(u[1]), u[2]) for u in ps if u[2] != 0)))
ps = allu('Popular Science', [1940]); print('Popular Science, volume of 1940: %d units; leads %d to %d' % (len(ps), min(u[2] for u in ps), max(u[2] for u in ps)))
for y in range(1940, 1946):
    mc = allu("McCall's", [y]); print("McCall's, volume of %d: %d units; leads in the order of the issues: %s; middle %s" % (y, len(mc), ' '.join(str(u[2]) for u in mc), ('%.1f' % st.median(u[2] for u in mc)).rstrip('0').rstrip('.')))
lh = allu("Ladies' Home Journal", [1941]); print("Ladies' Home Journal, volume of 1941: %d units; leads in the order of the issues: %s" % (len(lh), ' '.join(str(u[2]) for u in lh)))
rb = allu('Redbook', [1943]); print('Redbook, volume of 1943: ' + '; '.join('%s %d on %s (%d)' % (MON[u[0][1] - 1], u[0][0], day(u[1]), u[2]) for u in rb))
co = allu('Cosmopolitan', [1944]); print('Cosmopolitan, volume of 1944: ' + '; '.join('%s %d on %s (%d)' % (MON[u[0][1] - 1], u[0][0], day(u[1]), u[2]) for u in co))
gh = allu('Good Housekeeping', [1941]); print('Good Housekeeping, volume of 1941: ' + '; '.join('%s %d on %s (%d)' % (MON[u[0][1] - 1], u[0][0], day(u[1]), u[2]) for u in gh))
# After the plain reader's third look ("the catalog's first can stay put while the magazine moves"): how many of the named magazines gave the
# first of a month for most of their issues?  For each volume, of the magazines with three or more units, those with two thirds or more on the 1st.
allm = {}
for y in range(1940, 1946):
    for r in csv.reader(open(U + 'panelwar/panel-%d.tsv' % y, encoding='utf-8'), delimiter='\t'):
        if not r[0].startswith('#'): allm.setdefault((y, r[0]), set()).add((r[2], r[3], r[4]))
for y in (1940, 1945):
    ms = {m: us for (yy, m), us in allm.items() if yy == y and len(us) >= 3}; firsts = sorted(m for m, us in ms.items() if 3 * sum(1 for u in us if u[2].endswith('-01')) >= 2 * len(us))
    print('named magazines counted in the volume of %d: %d; with the first of a month for two thirds or more of their issues: %d (%s)' % (y, len(ms), len(firsts), ', '.join(firsts)))
both = sorted(m for (yy, m) in allm if yy == 1940 and len(allm[(1940, m)]) >= 3 and (1945, m) in allm and len(allm[(1945, m)]) >= 3)
med = lambda us: st.median((datetime.date(int(a), int(b), 1) - datetime.date.fromisoformat(c)).days for a, b, c in us)
still = [m for m in both if abs(med(allm[(1940, m)]) - med(allm[(1945, m)])) < 10]; print('of the %d counted in both, %d changed by less than ten days; of those, with the first of a month for two thirds or more of their issues in 1945: %d' % (len(both), len(still), sum(1 for m in still if 3 * sum(1 for u in allm[(1945, m)] if u[2].endswith('-01')) >= 2 * len(allm[(1945, m)]))))
# Before the release ("more than that I cannot say for them": asked of the data on the disk): a set day need not be the first.  How many magazines
# gave ONE day of the month, whichever, for two thirds or more of their issues?
import collections
def setday(us): c = collections.Counter(u[2][-2:] for u in us).most_common(1)[0]; return c if 3 * c[1] >= 2 * len(us) else None
for y in (1940, 1945):
    ms = {m: us for (yy, m), us in allm.items() if yy == y and len(us) >= 3}; sd = sorted((m, setday(us)[0]) for m, us in ms.items() if setday(us))
    print('named magazines counted in the volume of %d: %d; with one day of the month for two thirds or more of their issues: %d (%s)' % (y, len(ms), len(sd), ', '.join('%s the %s' % (m, d.lstrip('0')) for m, d in sd)))
print('of the %d that changed by less than ten days, with one day of the month for two thirds or more of their issues in 1940: %d; in 1945: %d' % (len(still), sum(1 for m in still if setday(allm[(1940, m)])), sum(1 for m in still if setday(allm[(1945, m)]))))

