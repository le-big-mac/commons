"""AFTER-LOOK: the instant of Busch's aberration column, line by line, for gamma and beta Draconis. For each line where today's aberration
changes by 0.15 second a day or more: tau = (his column / s - today's at noon of the date) / (today's change in a day), s the star's slope
of his column on today's (0.988). Printed: the median tau by two months of the year, year by year, and the line tau = c0 + c1 x (year-fraction)
fitted to all; then beside it what a table in SIDEREAL days entered with the calendar date would give: (start of Bessel's year, in days after
the midnight beginning 0 January) - 0.5 - 0.00273 x (days since 0 January).
usage: column2.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); cat = stars.load_bsc()
def bessel_start(y):
    """days after the midnight that begins 0 January of year y (new style) at which the Sun's mean longitude, less 20.5 seconds, is 280 degrees"""
    j0 = stars.jd_of(y, 1, 1) - 1.0
    f = lambda j: (((280.46646 + 36000.76983 * ((j - 2451545.0) / 36525.0) + 0.0003032 * ((j - 2451545.0) / 36525.0) ** 2 - 20.4898 / 3600.0) - 280.0 + 180.0) % 360.0) - 180.0
    a, b = j0 - 2.0, j0 + 3.0
    for _ in range(60):
        m = (a + b) / 2
        if f(a) * f(m) <= 0: b = m
        else: a = m
    return (a + b) / 2 - j0
print('the start of Bessel\'s year, days after the midnight beginning 0 January: ' + ', '.join('%d %+.2f' % (y, bessel_start(y)) for y in range(1727, 1748)))
for T in ('GD', 'BD'):
    st = R.cat_star(cat, names[T][1]); rows = t5[T]; bh = np.array([w['aberration'] for w in rows])
    noon = np.array([S0.instants(st, w['year'], w['month'], w['day'])[2] for w in rows]); b0 = np.array([S0.modern(st, j)[0] for j in noon]); b1 = np.array([S0.modern(st, j + 0.5)[0] - S0.modern(st, j - 0.5)[0] for j in noon])
    s = float(b0 @ bh / (b0 @ b0)); ok = np.abs(b1) >= 0.15; tau = (bh / s - b0) / np.where(ok, b1, 1.0)
    yr = np.array([w['year'] for w in rows]); doy = np.array([stars.jd_of(w['year'], w['month'], w['day']) - (stars.jd_of(w['year'], 1, 1) - 1.0) for w in rows]); yf = doy / 365.25
    pred = np.array([bessel_start(int(y)) for y in yr]) - 0.5 - 0.00273 * doy
    A = np.column_stack([np.ones(ok.sum()), yf[ok]]); co = np.linalg.lstsq(A, tau[ok], rcond=None)[0]
    print(); print('%s: %d lines, %d with a change of 0.15 a day or more; s = %.4f; tau = %+.2f %+.2f x year-fraction (scatter about it %.2f); tau less the sidereal-table figure: mean %+.2f, scatter %.2f; tau less a constant: scatter %.2f'
                   % (names[T][1], len(rows), int(ok.sum()), s, co[0], co[1], float(np.std(tau[ok] - A @ co)), float(np.mean((tau - pred)[ok])), float(np.std((tau - pred)[ok])), float(np.std(tau[ok]))))
    print('   median tau (and lines) by two months, year by year; beneath each year the sidereal-table figure at mid-year')
    for y in range(1727, 1736):
        cells = []
        for k in range(6):
            m = ok & (yr == y) & (doy > 61 * k) & (doy <= 61 * (k + 1))
            cells.append('%+.2f (%d)' % (float(np.median(tau[m])), int(m.sum())) if m.sum() >= 3 else '   .    ')
        print('   %d: %s   | sidereal-table: Jan %+.2f, Dec %+.2f' % (y, '  '.join('%-10s' % c for c in cells), bessel_start(y) - 0.5, bessel_start(y) - 0.5 - 0.00273 * 365))
