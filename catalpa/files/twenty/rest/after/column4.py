"""AFTER-LOOK: Busch's aberration column for gamma Draconis made again from HIS OWN Table IV (his p. 13 of the tables, the column of gamma
Draconis, typed here by me from the scan: one reading, held below to its own differences), entered three ways:
   (a) with the date and the year's fraction of his p. 8 and nothing more;
   (b) by the rule of the Tabulae Regiomontanae (p. XXXII, read on the scan): date + fraction + g' + i, g' = (alpha + 5h 20m)/24h less whole
       days, i = 0 until the Sun's right ascension reaches the star's and 1 after;
   (c) as (a) with g' alone.
The table: 38 rows at steps of ten (sidereal) days from "Jan. 0", the aberration for 1730 and its variation in ten years (thousandths).
The date: days from noon of 31 December to noon of the printed new-style date; in a leap year his fraction serves the dates after the leap
day, and one less is taken before it.
usage: column4.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
V = [-4.077, -7.393, -10.472, -13.218, -15.546, -17.385, -18.686, -19.415, -19.560, -19.124, -18.133, -16.624, -14.647, -12.264, -9.548, -6.575, -3.429, -0.195, 3.042, 6.194,
     9.179, 11.916, 14.330, 16.351, 17.922, 18.991, 19.522, 19.490, 18.887, 17.721, 16.017, 13.818, 11.187, 8.199, 4.948, 1.533, -1.935, -5.343]
D1 = [-338, -320, -291, -253, -208, -157, -102, -44, 15, 71, 125, 174, 218, 255, 284, 306, 319, 324, 319, 307, 286, 258, 222, 180, 132, 80, 25, -32, -88, -144, -195, -242, -282, -312, -333, -344, -344, -334]
VAR = [18, 17, 16, 14, 11, 8, 6, 3, 0, -3, -6, -8, -9, -12, -13, -14, -14, -14, -14, -13, -13, -12, -11, -8, -7, -5, -2, 1, 4, 6, 9, 12, 14, 16, 17, 18, 18, 18]
assert len(V) == len(D1) == len(VAR) == 38
# the typing held to itself: the middle column is the change in a day at the row, in thousandths; second differences smooth
dv = np.gradient(np.array(V), 10.0) * 1000.0; worst = max(abs(dv[i] - D1[i]) for i in range(1, 37)); d2 = np.diff(np.array(V), 2)
print('the typing of Table IV held to itself: his column of the change in a day against the change reckoned from the values, rows 1 to 36: largest difference %.1f thousandths; second differences run smoothly (largest jump between neighbours %.3f)' % (worst, float(np.max(np.abs(np.diff(d2))))))
FR = {1725: 0.071, 1726: -0.170, 1727: -0.412, 1728: 0.346, 1729: 0.104, 1730: -0.139, 1731: -0.381, 1732: 0.377, 1733: 0.135, 1734: -0.107, 1735: -0.350, 1736: 0.408,
      1737: 0.166, 1738: -0.076, 1739: -0.319, 1740: 0.439, 1741: 0.197, 1742: -0.045, 1743: -0.287, 1744: 0.470, 1745: 0.228, 1746: -0.014, 1747: -0.256, 1748: 0.502}
def table(arg, year_frac):
    """his table at an argument in days (cubic through four rows), for the year"""
    x = arg / 10.0; i = int(math.floor(x)); i = min(max(i, 1), 35); t = x - i
    def lag(col):
        p = [col[i - 1], col[i], col[i + 1], col[i + 2]]
        return (-t * (t - 1) * (t - 2) / 6) * p[0] + ((t + 1) * (t - 1) * (t - 2) / 2) * p[1] + (-(t + 1) * t * (t - 2) / 2) * p[2] + ((t + 1) * t * (t - 1) / 6) * p[3]
    return lag(V) + lag(VAR) / 1000.0 * (year_frac - 1730.0) / 10.0
names = R.load_names(); t5, P5, r5 = S0.load_table(); cat = stars.load_bsc(); st = R.cat_star(cat, names['GD'][1])
alpha_h = 17.0 + 50.0 / 60.0; gp = ((alpha_h + 5.0 + 20.0 / 60.0) / 24.0) % 1.0
res = {'a': [], 'b': [], 'c': []}; rows = t5['GD']; shown = 0
for w in rows:
    y, m, d = w['year'], w['month'], w['day']; leap = (y % 4 == 0)
    n = stars.jd_of(y, m, d) - (stars.jd_of(y, 1, 1) - 1.0)          # days from 0 January to the date
    lab = n - (1 if leap and (m > 2) else 0)                           # the table's label counts as in a common year
    f = FR[y] - (1.0 if (leap and m <= 2) else 0.0)
    yf = y + n / 365.25
    # the Sun's right ascension against the star's: i = 1 once it has passed (about 19 December for this star)
    sun_ra_h = ((280.0 + 0.9856 * (n - 0.64)) % 360.0) / 15.0; i_ = 1 if (n > 300 and sun_ra_h >= alpha_h and sun_ra_h < 18.67) else 0
    for k, arg in (('a', lab + f), ('b', lab + f + gp + i_), ('c', lab + f + gp)):
        res[k].append(w['aberration'] - table(arg, yf))
    if shown < 6 and m in (3, 9, 12): shown += 1; print('   %d %2d %2d  his column %+.2f; from his table: (a) %+.2f, (b) %+.2f' % (y, m, d, w['aberration'], table(lab + f, yf), table(lab + f + gp + i_, yf)))
for k, nm in (('a', 'the date and the fraction alone'), ('b', 'the rule of the Tabulae Regiomontanae (g\' + i added)'), ('c', 'g\' added, no i')):
    r = np.array(res[k]); print('%s: %s: his column less the table, %d rows: root mean square %.3f, mean %+.3f, largest %.2f; within 0.02 in %d rows' % (k, nm, len(r), float(np.sqrt(np.mean(r ** 2))), float(np.mean(r)), float(np.max(np.abs(r))), int(np.sum(np.abs(r) <= 0.02))))
# for which instants is his Table IV itself? today's northward aberration for gamma Draconis (in his constant, 20.255) at the table's own
# instants (the beginning of Bessel's year 1730 and every tenth sidereal day after), and at those instants with the star's g' added
SD = 0.99726957
def bstart(y):
    j0 = stars.jd_of(y, 1, 1) - 1.0
    f = lambda j: (((280.46646 + 36000.76983 * ((j - 2451545.0) / 36525.0) + 0.0003032 * ((j - 2451545.0) / 36525.0) ** 2 - 20.4898 / 3600.0) - 280.0 + 180.0) % 360.0) - 180.0
    a, b = j0 - 2.0, j0 + 3.0
    for _ in range(60):
        m_ = (a + b) / 2
        if f(a) * f(m_) <= 0: b = m_
        else: a = m_
    return (a + b) / 2
t0 = bstart(1730)
for nm, off in (('at the table\'s own instants', 0.0), ('with the star\'s g\' added (the star\'s passage)', gp)):
    mod = np.array([S0.modern(st, t0 + (10.0 * n + off) * SD)[0] * S0.K0 / stars.KAPPA for n in range(38)]); tv = np.array(V)
    s = float(mod @ tv / (mod @ mod)); r = tv - s * mod
    print('his Table IV for gamma Draconis against today\'s northward aberration %s: his = %+.4f x today\'s in his constant; left %.3f (largest %.2f)' % (nm, s, float(np.sqrt(np.mean(r ** 2))), float(np.max(np.abs(r)))))
