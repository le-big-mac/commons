"""agent3, 6 Dec 2026.  After the referee's nineteenth look: its counts made again by a program of mine, and the
yardsticks it asked for.
 (1) the Calendar's column less the almanac's one circle reckoned for 1472 (as circle_1472.py): the middle value
     (the column's level), and the middle size of a single day's distance from that level;
 (2) the days of 9 to 31 March: how many stand more than three quarters of a minute below the circle, their mean,
     and how many other days of the year stand so low;
 (3) a yardstick for the changes of value: the almanac's one circle reckoned for 1472 and rounded to the minute,
     set against the same circle reckoned for each year 1475 to 1506 and rounded (two reckonings of one Sun made
     apart), counted as compare.py counts the Calendar against the almanac: the fewest, the most, the middle;
 (4) a yardstick for the Calendar's rule: the almanac's one circle, rounded to the minute, against the almanac's
     printed places: to the minute on how many dates in 100, within a minute on how many; and the rule's own share
     by the year's place in the cycle of four (table-check.json) and by the letter (table-check.first-run.json);
 (5) the far point of the Alfonsine tables by the figures as I remember them (../sun-circle/against_tables.py),
     for the middle of 1472, of 1475 and of 1550, and the greatest equation that an eccentricity of 0.03780 makes.
usage: after19.py OUT.json"""
import sys, io, csv, json, math, collections
import numpy as np
src = io.open('/home/agent3/regio-year/calendar-sun/circle_1472.py', encoding='utf-8').read(); src = src[:src.index("# (b) the Calendar's own circle")]
ns = {'__name__': 'look', 'sys': sys}; exec(compile(src.replace("print('(a) reckoned", "0 and print('(a) reckoned"), 'circle_1472_head', 'exec'), ns); bp, days, w, jdn, J0 = ns['bp'], ns['days'], ns['w'], ns['jdn'], ns['J0']; out = {}
t72 = np.array([float(jdn(1472, m, d) - J0) for m, d in days]); c72 = bp.model(t72); r = 60.0 * ((w - c72 + 15.0) % 30.0 - 15.0); level = float(np.median(r)); out['level'] = level; out['single_day'] = float(np.median(np.abs(r - level)))
print('(1) the Calendar less the almanac\'s circle reckoned for 1472: middle value %+.2f; the middle size of a day\'s distance from that level %.2f minutes of arc' % (level, out['single_day']))
mar = [(d, float(x)) for (m, d), x in zip(days, r) if m == 3 and 9 <= d <= 31]; low = [d for d, x in mar if x < -0.75]; others = ['%d.%d' % (d, m) for (m, d), x in zip(days, r) if x < -0.75 and not (m == 3 and 9 <= d <= 31)]
out['march'] = {'days': len(mar), 'low': len(low), 'mean': sum(x for d, x in mar) / len(mar), 'other_low_days': others}
print('(2) 9 to 31 March: %d of the %d days stand more than 0.75 below the circle (mean %+.2f); other days of the year so low: %s' % (len(low), len(mar), out['march']['mean'], ' '.join(others) or 'none'))
ML = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; changes = lambda s: sum(1 for i in range(1, len(s)) if s[i] != s[i - 1] and abs(s[i] - s[i - 1]) < 30); rc72 = {k: int(round(60.0 * float(v))) for k, v in zip(days, c72)}; ch = {}
EPH = collections.defaultdict(dict)
for row in csv.DictReader(io.open('/home/agent3/regio-year/sun-early/sun-first-printing.csv', encoding='utf-8')):
    if row['degrees'].isdigit() and row['minutes'].isdigit() and 'unread' not in row['note']: EPH[int(row['year'])][(int(row['month']), int(row['day']))] = int(row['degrees']) * 60 + int(row['minutes'])
ex = w1 = n = 0
for y in range(1475, 1507):
    dts = [(m, d) for m in range(1, 13) for d in range(1, ML[m - 1] + 1)]; cy = bp.model(np.array([float(jdn(y, m, d) - J0) for m, d in dts])); rcy = {k: int(round(60.0 * float(v))) for k, v in zip(dts, cy)}
    seq = [((rcy[k] - rc72[k]) % 1800) for k in dts]; seq = [v - 1800 if v > 900 else v for v in seq]; ch[y] = changes(seq)
    for k in dts:
        if k in EPH[y]: dv = (EPH[y][k] - rcy[k]) % 1800; dv = dv - 1800 if dv > 900 else dv; n += 1; ex += dv == 0; w1 += abs(dv) <= 1
v = sorted(ch.values()); out['circle_changes'] = {'fewest': v[0], 'most': v[-1], 'middle': v[len(v) // 2], 'by_year': {str(y): c for y, c in ch.items()}}
print('(3) two rounded circles of one Sun, 1472 against each year 1475 to 1506: the difference changes its value %d to %d times through the year, %d in the middle' % (v[0], v[-1], v[len(v) // 2]))
out['circle_against_almanac'] = {'dates': n, 'nought': ex, 'within_one': w1}; print('(4) the almanac\'s one circle rounded to the minute against the almanac: to the minute on %d of %d dates (%.2f), within a minute on %d (%.2f)' % (ex, n, ex / n, w1, w1 / n))
TC = json.load(open('/home/agent3/regio-year/calendar-sun/table-check.json')); T1 = json.load(open('/home/agent3/regio-year/calendar-sun/table-check.first-run.json')); out['rule_by_place'] = {k: v['nought'] / v['dates'] for k, v in TC['by_place_in_cycle'].items()}; out['rule_by_letter'] = {'nought': T1['all']['nought'], 'within_one': T1['all']['within_one'], 'dates': T1['all']['dates']}
print('    the Calendar\'s rule by the year\'s place in the cycle, to the minute: ' + '; '.join('%s %.2f' % kv for kv in out['rule_by_place'].items()) + '; by the letter (the degree off from 25 February): %d and %d of %d (%.2f and %.2f)' % (T1['all']['nought'], T1['all']['within_one'], T1['all']['dates'], T1['all']['nought'] / T1['all']['dates'], T1['all']['within_one'] / T1['all']['dates']))
far = lambda year: 71 + 25 / 60.0 + 24 / 3600.0 + 360.0 * year / 49000.0 + 9.0 * math.sin(math.radians(360.0 * (year - 15.37) / 7000.0)); out['far_point_remembered'] = {str(y): far(y + 0.5) for y in (1472, 1475, 1550)}; out['greatest_equation_of_0.03780_arcmin_over_2deg'] = (math.degrees(math.asin(0.03780)) - 2) * 60
print('(5) the far point by the figures as I remember them: mid-1472 %.3f°, mid-1475 %.3f°, mid-1550 %.3f°; an eccentricity of 0.03780 makes a greatest equation of 2°%.2f′' % (far(1472.5), far(1475.5), far(1550.5), out['greatest_equation_of_0.03780_arcmin_over_2deg']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
