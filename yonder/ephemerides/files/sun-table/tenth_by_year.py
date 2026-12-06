"""agent3, 6 Dec 2026.  After the referee's sixteenth look: its year-by-year count made again by a program of mine.
For every year its OWN circle (four free figures; the year's aspect-day rows of the first printing; rows more than
3 minutes of arc off left out), and the left-overs against it.  Printed for each year: the mean square on the tenth
days (Julian day number ending in 4) and on the other days.  Then: in how many years of 1485 to 1501 the tenth days
stand closer; the two pooled over 1483 to 1506 and over 1485 to 1501; the tenth days that stand 0.6 minutes of arc or
more from their year's circle in 1484 and 1502; and, for 1485 to 1506, the mean square by the last figure of the
day's number IN THE YEAR (1 January as nought), beside the same by the Julian day number: a count begun afresh each
January would show in the first and not in the second.     usage: tenth_by_year.py OUT.json"""
import sys, json, math, importlib.util
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
jdn = bp.jdn; J0 = bp.J0; mdl = lambda p, tt: (p[0] + p[1] * tt) - np.degrees(np.arctan2(p[2] * np.sin(np.radians(p[0] + p[1] * tt - p[3])), 1 + p[2] * np.cos(np.radians(p[0] + p[1] * tt - p[3]))))
out = {'years': {}}; ALL = []
for y in bp.YEARS:
    k, tt, w = bp.RAW[y]; c0 = bp.model(tt); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); keep = np.abs(r0) <= 3.0; B = 60.0 * c0 + r0
    p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, tt[keep]), [bp.p[0], bp.p[1], bp.p[2], bp.p[3]], x_scale=[1, 1e-6, 1e-3, 1]).x; r = B - 60.0 * mdl(p, tt)
    J = np.array([jdn(y, m, d) for m, d in k]); ten = (J % 10 == 4) & keep; oth = (J % 10 != 4) & keep; j1 = jdn(y, 1, 1)
    out['years'][str(y)] = {'tenth': float((r[ten] ** 2).mean()), 'others': float((r[oth] ** 2).mean()), 'n_tenth': int(ten.sum()), 'far_tenth': [[int(d), int(m), round(float(x), 1)] for (m, d), x, t_ in zip(k, r, ten) if t_ and abs(x) >= 0.6]}
    for (m, d), x, kp, j in zip(k, r, keep, J):
        if kp: ALL.append((y, int(j % 10), int((j - j1) % 10), float(x)))
    print('%d: tenth days %.2f (%d rows), other days %.2f%s' % (y, out['years'][str(y)]['tenth'], ten.sum(), out['years'][str(y)]['others'], '   closer' if out['years'][str(y)]['tenth'] < out['years'][str(y)]['others'] else ''))
A = np.array(ALL); yy, ej, ed, rr = A[:, 0], A[:, 1], A[:, 2], A[:, 3]
cl = [y for y in range(1485, 1502) if out['years'][str(y)]['tenth'] < out['years'][str(y)]['others']]; out['closer_1485_1501'] = len(cl); out['not_closer_1485_1501'] = [y for y in range(1485, 1502) if y not in cl]
lo = [out['years'][str(y)]['tenth'] for y in cl]; ho = [out['years'][str(y)]['others'] for y in cl]
print('1485 to 1501: the tenth days stand closer in %d of 17 years (in those: %.2f to %.2f against %.2f to %.2f); not in %s' % (len(cl), min(lo), max(lo), min(ho), max(ho), ', '.join(str(y) for y in out['not_closer_1485_1501'])))
for nm, a, b in (('1483 to 1506', 1483, 1506), ('1485 to 1501', 1485, 1501), ('1475', 1475, 1475), ('1476 to 1484', 1476, 1484), ('1502 to 1506', 1502, 1506)):
    s = (yy >= a) & (yy <= b); t_ = float((rr[s & (ej == 4)] ** 2).mean()); o_ = float((rr[s & (ej != 4)] ** 2).mean()); out[nm] = {'tenth': t_, 'others': o_}; print('%s pooled: tenth days %.3f, other days %.3f' % (nm, t_, o_))
for y in (1484, 1502): print('%d, tenth days 0.6 or more from the year\'s circle (day.month: minutes of arc): ' % y + '; '.join('%d.%d: %+.1f' % (d, m, x) for d, m, x in out['years'][str(y)]['far_tenth']))
s = (yy >= 1485) & (yy <= 1506); bd = [float((rr[s & (ed == e)] ** 2).mean()) for e in range(10)]; bj = [float((rr[s & (ej == e)] ** 2).mean()) for e in range(10)]
print('1485 to 1506, by the last figure of the day\'s number in the year: ' + ' '.join('%.2f' % v for v in bd) + '   (from %.2f to %.2f)' % (min(bd), max(bd))); print('1485 to 1506, by the last figure of the Julian day number:      ' + ' '.join('%.2f' % v for v in bj) + '   (the ending 4: %.2f; the others from %.2f to %.2f)' % (bj[4], min(v for i, v in enumerate(bj) if i != 4), max(v for i, v in enumerate(bj) if i != 4)))
out['by_day_of_year_1485_1506'] = bd; out['by_jdn_1485_1506'] = bj
json.dump(out, open(sys.argv[1], 'w'), indent=1)
