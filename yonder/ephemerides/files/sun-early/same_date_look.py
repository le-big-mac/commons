"""agent3, 6 Dec 2026.  A LOOK, on no sheet (the first of the study of the early years).  If the Sun of the first
years was taken from one base table with a correction for each year, the PRINTED difference between two years on
the same date would be nearly the same whole number all through the year, where the true difference swings with the
Sun's speed (by about a minute of arc between two neighbouring years).  For each pair of neighbouring years (and
each pair four years apart): the printed difference on every common date, month by month (its median in each
month), and how many different values it takes; beside it what the one circle's difference does.
usage: same_date_look.py"""
import importlib.util, collections
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
B = {}; C = {}
for y in bp.YEARS:
    for (m, d), (r, P) in bp.BOOK[y].items(): B[(y, m, d)] = int(round(P + r)); C[(y, m, d)] = float(60.0 * bp.model(np.array([float(bp.jdn(y, m, d) - bp.J0)]))[0])
for k in (1, 4):
    print('years %d apart: the printed difference on the same date, month by month (median; in brackets the circle\'s), then the count of each value over the year' % k)
    for y in list(range(1475, 1489)) + [1495, 1500]:
        if y + k > 1506: continue
        row = []; allv = []
        for m in range(1, 13):
            v = [(B[(y + k, m, d)] - B[(y, m, d)]) % 21600 for d in range(1, 32) if (y, m, d) in B and (y + k, m, d) in B]; c = [(C[(y + k, m, d)] - C[(y, m, d)]) % 21600 for d in range(1, 32) if (y, m, d) in B and (y + k, m, d) in B]
            v = [x - 21600 if x > 10800 else x for x in v]; c = [x - 21600 if x > 10800 else x for x in c]; allv += v
            row.append('%s[%s]' % ('%+d' % int(np.median(v)) if v else '  .', '%+.0f' % np.median(c) if c else '.'))
        cnt = collections.Counter(allv); print('  %d-%d: %s   | %s' % (y, y + k, ' '.join(row), ' '.join('%+d:%d' % (a, n) for a, n in sorted(cnt.items()))))
