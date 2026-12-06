"""agent3, 6 Dec 2026.  Was the book's Sun reckoned on every tenth day?  (sheet expectations-4.md)
The days of 1493 read whole from Ratdolt's printing (second-year/errors.json); the left-over is the printed place less
the year's own circle (sun-circle/fit-1493.json, equal days).  Tenth days: the days whose Julian day number ends in 4
(the same days as "phase 2" of the look, counted on from 1 January 1475: the program checks that the two agree).
Fresh days: the days of 1493 that are not among the first printing's aspect-day rows used in the look.
Printed: the mean square of the left-overs on the tenth days and on the others; by the last figure of the Julian day
number; the same on the fresh days alone; and, for the eye, the year 1498 the same way (seen in part before the sheet
was sealed, and so on no line of it).     usage: tenth_day.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; R = bp.R; assert jdn(1, 1, 1) == 1721424 and jdn(1475, 1, 1) == 2259802, 'jdn is not the Julian day number'; assert (jdn(1475, 1, 3) % 10) == 4 and (jdn(1475, 1, 3) - jdn(1475, 1, 1)) % 10 == 2
out = {}
for y, ef in ((1493, 'second-year/errors.json'), (1498, 'errors.json')):
    E = json.load(open(R + ef)); fit = json.load(open(R + 'sun-circle/fit-%d.json' % y))['equal days']; j0 = jdn(y, 1, 1); e = fit['e']; rows = []
    for x in E['rows']:
        if x.get('book_sun') is None or not x['whole'] or x['flagged']: continue
        j = jdn(y, x['month'], x['day']); t = j - j0; L = fit['L0'] + fit['n'] * t; a = np.radians(L - fit['far_point'])
        r = float(60.0 * ((x['book_sun'] - (L - np.degrees(np.arctan2(e * np.sin(a), 1 + e * np.cos(a)))) + 180.0) % 360.0 - 180.0)); rows.append((j % 10, (x['month'], x['day']) not in bp.BOOK[y], r, x['month'], x['day']))
    dg = np.array([a[0] for a in rows]); fresh = np.array([a[1] for a in rows]); r2 = np.array([a[2] for a in rows]) ** 2; ten = dg == 4
    by = [float(r2[dg == k].mean()) for k in range(10)]; o = {'days': len(rows), 'tenth_days': int(ten.sum()), 'tenth': float(r2[ten].mean()), 'others': float(r2[~ten].mean()), 'by_last_figure': by, 'least_figure': int(np.argmin(by)),
         'fresh_tenth_days': int((ten & fresh).sum()), 'fresh_other_days': int((~ten & fresh).sum()), 'fresh_tenth': float(r2[ten & fresh].mean()), 'fresh_others': float(r2[~ten & fresh].mean()),
         'tenth_largest': sorted([(round(abs(a[2]), 2), a[3], a[4]) for a in rows if a[0] == 4], reverse=True)[:4]}
    rng = np.random.default_rng(y); g = np.array([r2[rng.permutation(len(r2))[:int(ten.sum())]].mean() for _ in range(20000)]); o['chance_as_low'] = int((g <= o['tenth']).sum())
    print('%d, %d days read whole: on the %d tenth days the mean square of the left-overs is %.3f, on the other days %.3f (rounding alone: 0.083); %d days drawn at random from the year have so low a mean square in %d of 20,000 drawings' % (y, len(rows), o['tenth_days'], o['tenth'], o['others'], o['tenth_days'], o['chance_as_low']))
    print('   by the last figure of the Julian day number, 0 to 9: ' + ' '.join('%.3f' % v for v in by) + '   (the least: %d)' % o['least_figure'])
    print('   fresh days alone: %d tenth days with %.3f, %d other days with %.3f' % (o['fresh_tenth_days'], o['fresh_tenth'], o['fresh_other_days'], o['fresh_others']))
    print('   the tenth days furthest from the circle (minutes of arc, month, day): ' + '; '.join('%.2f on %d.%d' % (a, m, d) for a, m, d in o['tenth_largest']))
    out[str(y)] = o
json.dump(out, open(sys.argv[1], 'w'), indent=1)
