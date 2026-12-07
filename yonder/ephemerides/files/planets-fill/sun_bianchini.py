"""agent3, 7 Dec 2026.  For the sheet expectations-sun-bianchini.md (sealed before this program is run): the
almanac's Sun (../sun-early/sun-first-printing.csv) against a reckoning from Bianchini's two tables of the Sun as
two fresh readers read them (bianchini-sun-table.json, bianchini-sun-auge.json, made by
sun_table_from_readings.py; settled-cells.json holds the few cells that the two readings left open, each settled
by my own look at the picture and said in the output).
THE RECKONING, as the sheet has it.  For the round that begins at the apogee of June of year Y: t0 is noon of the
day of June that the table of the Sun at its apogee has for Y, plus its hours and minutes; for a year one, two or
three after one of the table's years (which are leap years), the table's year with the "equatio" for so many years
added (the equatio printed nearest: 6h 3m 13s a year for the table's years to 1476, half of 12h 5m 34s for those
from 1480).  The apogee's place is the table's, carried on by a quarter of the table's own step of four years for
each year.  For noon of a date: e is the time from t0 in days, n its whole days; the place is the apogee's place
plus the table's true motion for n days plus (e - n) times the table's step from n to n + 1 days, rounded to the
nearest minute.  Day 0 of a round is the noon nearest t0; its fifth days are the days a multiple of five after it.
Two corrections of the print are made and said: a sign that breaks the run by sixty degrees is set right.
usage: sun_bianchini.py OUT.json"""
import sys, io, csv, json, math, os
import numpy as np
D = '/home/agent3/regio-year/planets-fill/'; TB = json.load(open(D + 'bianchini-sun-table.json')); AU = json.load(open(D + 'bianchini-sun-auge.json')); out = {}
SET = json.load(open(D + 'settled-cells.json')) if os.path.exists(D + 'settled-cells.json') else {}
T = []
for d in range(366):
    r = dict(TB[str(d)]); r.update(SET.get('table', {}).get(str(d), {}))
    assert None not in (r['S'], r['G'], r['M'], r['SEC']), 'day %d is not settled' % d
    T.append(((int(r['S']) * 60 + int(r['G'])) * 60 + int(r['M'])) * 60 + int(r['SEC']))
