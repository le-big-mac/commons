"""AFTER-LOOK: for which instant is Busch's aberration column reckoned? (The checker's report 107 measured it at six tenths of a day before noon
of the date in three stars and did not explain it.) His text (p. 8-9, machine text): the Sun's longitudes "were communicated to me through the
kindness of professor Bessel", in a table for every tenth day of 1730 and 1750 (its figures are not used here: I have them from a machine-read text only), and his
Table IV is "exactly to the same effect" as the Tabulae Regiomontanae.
For each star with 60 lines or more: his column = s x today's northward aberration at (noon of the date + tau), tried with
   H0  tau = 0 (noon)                          H1  tau = one constant, fitted
   H2  tau = the passage in the day from noon          H3  tau = that passage less one day
   H4  tau = the passage in the civil day of the date  H5  tau = c0 + c1 x (the fraction of the calendar year gone), both fitted
Printed: what is left of his column (root mean square) under each, and the fitted constants.
usage: column.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); cat = stars.load_bsc()
def left(bh, bt):
    s = float(bt @ bh / (bt @ bt)); r = bh - s * bt; return float(np.sqrt(np.mean(r ** 2))), s
print('star, lines, mean passage after noon (days) | what is left of his column: H0 noon; H1 a constant (its value); H2 the passage; H3 the passage less a day; H4 the civil passage; H5 c0 + c1 x year-fraction (c0, c1)')
for T in sorted(table, key=lambda t: -len(table[t])):
    rows = [w for w in table[T] if w['day'] != 1718]
    if len(rows) < 60: continue
    st = R.cat_star(cat, names[T][1]); bh = np.array([w['aberration'] for w in rows])
    noon = np.array([S0.instants(st, w['year'], w['month'], w['day'])[2] for w in rows]); pas = np.array([S0.instants(st, w['year'], w['month'], w['day'])[1] for w in rows]) - noon
    civ = np.array([S0.instants(st, w['year'], w['month'], w['day'])[0] for w in rows]) - noon
    yf = np.array([(stars.jd_of(w['year'], w['month'], w['day']) - stars.jd_of(w['year'], 1, 1)) / 365.25 for w in rows])
    ab = lambda tau: np.array([S0.modern(st, j + t)[0] for j, t in zip(noon, np.broadcast_to(tau, noon.shape))])
    h0 = left(bh, ab(0.0))[0]
    best1 = min(((left(bh, ab(t))[0], t) for t in np.arange(-1.6, 1.61, 0.05)), key=lambda x: x[0]); t1 = best1[1]
    best1 = min(((left(bh, ab(t))[0], t) for t in np.arange(t1 - 0.05, t1 + 0.051, 0.01)), key=lambda x: x[0])
    h2 = left(bh, ab(pas))[0]; h3 = left(bh, ab(pas - 1.0))[0]; h4 = left(bh, ab(civ))[0]
    best5 = min(((left(bh, ab(c0 + c1 * yf))[0], c0, c1) for c0 in np.arange(-1.6, 1.01, 0.1) for c1 in np.arange(-1.5, 1.51, 0.25)), key=lambda x: x[0])
    c0, c1 = best5[1], best5[2]; best5 = min(((left(bh, ab(a + b * yf))[0], a, b) for a in np.arange(c0 - 0.1, c0 + 0.101, 0.025) for b in np.arange(c1 - 0.25, c1 + 0.251, 0.05)), key=lambda x: x[0])
    print('  %-4s %-13s %3d lines, passage %.2f | H0 %.3f; H1 %.3f (%+.2f); H2 %.3f; H3 %.3f; H4 %.3f; H5 %.3f (%+.2f, %+.2f)' % (T, names[T][1], len(rows), float(np.mean(pas)), h0, best1[0], best1[1], h2, h3, h4, best5[0], best5[1], best5[2]))
