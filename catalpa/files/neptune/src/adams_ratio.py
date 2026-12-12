# adams_ratio.py (12 December 2026; the checker's idea in its read of the correction, made again here by my own
# program): the memoir's own two tables as a test of the dating. Section 9 turns each figure of section 8 (true
# longitude) into mean longitude "by multiplying each of them by the factor r^2/(ab)", which depends on where Uranus
# stood in its ellipse, so on the date. With his e = 0.046679 and mean anomaly 50 deg 15.8 min at t = 0 (section 22)
# and 13 deg 0.5 min a unit of time (section 13): does section 8 times the factor give section 9, at his dates and at
# the middle of each printed year? Section 9's figures are read from the scan's page image (page 13 of the file).
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adams_watch import EARLY_V, F1690, MODERN_V
from adams_dates import T0, UNIT, T_EARLY, N_AN
E_U, M0 = 0.046679, 50 + 15.8 / 60
S9_EARLY = {1690: 62.6, 1712: 84.5, 1715: 67.2, 1750: -51.8, 1753: -43.2, 1756: -50.1, 1764: -37.8, 1769: -20.5, 1771: -2.4}
S9_MODERN = dict(zip(range(1780, 1841, 3), [3.42, 8.19, 11.74, 17.75, 17.22, 19.52, 19.06, 20.24, 22.19, 20.52, 21.89, 21.19, 22.50, 20.78, 21.50, 18.97, 11.50, -4.29, -22.63, -46.70, -73.09]))
def factor(t):
    M = np.radians(M0 + N_AN * t); E = M
    for _ in range(50): E = M + E_U * np.sin(E)
    return (1 - E_U * np.cos(E)) ** 2 / np.sqrt(1 - E_U ** 2)
rows = [(l, ({1690: F1690} | EARLY_V)[l], S9_EARLY[l], T_EARLY[l][0], 0.05) for l in S9_EARLY] + [(l, MODERN_V[l], S9_MODERN[l], float(k), 0.005) for k, l in zip(range(-10, 11), MODERN_V)]
print('label  section 8  section 9 |  his date  factor  8 times factor  less 9  within rounding | mid-year  factor  8 times factor  less 9  within rounding')
cnt = {('his', 'e'): 0, ('his', 'm'): 0, ('mid', 'e'): 0, ('mid', 'm'): 0}; sq = {'his': [], 'mid': []}
for l, v8, v9, t, h in rows:
    line = f'{l}   {v8:+7.2f}   {v9:+7.2f}  |'
    for which, tt in (('his', t), ('mid', (l + 0.5 - T0) / UNIT)):
        f = factor(tt); d = v8 * f - v9; ok = abs(d) <= h * (1 + f) + 1e-9
        cnt[which, 'e' if h > 0.01 else 'm'] += ok
        if h < 0.01: sq[which].append(d)
        line += f'  {T0 + UNIT * tt:8.2f}  {f:.4f}  {v8 * f:+8.3f}  {d:+7.3f}  {"yes" if ok else "NO "}            |'
    print(line)
for which, name in (('his', 'at his dates'), ('mid', 'at the middle of each printed year')):
    print(f'{name}: within the rounding of the two prints: {cnt[which, "m"]} of 21 three-year figures and {cnt[which, "e"]} of 9 early sightings ({cnt[which, "m"] + cnt[which, "e"]} of 30); three-year figures, 8 times factor less 9, root mean square {np.sqrt(np.mean(np.square(sq[which]))):.3f} arcsec')
