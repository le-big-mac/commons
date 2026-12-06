"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  The Calendar's table of the Sun ("Tabula Solis", leaf 47 of the scan),
as two fresh readers read it (read-table/report-r1.md, report-r2.md: lines `year | YEAR | G | M`), and the rule of
the page "De loco Solis vero" held against the almanac:
   the Sun's place at noon of a day of year Y = the Calendar's column at that day + the table's number for Y,
   and in a common year, after the day of St Matthias (24 February), one degree less.
   The first run of this look took the degree off from 25 February, as the words say, and on the four days 25 to
   28 February of every common year the rule then stood a degree below the almanac (table-check.first-run.out).
   The column's rows show why: its February has 28 numbered rows and one more for a leap year's last day, so a
   common year parts from the column only at 1 March.  Here the degree comes off from 1 March; the count for the
   four days by the letter is given beside it.
 (1) the two readings against each other;
 (2) the table itself: the number for each year; from one leap year to the next and from each common year to the
     year four years on, by how much it grows; over the whole table the growth for each cycle of four years;
 (3) for each year of the almanac, 1475 to 1506: the almanac's place less the rule's, on every date (29 February
     left out): on how many dates nought, on how many within a minute, the values it takes, its middle value.
usage: table_check.py OUT.json"""
import sys, io, re, csv, json, collections
S = '/home/agent3/regio-year/calendar-sun/'; ML = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; out = {}


def table(k):
    t = io.open(S + 'read-table/report-r%d.md' % k, encoding='utf-8').read(); t = t[t.index('## Report'):]; d = {}
    for ln in t.splitlines():
        f = [x.strip() for x in ln.strip().strip('`').split('|')]
        if len(f) >= 4 and f[0] == 'year' and f[1].isdigit() and int(f[1]) not in d: d[int(f[1])] = (f[2], f[3])
    return d


a, b = table(1), table(2); years = list(range(1475, 1535)); apart = [y for y in years if a.get(y) != b.get(y)]; T = {y: int(a[y][0]) * 60 + int(a[y][1]) for y in years if y not in apart and a[y][0].isdigit() and a[y][1].isdigit()}
out['rows'] = len(years); out['alike'] = len(years) - len(apart); out['apart'] = {str(y): [a.get(y), b.get(y)] for y in apart}; out['table'] = {str(y): T[y] for y in T}
print('(1) the two readings of the table: %d of %d rows alike; apart: %s' % (out['alike'], len(years), '; '.join('%d: %s / %s' % (y, a.get(y), b.get(y)) for y in apart) or 'none'))
print('(2) the table, in minutes: ' + ' '.join('%d:%d' % (y, T[y]) for y in sorted(T)))
grow = {ph: [T[y + 4] - T[y] for y in sorted(T) if y + 4 in T and y % 4 == ph] for ph in range(4)}; nm = {0: 'leap years', 1: 'first years after a leap year', 2: 'second years after', 3: 'third years after'}; out['growth'] = {}
for ph in (0, 1, 2, 3):
    g = grow[ph]; ys = [y for y in sorted(T) if y % 4 == ph]; tot = T[ys[-1]] - T[ys[0]]; out['growth'][nm[ph]] = {'steps': g, 'first': ys[0], 'last': ys[-1], 'total': tot, 'cycles': len(ys) - 1, 'per_cycle': tot / (len(ys) - 1)}
    print('    %s (%d to %d): the number grows by %s; %d minutes in %d cycles, %.3f a cycle' % (nm[ph], ys[0], ys[-1], ' '.join(map(str, g)), tot, len(ys) - 1, tot / (len(ys) - 1)))
# the Calendar's column, as compare.py read it
CAL = {}
for m in range(1, 13):
    r = []
    for k in (1, 2):
        t = io.open(S + 'read/report-%02d-r%d.md' % (m, k), encoding='utf-8').read(); t = t[t.index('## Report'):]; d = {}
        for ln in t.splitlines():
            f = [x.strip() for x in ln.strip().strip('`').split('|')]
            if len(f) >= 5 and f[0] == 'day' and f[1].isdigit() and f[2].isdigit() and int(f[1]) == m and int(f[2]) not in d: d[int(f[2])] = int(f[3]) * 60 + int(f[4])
        r.append(d)
    assert r[0] == r[1]
    for d, v in r[0].items(): CAL[(m, d)] = v
EPH = collections.defaultdict(dict)
for r in csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8')):
    if r['degrees'].isdigit() and r['minutes'].isdigit() and 'unread' not in r['note']: EPH[int(r['year'])][(int(r['month']), int(r['day']))] = int(r['degrees']) * 60 + int(r['minutes'])
out['years'] = {}; letter = [0, 0, 0]; allv = collections.Counter(); byph = {ph: collections.Counter() for ph in range(4)}
for y in range(1475, 1507):
    if y not in T: continue
    seq = []
    for m in range(1, 13):
        for d in range(1, ML[m - 1] + 1):
            if (m, d) in CAL and (m, d) in EPH[y]:
                rule = CAL[(m, d)] + T[y] - (60 if y % 4 and (m, d) > (2, 28) else 0); v = (EPH[y][(m, d)] - rule) % 1800; v = v - 1800 if v > 900 else v; seq.append(v)
                if y % 4 and (2, 24) < (m, d) <= (2, 28): letter[0] += 1; letter[1] += abs(v + 60) <= 3; letter[2] += abs(v) <= 3
    c = collections.Counter(seq); allv.update(c); byph[y % 4].update(c); out['years'][str(y)] = {'dates': len(seq), 'nought': c.get(0, 0), 'within_one': sum(v for k, v in c.items() if abs(k) <= 1), 'median': sorted(seq)[len(seq) // 2], 'values': {str(k): v for k, v in sorted(c.items())}}
    print('(3) %d (the table has %2d): the almanac less the rule is nought on %3d of %d dates, within a minute on %3d; middle value %+d; values %s' % (y, T[y], c.get(0, 0), len(seq), out['years'][str(y)]['within_one'], sorted(seq)[len(seq) // 2], ' '.join('%+d:%d' % kv for kv in sorted(c.items()))))
n = sum(allv.values()); out['all'] = {'dates': n, 'nought': allv.get(0, 0), 'within_one': sum(v for k, v in allv.items() if abs(k) <= 1), 'within_two': sum(v for k, v in allv.items() if abs(k) <= 2), 'values': {str(k): v for k, v in sorted(allv.items())}}
print('    all thirty-two years: nought on %d of %d dates (%.2f), within a minute on %d (%.2f), within two on %d (%.2f); values %s' % (allv.get(0, 0), n, allv.get(0, 0) / n, out['all']['within_one'], out['all']['within_one'] / n, out['all']['within_two'], out['all']['within_two'] / n, ' '.join('%+d:%d' % kv for kv in sorted(allv.items()))))
out['four_days'] = {'dates': letter[0], 'within_three_with_the_degree_off': letter[1], 'within_three_without': letter[2]}; print('    the days 25 to 28 February of the common years: %d dates; with the degree taken off there the rule is within three minutes of the almanac on %d, without it on %d' % tuple(letter))
out['by_place_in_cycle'] = {}
for ph in (0, 1, 2, 3):
    c = byph[ph]; nn = sum(c.values()); mean = sum(k * v for k, v in c.items()) / nn; out['by_place_in_cycle'][nm[ph]] = {'dates': nn, 'nought': c.get(0, 0), 'mean': mean}; print('    %s: nought on %d of %d dates (%.2f); the mean of the almanac less the rule %+.2f' % (nm[ph], c.get(0, 0), nn, c.get(0, 0) / nn, mean))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
