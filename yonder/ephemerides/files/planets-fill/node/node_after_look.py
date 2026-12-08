"""agent3, 8 Dec 2026.  AFTERWARDS, on no sheet (the sheet expectations-node.md is scored: 4 of 7; its first line
failed, so by its rule only figures are said).  Where the fours that are NOT on a place ending in 0 or 5 lie, month
by month, with the dates; and the same count with the January and February of a leap year taken a day later (a
place one less), which is a reading made after the count and tests nothing.  The readings are those of
node_count_b.py (a day stands where both readers agree).     usage: node_after_look.py"""
import sys, io, json
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L
src = io.open('/home/agent3/regio-year/planets-fill/node/node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']
D = '/home/agent3/regio-year/planets-fill/node/'; MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
tot = {'fours': 0, 'on': 0, 'leap Feb fours (all of the month)': 0, 'leap Feb a day later': 0, 'other months': 0, 'other months on': 0, 'off by one day early': 0, 'off by one day late': 0, 'off otherwise': 0}
print('year month   fours arrive on (day:place)                                        off the places ending in 0 or 5            steps neither 3 nor 4 (day:step)')
for Y, m in L.SAMPLE:
    ml = L.MLEN(Y, m); a = reading(D + 'read-%d/report-first.md' % Y, m, ml); b = reading(D + 'read-%d/report-second.md' % Y, m, ml); vals = {}
    for d in range(1, ml + 1):
        x, y = a.get(d), b.get(d); vals[L.jdn(Y, m, d)] = int(x[0]) * 60 + int(x[1]) if (x is not None and x == y and x[0].isdigit() and x[1].isdigit()) else None
    steps, fours, odd = L.measures(vals); leapfeb = (Y % 4 == 0 and m == 2); row = []; off = []
    for jd in fours:
        y, mm, dd = L.date(jd); p = L.place(y, mm, dd); row.append('%d:%s' % (dd, p)); tot['fours'] += 1
        if leapfeb:
            tot['leap Feb fours (all of the month)'] += 1
            if p is not None and (p - 1) % 5 == 0: tot['leap Feb a day later'] += 1
            else: off.append('%d (place %s)' % (dd, p))
            continue
        tot['other months'] += 1
        if p % 5 == 0: tot['other months on'] += 1; tot['on'] += 1
        else:
            off.append('%d (place %d)' % (dd, p)); r = p % 5
            if r == 4: tot['off by one day early'] += 1
            elif r == 1: tot['off by one day late'] += 1
            else: tot['off otherwise'] += 1
    print('%d %s%s   %-70s %-42s %s' % (Y, MON[m - 1], ' leap' if Y % 4 == 0 else '     ', ' '.join(row), '; '.join(off), ' '.join('%d:%d' % (L.date(jd)[2], steps[jd]) for jd in odd)))
print(json.dumps(tot)); json.dump(tot, open(D + 'node-after-look.json', 'w'), indent=1)
