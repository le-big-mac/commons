"""agent3, 8 Dec 2026.  THE SUCCESSOR of node_count.py, made when the first sixteen readers were back and before any
count was run on a reading: the first program held the two readers' numbers against each other as they wrote them,
and one reader writes "09" where the other writes "9".  Here a number that is all figures is taken by its value.
Nothing else is changed.  The planted test now has such a pair (test-count-b/).  The first program's account:
(written BEFORE the readings).  The count of the sheet expectations-node.md: for each of the
32 months of the sample two fresh readers read the node's column (read-YYYY/report-first.md, report-second.md;
lines `day | MM | DD | DEGREES | MINUTES`).  A day's value stands only if both readers give the same two numbers
with no `?`; if a reader gives a day twice with different numbers, that reader has not read the day.  Steps,
fours, gaps and places as node_lib_2.py has them.     usage: node_count_b.py OUT.json [FOLDER/]"""
import sys, io, re, json, os
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L
D = sys.argv[2] if len(sys.argv) > 2 else '/home/agent3/regio-year/planets-fill/node/'          # a second argument: another folder with read-YYYY/ (the planted test)


def reading(path, m, ml):
    t = io.open(path, encoding='utf-8').read(); t = t[t.index('## Report'):] if '## Report' in t else t; got = {}
    for l in t.split('\n'):
        f = [x.strip().strip('`').strip() for x in l.strip().strip('`').split('|')]
        if len(f) < 5 or f[0] != 'day' or not f[1].isdigit() or int(f[1]) != m or not f[2].isdigit(): continue
        d = int(f[2]); v = tuple(str(int(x)) if x.isdigit() else x for x in (f[3], f[4]))          # a number by its value: 09 is 9
        if not 1 <= d <= ml: continue
        if d in got and got[d] != v: got[d] = ('?', '?')
        else: got.setdefault(d, v)
    return got


months = []; cells = agree = unread = 0; per = []
for Y, m in L.SAMPLE:
    ml = L.MLEN(Y, m); F = D + 'read-%d/' % Y; a = reading(F + 'report-first.md', m, ml); b = reading(F + 'report-second.md', m, ml); vals = {}; ag = 0
    for d in range(1, ml + 1):
        x, y = a.get(d), b.get(d); cells += 2
        if x is None or y is None: unread += 2; vals[L.jdn(Y, m, d)] = None; continue
        for k in (0, 1): ag += int(x[k] == y[k] and x[k].isdigit())
        ok = x == y and x[0].isdigit() and x[1].isdigit() and int(x[0]) <= 29 and int(x[1]) <= 59
        vals[L.jdn(Y, m, d)] = int(x[0]) * 60 + int(x[1]) if ok else None
    agree += ag; months.append((Y, m, vals)); per.append([Y, m, ml, len(a), len(b), ag, sum(1 for v in vals.values() if v is not None)])
t = L.tally(months); leap = [(Y, m) for Y, m in L.SAMPLE if Y % 4 == 0 and m > 2]; tl = L.tally([x for x in months if (x[0], x[1]) in leap]); t6 = L.tally([x for x in months if not (x[0] % 4 == 0 and x[1] == 2)])
t['cells'] = cells; t['cells on which the two readers agree'] = agree; t['cells of days that a reader did not give'] = unread; t['readers, by month: year, month, days, lines of the first, lines of the second, cells agreed, days that stand'] = per
t['in the leap years\' months after February'] = {'months': leap, 'fours': tl['fours'], 'fours on a day whose place ends in 0 or 5': tl['fours on a day whose place ends in 0 or 5']}
t['gaps of six days outside a leap year\'s February'] = t6['gaps between fours'].get('6', 0)
json.dump(t, open(sys.argv[1], 'w'), indent=1)
print('year month  steps  odd  places of the fours (last figure)   on 0 or 5')
for Y, m, n, o, mine, good in t['by month']: print('%d  %2d     %2d    %d   %-34s %d of %d' % (Y, m, n, o, ' '.join(str(r) for r in mine), good, len(mine)))
print('steps read %d; neither 3 nor 4: %d; fours %d, on a day whose place ends in 0 or 5: %d (%.0f in a hundred); by place %s; months wholly so: %d of %d; gaps %s; missing fours by place %s; leap months after February: %d of %d; gaps of six outside a leap February: %d; not counted (21 to 29 February of a leap year): %d; the readers agree on %d of %d cells (%.1f in a hundred)' % (
    t['steps read'], t['steps neither 3 nor 4'], t['fours'], t['fours on a day whose place ends in 0 or 5'], 100.0 * t['fours on a day whose place ends in 0 or 5'] / max(1, t['fours']), t['fours by the last figure of the place'], t['months in which every four is on such a day'], t['months with a four'], t['gaps between fours'], t['the missing four of a ten-day gap, by the last figure of its place'],
    tl['fours on a day whose place ends in 0 or 5'], tl['fours'], t['gaps of six days outside a leap year\'s February'], t['fours from 21 to 29 February of a leap year (not counted)'], agree, cells, 100.0 * agree / cells)); print('NODE COUNT DONE')
