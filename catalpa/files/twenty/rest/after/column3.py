"""AFTER-LOOK: one reading of how Busch's aberration column was reckoned, tried on every star with 40 rows or more.
His text (pp. 7-8, read on the scan): his tables go by SIDEREAL days from the beginning of a year that begins "when the sun's mean
longitude = 280", "Following the example of Tab. Reg."; "The rule for computing the argument for entering the table is also the same as that
explained in Tab. Reg.; for which reason it will not be repeated here"; and a table gives "the fraction by which the date of the day of
observation is to be corrected", year by year.
THE READING TRIED (H6): the argument he entered with is the date and the year's fraction and nothing more, so that his column is for the
instant  noon of the date less 0.0027379 day for each day gone since 0 January  (a sidereal day is that much shorter than a day): at noon in
January, a day before noon by the end of December, for every star alike. What the rule of the Tabulae Regiomontanae would add, by my
reckoning and NOT read in that book: the part of a sidereal day by which the star's passage follows the table's instant.
For each star: what is left of his column (root mean square) when today's aberration is taken at noon (H0), at one fitted constant instant
(H1), at the passage in the day from noon (H2), at H6, and at the best straight run c0 + c1 x year-fraction (H5, two numbers fitted).
usage: column3.py"""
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
    s = float(bt @ bh / (bt @ bt)); r = bh - s * bt; return float(np.sqrt(np.mean(r ** 2)))
tot = {k: 0.0 for k in ('H0', 'H1', 'H2', 'H6', 'H5')}; ntot = 0
print('star, rows | left of his column: H0 noon; H1 one constant (value); H2 the passage; H6 noon less 0.0027379 a day since 0 January; H5 the best straight run (c0, c1 a year)')
for T in sorted(table, key=lambda t: -len(table[t])):
    rows = [w for w in table[T] if w['day'] != 1718]
    if len(rows) < 40: continue
    st = R.cat_star(cat, names[T][1]); bh = np.array([w['aberration'] for w in rows])
    ins = [S0.instants(st, w['year'], w['month'], w['day']) for w in rows]; noon = np.array([i[2] for i in ins]); pas = np.array([i[1] for i in ins]) - noon
    doy = np.array([stars.jd_of(w['year'], w['month'], w['day']) - (stars.jd_of(w['year'], 1, 1) - 1.0) for w in rows]); yf = doy / 365.25
    ab = lambda tau: np.array([S0.modern(st, j + t)[0] for j, t in zip(noon, np.broadcast_to(tau, noon.shape))])
    h0 = left(bh, ab(0.0)); b1 = min(((left(bh, ab(t)), t) for t in np.arange(-1.6, 0.81, 0.05)), key=lambda x: x[0]); h2 = left(bh, ab(pas)); h6 = left(bh, ab(-0.0027379 * doy))
    b5 = min(((left(bh, ab(c0 + c1 * yf)), c0, c1) for c0 in np.arange(-0.6, 0.61, 0.1) for c1 in np.arange(-2.0, 0.51, 0.25)), key=lambda x: x[0])
    n = len(rows); ntot += n
    for k, v in (('H0', h0), ('H1', b1[0]), ('H2', h2), ('H6', h6), ('H5', b5[0])): tot[k] += n * v * v
    print('  %-4s %-13s %3d | H0 %.3f; H1 %.3f (%+.2f); H2 %.3f; H6 %.3f; H5 %.3f (%+.1f, %+.2f)' % (T, names[T][1], n, h0, b1[0], b1[1], h2, h6, b5[0], b5[1], b5[2]))
print('all %d rows together (root mean square): ' % ntot + '; '.join('%s %.3f' % (k, math.sqrt(v / ntot)) for k, v in tot.items()))
