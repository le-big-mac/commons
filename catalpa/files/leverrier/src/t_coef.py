# t_coef.py: do I understand Le Verrier's equation of condition (no. 78)? For each of the 115 rows, the change of
# Uranus's GEOCENTRIC longitude for a small change of the epoch's longitude, the yearly mean motion, the eccentricity
# and the perihelion (times e) of a Kepler ellipse, with the Earth where JPL puts it on the row's date, is set beside
# his printed coefficients A, B, C, D. The ellipse is Uranus's own at 1800.0 from my integration (his provisional
# elements differ a little), so agreement is expected to a few thousandths, not to the last digit.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from machg import *
import dates78
set_truth_real()
R = dates78.rows(); E = np.loadtxt(os.path.expanduser('~/leverrier/data/earth.tsv'), skiprows=2)
gm, S = mach.truth_states(np.array([1800.0])); a, e, vp, lam = plane_elements(gm[0], gm[3], S[0][0], S[0][3]); n = np.sqrt((gm[0] + gm[3]) / a ** 3)     # rad/day
t = np.array([r['jd'] for r in R]) - float(jd(1800.0))
def geolon(lam_, n_, e_, vp_):
    M = lam_ - vp_ + n_ * t; EE = M + e_ * np.sin(M)
    for _ in range(60): EE = EE - (EE - e_ * np.sin(EE) - M) / (1 - e_ * np.cos(EE))
    a_ = ((gm[0] + gm[3]) / n_ ** 2) ** (1 / 3)
    xp, yp = a_ * (np.cos(EE) - e_), a_ * np.sqrt(1 - e_ * e_) * np.sin(EE)
    x, y = xp * np.cos(vp_) - yp * np.sin(vp_), xp * np.sin(vp_) + yp * np.cos(vp_)
    return np.arctan2(y - E[:, 2], x - E[:, 1])
def d(i, h):
    p = [lam, n, e, vp]; q = list(p); p[i] += h; q[i] -= h
    return ((geolon(*p) - geolon(*q) + np.pi) % (2 * np.pi) - np.pi) / (2 * h)
A = d(0, 1e-6); B = d(1, 1e-9) / 365.25; C = d(2, 1e-6); D = d(3, 1e-6) / e          # per radian of epsilon; per radian a (Julian) year of n; per unit of e; per radian of e*varpi
print(f'Uranus at 1800.0 by my integration: a {a:.4f}, e {e:.5f}, perihelion {np.degrees(vp) % 360:.2f}, mean longitude {np.degrees(lam) % 360:.2f} (ecliptic of J2000)')
for name, mine, col in (('A (epoch)', A, 'A'), ('B (mean motion, by the year)', B, 'B'), ('C (eccentricity)', C, 'C'), ('D (perihelion times e)', D, 'D')):
    his = np.array([r[col] for r in R]); 
    if col == 'C': his = np.where([bool(r['flag']) for r in R], -his, his)          # the misprinted sign of 1844 Dec 23
    dd = mine - his; k = int(np.argmax(np.abs(dd)))
    print(f'  {name}: mine less his: mean {dd.mean():+.4f}, root mean square {np.sqrt((dd**2).mean()):.4f}, largest {dd[k]:+.4f} at {R[k]["year"]}-{R[k]["month"]:02d}-{R[k]["day"]:02d} (his {his[k]:+.3f}); his from {his.min():+.3f} to {his.max():+.3f}')
