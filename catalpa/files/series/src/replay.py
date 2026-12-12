# replay.py (AFTERWARDS): Adams's own sections 49 to 52 made again from his printed numbers, row by row, and my typing
# of his formulas (adams_series.py) held to his own table of the planet's action at each of his 29 dates.
#   replay.py -> out/replay.out
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adams_series import series, COEF
sys.path.insert(0, os.path.expanduser('~/neptune/src'))
from adams_dates import T_EARLY
H = os.path.expanduser; dm = lambda d, m=0.0: np.radians(d + m / 60.0) if d >= 0 else -np.radians(-d + m / 60.0)
T = np.array([[float(x) for x in l.split('\t')] for l in open(H('~/series/data/sec51.tsv')) if l[0].isdigit()])
S9 = np.array([84.5, 67.2, -51.8, -43.2, -50.1, -37.8, -20.5, -2.4, 3.42, 8.19, 11.74, 17.75, 17.22, 19.52, 19.06, 20.24, 22.19, 20.52, 21.89, 21.19, 22.50, 20.78, 21.50, 18.97, 11.50, -4.29, -22.63, -46.70, -73.09])   # his section 9
yrs = T[:, 0].astype(int); t = np.array([T_EARLY[y][0] for y in yrs[:8]] + list(range(-10, 11)), float)
# his printed constants. Sections 10, 13, 22: Uranus's mean anomaly at the epoch 50 deg 15.8 min, its change in a unit 13 deg 0.5 min, e 0.046679
BETA, NA, EU = dm(50, 15.8), dm(13, 0.5), 0.046679
P = {1: dict(n=dm(13, 0.6), n1=dm(4, 36.0), theta=dm(-51, 30), ep=3.2206, betap=dm(262, 28), mp=0.82816, ur=(-49.77, -0.702, -130.69, 222.38, 1.02, 2.83),
             hk=((23.98, -19.07), (-47.58, -11.00), (-1.93, -7.64)), pq=((9.93, -8.31), (-8.51, -55.36), (224.90, -171.63))),
     2: dict(n=dm(13, 0.6), n1=dm(4, 48.5), theta=dm(-46, 55), ep=2.4123, betap=dm(279, 14), mp=0.75017, ur=(-43.23, -0.5417, 1.77, 123.98, 1.13, 0.91),
             hk=((23.19, -21.69), (-57.30, -3.83), (-3.40, -5.76)), pq=((6.52, -7.34), (-11.62, -54.39), (104.21, -82.39)))}
out = []; rms = lambda v: float(np.sqrt((np.asarray(v)**2).mean()))
out.append("Adams's sections 49 to 52 made again from his printed numbers (seconds of arc; 8 old sightings, then 21 three-year figures)")
for h in (1, 2):
    p = P[h]; u, pl, tot, res = (T[:, 1 + 4 * (h - 1) + k] for k in range(4)); n, n1 = p['n'], p['n1']
    a1 = np.abs(u + pl - tot); a2 = np.abs(S9 - tot - res)
    out.append(f'hypothesis {h}:')
    out.append(f'  (a) his table\'s own sums: first part + second part against his printed sum, largest difference {a1.max():.2f}; his figures of section 9 less the sum against his printed leftover, largest {a2.max():.2f}')
    assert a1.max() < 0.11 and a2.max() < 0.11
    de, dn, dx1, dy1, dx2, dy2 = p['ur']
    tie = (0.007460 * dx1 + 0.008974 * dy1, -0.008974 * dx1 + 0.007460 * dy1)
    U = de + dn * t + dx1 * np.cos(NA * t) + dy1 * np.sin(NA * t) + dx2 * np.cos(2 * NA * t) + dy2 * np.sin(2 * NA * t)
    U0 = U - dx2 * np.cos(2 * NA * t) - dy2 * np.sin(2 * NA * t)
    out.append(f'  (b) Uranus\'s part from his six corrections of section 50, against his first column: rms difference early {rms((U - u)[:8]):.2f}, three-year {rms((U - u)[8:]):.3f}, largest {np.abs(U - u).max():.2f}; '
               f'without his two tied terms (cos 2nt, sin 2nt): {rms((U0 - u)[:8]):.2f}, {rms((U0 - u)[8:]):.3f}, largest {np.abs(U0 - u).max():.2f}; the tie of his section 22 gives {tie[0]:.2f} and {tie[1]:.2f} where he prints {dx2:.2f} and {dy2:.2f}; '
               f'the two tied terms together run from {(U - U0).min():+.2f} to {(U - U0).max():+.2f} over his dates')
    fr = [n - n1, 2 * (n - n1), 3 * (n - n1), n1, n - 2 * n1, 2 * n - 3 * n1]; amp = list(p['hk']) + list(p['pq'])
    A = sum(c * np.cos(w * t) + s * np.sin(w * t) for (c, s), w in zip(amp, fr))
    out.append(f'  (c) the planet\'s part from his twelve numbers of section 49 and his six rates, against his second column: rms difference early {rms((A - pl)[:8]):.2f}, three-year {rms((A - pl)[8:]):.3f}, largest {np.abs(A - pl).max():.2f}')
    # my typing of his formulas, at his printed planet: M Uranus's mean anomaly, L the planet's mean longitude less Uranus's perihelion, D its perihelion less Uranus's
    M = BETA + NA * t; L = BETA - p['theta'] + n1 * t; D = BETA - p['betap']
    mine = series(M, L, p['mp'], p['ep'] * np.cos(D), p['ep'] * np.sin(D), h)
    d = mine - pl; X = np.column_stack([np.ones(29), t, np.cos(NA * t), np.sin(NA * t)]); d4 = d - X @ np.linalg.lstsq(X, d, rcond=None)[0]
    out.append(f'  (d) the planet\'s part from my typing of his formulas (sections 12 and 33) at his printed planet (m\' {p["mp"]}, theta {np.degrees(p["theta"]):.2f}, e\' {p["ep"]}, beta\' {np.degrees(p["betap"]):.2f}), against his second column: '
               f'rms difference early {rms(d[:8]):.2f}, three-year {rms(d[8:]):.3f}, largest {np.abs(d).max():.2f} (his column runs from {pl.min():+.1f} to {pl.max():+.1f}); '
               f'after a constant, a rate and Uranus\'s two waves are taken from the difference: early {rms(d4[:8]):.2f}, three-year {rms(d4[8:]):.3f}, largest {np.abs(d4).max():.2f}')
    r = S9 - (U + mine)
    out.append(f'  (e) his figures less (his corrections of Uranus + my typing of his formulas), against his printed leftovers of section 52: rms difference early {rms((r - res)[:8]):.2f}, three-year {rms((r - res)[8:]):.3f}, largest {np.abs(r - res).max():.2f}; '
               f'his printed leftovers: rms early {rms(res[:8]):.2f}, three-year {rms(res[8:]):.2f}; mine: {rms(r[:8]):.2f}, {rms(r[8:]):.2f}; '
               f'chi-square of his printed leftovers at 7 and 1.5 seconds (in true longitude, by my factor): see fit2')
open(H('~/series/out/replay.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
