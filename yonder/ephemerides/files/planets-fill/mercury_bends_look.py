"""agent3, 7 Dec 2026.  A second LOOK, on no sheet.  The first look (mercury-rows-look.out) put the small edge of
the tables' days in the years from 1487 on.  Here the bend of the column is taken class by class within the parts
of a round where the table goes by three days (rows 0 to 39 and 76 to 115), which the sealed count mercury_kinks.py
did not do (it took row days against all other days, and the two-day rows in the middle of the round, where the pace
changes most, weighed on it at every shift).  A day is of class 0 if it is a row day of the table by the radices,
of class 1 the day after, of class 2 the day before the next row.  For each class: how many days, the plain size of
the second difference (summed and divided by the count) and its middle value, and the share of days on which it is
nought or one minute.  For 1475 to 1486 and for 1487 to 1506.     usage: mercury_bends_look.py OUT.json"""
import sys, io, json, statistics
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; out = {}
D2 = {j: V[j + 1] - 2 * V[j] + V[j - 1] for j in V if j - 1 in V and j + 1 in V and abs(V[j + 1] - V[j]) < 300 and abs(V[j] - V[j - 1]) < 300}
for name, y0, y1 in (('1475 to 1486', 1475, 1486), ('1487 to 1506', 1487, 1506)):
    C = {0: [], 1: [], 2: []}; seen = set()
    for Y in range(y0, y1 + 1):
        lo, hi = bp.jdn(Y, 1, 1), bp.jdn(Y, 12, 31)
        for r in RY[str(Y)]['rounds']:
            f = r['first_noon_jdn']
            for k in list(range(1, 39)) + list(range(77, 115)):
                j = f + k
                if lo <= j <= hi and j in D2 and j not in seen: seen.add(j); C[(k if k < 42 else k - 76) % 3].append(abs(D2[j]))
    out[name] = {}; print(name + ':')
    for c in (0, 1, 2):
        x = C[c]; out[name][str(c)] = {'days': len(x), 'plain_size': round(statistics.mean(x), 3), 'middle': statistics.median(x), 'share_nought_or_one': round(sum(v <= 1 for v in x) / float(len(x)), 3)}
        print('   class %d (%s): %4d days; the second difference has plain size %.2f minutes, middle value %.1f; nought or one minute on %.3f of the days' % (c, ('row days', 'the day after a row', 'the day before a row')[c], len(x), statistics.mean(x), statistics.median(x), out[name][str(c)]['share_nought_or_one']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('LOOK DONE')
