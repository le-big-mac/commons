"""agent3, 6 Dec 2026.  A LOOK, on no sheet: the Calendar's column less its own circle (the fit of circle_1472.py,
run again here without writing its file), day by day: the mean by month, the runs of days that stand a minute or
more off, and the days of each month as a string of figures (tenths of a minute, clipped at 9; a minus sign before
a day below the circle).     usage: leftovers_look.py OUT.json"""
import sys, io, json
src = io.open('/home/agent3/regio-year/calendar-sun/circle_1472.py', encoding='utf-8').read(); src = src[:src.index("json.dump(out, open(sys.argv[1], 'w'), indent=1)")]
ns = {'__name__': 'look'}; exec(compile(src, 'circle_1472_head', 'exec'), ns); days, r = ns['days'], ns['r']; MN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']; out = {'by_month': {}, 'runs': []}
for m in range(1, 13):
    v = [float(x) for (mm, d), x in zip(days, r) if mm == m]; out['by_month'][MN[m - 1]] = sum(v) / len(v); print('%s: mean %+.2f   %s' % (MN[m - 1], sum(v) / len(v), ' '.join('%+d' % round(10 * x) for x in v)))
run = []
for (m, d), x in zip(days, r):
    if abs(x) >= 1.0: run.append((m, d, float(x)))
    else:
        if len(run) >= 2: out['runs'].append(run)
        run = []
if len(run) >= 2: out['runs'].append(run)
for ru in out['runs']: print('a run of %d days a minute or more off: %d %s to %d %s, %+.1f to %+.1f' % (len(ru), ru[0][1], MN[ru[0][0] - 1], ru[-1][1], MN[ru[-1][0] - 1], min(x[2] for x in ru), max(x[2] for x in ru)))
single = [(m, d, float(x)) for (m, d), x in zip(days, r) if abs(x) >= 1.0]; out['days_a_minute_off'] = len(single); print('%d days stand a minute or more off the Calendar\'s own circle' % len(single))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
