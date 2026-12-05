"""agent3, 5 Dec 2026.  What the almanac's own printed figures for the conjunction of 6 May 1753 imply about the
tables behind them, before any table is looked at.  Printed (crops/mercury-1.png of ~/richard): "Mean Anomaly of
the Sun 10 6 21", "Mean Anomaly of Mercury 10 19 47" (signs, degrees, minutes; counted from the aphelion, as the
tables of the time count), "Dist. of the Sun from the Earth, Log 5,004518", "Mercury from the Sun 4,656557".
  the Sun:  with the mean distance 100000 (log 5), which eccentricity gives that distance at that anomaly?
  Mercury:  for a mean distance a, which eccentricity e gives that distance at that anomaly?  (a curve of pairs)
An ellipse with the Sun in a focus, Kepler's equation solved exactly.     usage: implied.py"""
import math, json
def kepler(M, e):
    E = M
    for _ in range(60): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E
def r_of(a, e, M_from_aphelion_deg): M = math.radians(M_from_aphelion_deg - 180.0); return a * (1 - e * math.cos(kepler(M, e)))
def solve_e(a, M_ap, r, lo=0.0, hi=0.5):
    f = lambda e: r_of(a, e, M_ap) - r
    assert f(lo) * f(hi) < 0
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0: hi = mid
        else: lo = mid
    return (lo + hi) / 2
sunM = 300 + 6 + 21 / 60; merM = 300 + 19 + 47 / 60; r_sun = 10 ** 0.004518; r_mer = 10 ** (4.656557 - 5)
e_sun = solve_e(1.0, sunM, r_sun); out = {'sun': {'mean_anomaly_from_aphelion_deg': sunM, 'distance': r_sun, 'eccentricity': e_sun}}
print('THE SUN: mean anomaly from the apogee %.4f°, distance %.6f: an ellipse of mean distance 1 needs the eccentricity %.5f' % (sunM, r_sun, e_sun))
for dM, dl in ((0.5 / 60, 0.0), (-0.5 / 60, 0.0), (0.0, 5e-7), (0.0, -5e-7)): print('    with the anomaly %+.1f′ and the logarithm %+.7f: %.5f' % (60 * dM, dl, solve_e(1.0, sunM + dM, 10 ** (0.004518 + dl))))
print('MERCURY: mean anomaly from the aphelion %.4f°, distance from the Sun %.6f: the eccentricity (as a share of the mean distance) that each mean distance needs:' % (merM, r_mer)); out['mercury'] = {'mean_anomaly_from_aphelion_deg': merM, 'distance': r_mer, 'pairs': []}
for a in (0.38585, 0.3870, 0.38710, 0.38806, 0.3881, 0.3890):
    e = solve_e(a, merM, r_mer); out['mercury']['pairs'].append({'a': a, 'e': e, 'ae': a * e}); print('    a = %.5f: e = %.5f (eccentricity in the same parts as a: %.5f)' % (a, e, a * e))
print('    a change of 1′ in the anomaly moves e by %.5f at a = 0.3871' % (solve_e(0.3871, merM + 1 / 60, r_mer) - solve_e(0.3871, merM, r_mer)))
json.dump(out, open('implied.json', 'w'), indent=1)
