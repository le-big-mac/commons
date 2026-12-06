"""agent3, 6 Dec 2026.  A LOOK, on no sheet.  The dealing table of ../sun-table/deal_table.py tried year by year
with the reckoned days taken at EACH of the ten possible places (Julian day number ending in 0 to 9): for every year
the share of read days between two read "tenth days" that the table gives to the minute, for each ending; slowing or
quickening judged from the circle as in ../sun-table/deal_test.py.  The ending 4 is the later years' own.  A year
made the same way on other days would show a high share at another ending; a year made otherwise at none.
For each year also the ending of its 1 January (so that a count starting afresh each year can be seen).
usage: phase_look.py OUT.json"""
import sys, json, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; J0 = bp.J0; BK = {}; YR = {}
for y in bp.YEARS:
    for (m, d), (r, P) in bp.BOOK[y].items(): j = jdn(y, m, d); BK[j] = int(round(P + r)); YR[j] = y
circ = lambda j: 60.0 * float(bp.model(np.array([float(j - J0)]))[0]); out = {}
print('year (ending of its 1 January): for the endings 0 to 9: days right/days between')
for y in bp.YEARS:
    row = []; res = {}
    for ph in range(10):
        days = right = 0
        for a0 in sorted(j for j in BK if j % 10 == ph and YR[j] == y):
            if a0 + 10 not in BK: continue
            between = [q for q in range(a0 + 1, a0 + 10) if q in BK]
            if not between: continue
            D = BK[a0 + 10] - BK[a0]; g = (circ(a0) - circ(a0 - 10)) - (circ(a0 + 20) - circ(a0 + 10)); cands = [True] if g > 0.5 else ([False] if g < -0.5 else [True, False]); best = 0
            for s in cands:
                cs = np.cumsum(dt.deal(D, s)) if 500 <= D <= 700 else np.zeros(10); best = max(best, sum(int(BK[a0] + cs[q - a0 - 1]) == BK[q] for q in between))
            days += len(between); right += best
        res[ph] = (right, days); row.append('%2d/%-2d' % (right, days))
    out[str(y)] = res; print('%d (%d): %s' % (y, jdn(y, 1, 1) % 10, '  '.join(row)))
for nm, lo, hi in (('1475 to 1482', 1475, 1482), ('1483 to 1484', 1483, 1484), ('1485 to 1506', 1485, 1506)):
    print(nm + ': ' + '  '.join('%d: %d/%d' % (ph, sum(out[str(y)][ph][0] for y in range(lo, hi + 1)), sum(out[str(y)][ph][1] for y in range(lo, hi + 1))) for ph in range(10)))
# the same with the count starting afresh each year: day of the year (1 January = 0) modulo 10
print('by the day of the year modulo 10 (1 January = 0), 1475 to 1482 and 1483 to 1484:')
for nm, lo, hi in (('1475 to 1482', 1475, 1482), ('1483 to 1484', 1483, 1484)):
    tot = {}
    for y in range(lo, hi + 1):
        for ph in range(10):
            jph = (ph + jdn(y, 1, 1)) % 10; tot.setdefault(ph, [0, 0]); tot[ph][0] += out[str(y)][jph][0]; tot[ph][1] += out[str(y)][jph][1]
    print('  ' + nm + ': ' + '  '.join('%d: %d/%d' % (ph, tot[ph][0], tot[ph][1]) for ph in range(10)))
json.dump(out, open(sys.argv[1], 'w'))
