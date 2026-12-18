"""AFTER-LOOK: the same trial as column4.py for a second star of the same page of Busch's Table IV, eta Ursae Majoris (g' = 0.79), typed by me
from the scan (one reading, held to its own column of the change in a day); gamma Draconis is run again beside it by the same program.
For each star: his Table V column made again from his Table IV entered (a) with the date and the year's fraction alone, (b) by the rule of
the Tabulae Regiomontanae (g' + i added), (c) with g' and no i.
usage: column5.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0; stars = R.stars
TAB = {
 'GD': (17.0 + 50.0 / 60.0,
        [-4.077, -7.393, -10.472, -13.218, -15.546, -17.385, -18.686, -19.415, -19.560, -19.124, -18.133, -16.624, -14.647, -12.264, -9.548, -6.575, -3.429, -0.195, 3.042, 6.194,
         9.179, 11.916, 14.330, 16.351, 17.922, 18.991, 19.522, 19.490, 18.887, 17.721, 16.017, 13.818, 11.187, 8.199, 4.948, 1.533, -1.935, -5.343],
        [-338, -320, -291, -253, -208, -157, -102, -44, 15, 71, 125, 174, 218, 255, 284, 306, 319, 324, 319, 307, 286, 258, 222, 180, 132, 80, 25, -32, -88, -144, -195, -242, -282, -312, -333, -344, -344, -334],
        [18, 17, 16, 14, 11, 8, 6, 3, 0, -3, -6, -8, -9, -12, -13, -14, -14, -14, -14, -13, -13, -12, -11, -8, -7, -5, -2, 1, 4, 6, 9, 12, 14, 16, 17, 18, 18, 18]),
 'S18': (13.0 + 37.0 / 60.0,
        [-15.992, -17.211, -17.890, -18.009, -17.568, -16.589, -15.106, -13.176, -10.861, -8.239, -5.390, -2.402, 0.640, 3.649, 6.542, 9.243, 11.680, 13.792, 15.521, 16.824,
         17.665, 18.020, 17.878, 17.236, 16.107, 14.516, 12.499, 10.111, 7.412, 4.479, 1.394, -1.749, -4.853, -7.819, -10.554, -12.965, -14.973, -16.511],
        [-152, -95, -40, 16, 71, 123, 171, 212, 247, 274, 292, 302, 303, 295, 280, 257, 227, 192, 152, 107, 60, 11, -39, -89, -136, -180, -220, -254, -282, -301, -311, -312, -304, -285, -257, -221, -177, -126],
        [18, 10, 4, -3, -11, -16, -23, -27, -31, -34, -36, -37, -37, -36, -33, -30, -26, -22, -17, -12, -6, 1, 6, 12, 18, 23, 28, 32, 35, 37, 38, 38, 37, 34, 31, 27, 21, 15])}
FR = {1725: 0.071, 1726: -0.170, 1727: -0.412, 1728: 0.346, 1729: 0.104, 1730: -0.139, 1731: -0.381, 1732: 0.377, 1733: 0.135, 1734: -0.107, 1735: -0.350, 1736: 0.408,
      1737: 0.166, 1738: -0.076, 1739: -0.319, 1740: 0.439, 1741: 0.197, 1742: -0.045, 1743: -0.287, 1744: 0.470, 1745: 0.228, 1746: -0.014, 1747: -0.256, 1748: 0.502}
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest(); table = dict(t5); table.update(tr)
for T, (alpha_h, V, D1, VAR) in TAB.items():
    assert len(V) == len(D1) == len(VAR) == 38
    dv = np.gradient(np.array(V), 10.0) * 1000.0; worst = max(abs(dv[i] - D1[i]) for i in range(1, 37))
    gp = ((alpha_h + 5.0 + 20.0 / 60.0) / 24.0) % 1.0
    def tab(arg, yf):
        x = arg / 10.0; i = min(max(int(math.floor(x)), 1), 35); t = x - i
        def lag(col):
            p = [col[i - 1], col[i], col[i + 1], col[i + 2]]
            return (-t * (t - 1) * (t - 2) / 6) * p[0] + ((t + 1) * (t - 1) * (t - 2) / 2) * p[1] + (-(t + 1) * t * (t - 2) / 2) * p[2] + ((t + 1) * t * (t - 1) / 6) * p[3]
        return lag(V) + lag(VAR) / 1000.0 * (yf - 1730.0) / 10.0
    res = {'a': [], 'b': [], 'c': []}; rows = [w for w in table[T] if w['day'] != 1718]
    for w in rows:
        y, m, d = w['year'], w['month'], w['day']; leap = (y % 4 == 0); n = stars.jd_of(y, m, d) - (stars.jd_of(y, 1, 1) - 1.0)
        lab = n - (1 if leap and m > 2 else 0); f = FR[y] - (1.0 if (leap and m <= 2) else 0.0); yf = y + n / 365.25
        sun_ra_h = ((280.0 + 0.9856 * (n - 0.64)) % 360.0) / 15.0          # the mean Sun's right ascension, hours: 18h 40m at the year's beginning
        passed = ((sun_ra_h - 18.0 - 40.0 / 60.0) % 24.0) >= ((alpha_h - 18.0 - 40.0 / 60.0) % 24.0)
        for k, arg in (('a', lab + f), ('b', lab + f + gp + (1 if passed else 0)), ('c', lab + f + gp)): res[k].append(w['aberration'] - tab(arg, yf))
    print('%s (%s): g\' = %.3f; the typing held to its own column of the change in a day: largest difference %.1f thousandths; %d rows' % (names[T][1], T, gp, worst, len(rows)))
    for k, nm in (('a', 'the date and the fraction alone'), ('b', 'the rule of the Tabulae Regiomontanae (g\' + i added)'), ('c', 'g\' added, no i')):
        r = np.array(res[k]); print('   %s: %-52s root mean square %.3f, mean %+.3f, largest %.2f; within 0.02 in %d of %d rows' % (k, nm + ':', float(np.sqrt(np.mean(r ** 2))), float(np.mean(r)), float(np.max(np.abs(r))), int(np.sum(np.abs(r) <= 0.02)), len(r)))
