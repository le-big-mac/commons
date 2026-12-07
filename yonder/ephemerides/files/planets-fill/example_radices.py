"""agent3, 7 Dec 2026.  What the worked examples in the rules printed with Bianchini's tables (Venice 1495) foretell
for the almanac, with nothing fitted.  Each example gives a planet's RADIX at a stated moment: the days (hours,
minutes) that have passed since the planet came to the top of its small circle.  The moment less those days is the
beginning of a round by the tables; chapter 14's length of the round carries it on; and by chapter 25 a round's
first reckoned day is the first noon after its moment.
  Venus (chapter 49): at 17 h 41 m after noon on 4 January 1451 the days over are 205.
  Saturn (chapter 49): at the same moment, 124 days 13 hours 39 minutes.
  Saturn and Jupiter (chapter 49, a second example for 1450; from one reader's survey only): Saturn 132 days 22 hours
    10 minutes, Jupiter 36 days 21 hours 48 minutes; the moment is not named in the survey: it is found here from
    the two radices of Saturn, a round apart, and printed.
  Mars (chapter 18; from one reader's survey only): at 18 h 40 m after noon on 17 November 1447, 191 days 21 hours
    1 minute.
Printed for each planet: every round that begins in or just before the almanac's years: its moment, the first noon
after it (date, place = Julian day number modulo ten) and the hours before that noon.  Noon counts as the Julian
day number; no difference of meridian is allowed for (the tables are for Ferrara, the almanac for Nuremberg).
usage: example_radices.py OUT.json"""
import sys, io, json, contextlib, importlib.util
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
dhm = lambda d, h, m: d + h / 24.0 + m / 1440.0


def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153
    return '%d.%d.%d' % (e - (153 * m + 2) // 5 + 1, m + 3 - 12 * (m // 10), d - 4800 + m // 10)


assert date(bp.jdn(1484, 1, 10)) == '10.1.1484' and date(bp.jdn(1450, 12, 31)) == '31.12.1450'
P = {'Venus': dhm(583, 22, 14), 'Saturn': dhm(378, 2, 12), 'Jupiter': dhm(398, 21, 12), 'Mars': dhm(779, 22, 23)}
at51 = bp.jdn(1451, 1, 4) + dhm(0, 17, 41); T = {'Venus': at51 - 205, 'Saturn': at51 - dhm(124, 13, 39), 'Mars': bp.jdn(1447, 11, 17) + dhm(0, 18, 40) - dhm(191, 21, 1)}
x = T['Saturn'] - P['Saturn'] + dhm(132, 22, 10); print('the second example\'s moment, from Saturn\'s two radices a round apart: JDN %.4f, which is noon of %s to %.0f minutes' % (x, date(int(round(x))), abs(x - round(x)) * 1440))
assert abs(x - round(x)) < 0.002 and date(int(round(x))) == '31.12.1449'; T['Jupiter'] = round(x) - dhm(36, 21, 48); assert abs(dhm(36, 21, 48) + dhm(43, 2, 12) - 80) < 1e-9          # the book: with 43 days 2 hours 12 minutes more, Jupiter's days are 80 exactly
J0, J1 = bp.jdn(1475, 1, 1), bp.jdn(1506, 12, 31); out = {}
for p in ('Venus', 'Saturn', 'Jupiter', 'Mars'):
    k = 0; rows = []
    while T[p] + k * P[p] < J0 - P[p]: k += 1
    while T[p] + k * P[p] <= J1:
        t = T[p] + k * P[p]; f = -int(-t // 1); rows.append({'rounds_after_the_example': k, 'moment_jdn': round(t, 3), 'first_noon_jdn': f, 'date': date(f), 'place': f % 10, 'hours_before_noon_days': round(f - t, 3)}); k += 1
    out[p] = {'round_days': round(P[p], 5), 'example_round_begins_jdn': round(T[p], 4), 'rounds': rows}
    print('%s (round %.4f days; the example\'s round begins JDN %.3f, %s):' % (p, P[p], T[p], date(int(T[p] // 1))))
    for r in rows: print('   %2d rounds on: first noon %-11s place %d, hours before noon %.3f of a day' % (r['rounds_after_the_example'], r['date'], r['place'], r['hours_before_noon_days']))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('EXAMPLE RADICES DONE')