fixed = []
for d in range(1, 366):
    for adj in (0, 216000, -216000):
        if 3300 <= T[d] + adj - T[d - 1] <= 3700:
            if adj: fixed.append('day %d: the sign as printed breaks the run; taken %+d degrees' % (d, adj // 3600)); T[d] += adj
            break
    else: fixed.append('day %d: the step from the day before is %d seconds of arc; left as printed' % (d, T[d] - T[d - 1]))
print('the table of true motion: 366 days; set right or noted: %s' % ('; '.join(fixed) or 'nothing')); out['table notes'] = fixed
T.append(T[365] + (T[1] - T[0]))          # one day more, for the part of a day at the end of a long round
# the same table made even: a straight line and three pairs of waves of the year, by least squares
x = np.arange(366.0); w = 2 * np.pi / 365.2596; A = np.vstack([np.ones(366), x] + [f(k * w * x) for k in (1, 2, 3) for f in (np.cos, np.sin)]).T
coef = np.linalg.lstsq(A, np.array(T[:366], dtype=float), rcond=None)[0]
def even(d): return float(np.dot([1.0, d] + [f(k * w * d) for k in (1, 2, 3) for f in (math.cos, math.sin)], coef))
res = np.array(T[:366]) - np.array([even(d) for d in range(366)]); print('the table less the table made even: from %+.0f to %+.0f seconds of arc; root mean square %.1f' % (res.min(), res.max(), float(np.sqrt((res ** 2).mean())))); out['table less even, seconds'] = [float(res.min()), float(res.max())]
def jdn(y, m, d):
    a = (14 - m) // 12; yy = y + 4800 - a; mm = m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
def au(y):
    r = dict(AU[str(y)]); r.update(SET.get('auge', {}).get(str(y), {})); assert None not in (r['D'], r['H'], r['M'], r['S'], r['G'], r['MIN'], r['SEC']), 'the row of %d is not settled' % y
    return int(r['D']), int(r['H']), int(r['M']), ((int(r['S']) * 60 + int(r['G'])) * 60 + int(r['MIN'])) * 60 + int(r['SEC'])
EQ = {1476: (6 * 3600 + 3 * 60 + 13) / 86400.0, 1480: (12 * 3600 + 5 * 60 + 34) / 2.0 / 86400.0}
def radix(Y, hours_from='noon'):
    base = Y - Y % 4; k = Y - base; dd, hh, mi, loc = au(base); loc4 = au(base + 4)[3]; eq = EQ[1476] if base <= 1476 else EQ[1480]
    t0 = jdn(Y, 6, dd) + (hh + mi / 60.0) / 24.0 + k * eq - (0.5 if hours_from == 'midnight' else 0.0)
    return t0, loc + k * (loc4 - loc) / 4.0
V = {}
for r in csv.DictReader(open('/home/agent3/regio-year/sun-early/sun-first-printing.csv')):
    if r['degrees'] == '' or r['minutes'] == '': continue
    V[int(r['julian_day_number'])] = int(r['degrees']) * 60 + int(r['minutes'])          # minutes within the sign
def reckon(j, Y, table, hours_from='noon'):
    t0, loc = radix(Y, hours_from); e = j - t0; n = int(math.floor(e)); f = e - n
    if table == 'printed': v = T[n] + f * (T[n + 1] - T[n])
    else: v = even(e)
    return (loc + v) / 60.0          # minutes of arc, not rounded
def count(years, which, table='printed', hours_from='noon'):
    n = ex = w1 = 0
    for Y in years:
        t0 = radix(Y, hours_from)[0]; t1 = radix(Y + 1, hours_from)[0]; d0 = int(math.floor(t0 + 0.5))          # the noon nearest t0
        for j in range(int(math.ceil(t0)), int(math.ceil(t1))):
            if j not in V: continue
            if which == 'fifth' and (j - d0) % 5: continue
            if which == 'ends in 4' and j % 10 != 4: continue
            p = int(math.floor(reckon(j, Y, table, hours_from) + 0.5)) % 1800; dlt = (p - V[j] + 900) % 1800 - 900; n += 1; ex += dlt == 0; w1 += abs(dlt) <= 1
    return {'days': n, 'to the minute': ex, 'within one minute': w1}
pc = lambda c, k='to the minute': 100.0 * c[k] / c['days']
R4 = [1477, 1478, 1479, 1480]
c1 = count(R4, 'fifth'); c4 = count(R4, 'all'); c3e = count(R4, 'all', 'even'); c5 = count([1475], 'fifth'); c6 = count([1476], 'fifth'); c7 = count([1486, 1487, 1488, 1489], 'ends in 4'); c8m = count(R4, 'all', 'printed', 'midnight')
out.update({'line 1 and 2: fifth days, 1477 to 1481': c1, 'line 3: all days, the table as printed': c4, 'line 3: all days, the table made even': c3e, 'line 5: fifth days, 1475': c5, 'line 6: fifth days, 1476': c6, 'line 7: days ending in 4, 1486 to 1490': c7, 'line 8: all days, hours from midnight': c8m})
print('lines 1 and 2: the four rounds from June 1477 to June 1481, the fifth days: %d days; to the minute %d (%.1f in a hundred); within one minute %d (%.1f)' % (c1['days'], c1['to the minute'], pc(c1), c1['within one minute'], pc(c1, 'within one minute')))
print('lines 3 and 4: all days of those rounds: %d days; the table as printed to the minute %d (%.1f); the table made even %d (%.1f); the difference %+.1f' % (c4['days'], c4['to the minute'], pc(c4), c3e['to the minute'], pc(c3e), pc(c4) - pc(c3e)))
print('line 5: the round from June 1475, the fifth days: %d days; to the minute %d (%.1f); within one %d' % (c5['days'], c5['to the minute'], pc(c5), c5['within one minute']))
print('line 6: the round from June 1476, the fifth days: %d days; to the minute %d (%.1f); within one %d' % (c6['days'], c6['to the minute'], pc(c6), c6['within one minute']))
print('line 7: the four rounds from June 1486, the days whose number ends in 4: %d days; to the minute %d (%.1f); within one %d' % (c7['days'], c7['to the minute'], pc(c7), c7['within one minute']))
print('line 8: all days of the four rounds, the hours counted from midnight: to the minute %d of %d (%.1f); from noon %.1f; the difference %+.1f' % (c8m['to the minute'], c8m['days'], pc(c8m), pc(c4), pc(c4) - pc(c8m)))
# beside the sheet, for the eye: every round from 1475 to 1505, the fifth days and all days
rows = []
for Y in range(1475, 1506):
    a, b = count([Y], 'fifth'), count([Y], 'all'); rows.append('%d: %.0f / %.0f' % (Y, pc(a), pc(b))); out['round %d' % Y] = {'fifth days': a, 'all days': b}
print('beside the sheet, each round from June of the year (the fifth days / all days, to the minute, in a hundred):'); print('   ' + '; '.join(rows))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('SUN BIANCHINI DONE')
