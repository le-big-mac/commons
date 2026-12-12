# adams_series.py: Adams's own series for the pull of an unseen planet on Uranus's MEAN longitude, as his memoir prints
# them for his first hypothesis (the planet twice as far from the Sun as Uranus; section 12, page 9), and a least-squares
# fit with them. This is NOT his elimination by hand (sections 14 to 30); it is his MODEL, fitted by least squares.
#   the planet's mass m' in units of 1/5000 of the Sun's; its eccentricity e' in units of 1/20
#   M  = Uranus's mean anomaly;  L = the planet's mean longitude less Uranus's perihelion;  D = the planet's perihelion less Uranus's
#   pull on the mean longitude (seconds) =
#     m' [ -36.99 sin(M-L) + 58.97 sin 2(M-L) + (5.80+0.57) sin 3(M-L) + 2.06 sin L + 31.25 sin(M-2L) + 48.55 sin(2M-3L) ]
#   + m'e' [ -4.30 sin(L-D) - 12.14 sin(M-2L+D) - 93.01 sin(2M-3L+D) - 1.08 sin(3(M-L)+D) ]
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src')); sys.path.insert(0, os.path.expanduser('~/neptune/src'))
from machg import *
from scipy.optimize import least_squares
T0, UNIT = 1810.328, 3.0362                      # his epoch and unit of time (section 13)
# his printed coefficients: first hypothesis (a/a' = sin 30 deg = 0.5; section 12) and second (sin 31 deg = 0.515; section 33)
#        sin(M-L)  sin2(M-L)  sin3(M-L) (with the term of two dimensions)  sin L   sin(M-2L)  sin(2M-3L) | e' sin(L-D)  e' sin(M-2L+D)  e' sin(2M-3L+D)  e' sin(3(M-L)+D)
COEF = {1: (-36.99, 58.97, 5.80 + 0.57, 2.06, 31.25, 48.55, -4.30, -12.14, -93.01, -1.08),
        2: (-42.33, 76.55, 7.25 + 0.40, 2.34, 41.72, 33.93, -4.74, -16.47, -63.41, -0.74)}
RATIO = {1: np.sin(np.radians(30.0)), 2: np.sin(np.radians(31.0))}
def series(M, L, mp, ex, ey, hyp=1):
    """ex, ey = e' cos D, e' sin D (e' in his units of 1/20). Returns the pull on the mean longitude, seconds."""
    c = COEF[hyp]; th = M - L
    a0 = c[0] * np.sin(th) + c[1] * np.sin(2 * th) + c[2] * np.sin(3 * th) + c[3] * np.sin(L) + c[4] * np.sin(M - 2 * L) + c[5] * np.sin(2 * M - 3 * L)
    def part(k, arg, sgn):          # k * e' * sin(arg + sgn*D) = k * (ex sin arg + sgn * ey cos arg)
        return k * (ex * np.sin(arg) + sgn * ey * np.cos(arg))
    a1 = part(c[6], L, -1) + part(c[7], M - 2 * L, +1) + part(c[8], 2 * M - 3 * L, +1) + part(c[9], 3 * th, +1)
    return mp * (a0 + a1)
def mean_uranus(gm4, st4, t0, yrs):
    """The fixed ellipse that Uranus (carried by Sun, Jupiter and Saturn alone) follows most closely over the years given:
    a, e, perihelion, mean longitude at 1810.328 (radians, J2000), and its mean motion (radians a day)."""
    tt = jd(yrs); clear_earth(); W = run(gm4, st4, t0, tt, DUMMY, 'state', 8.0)[0]; xy = W[:, 3, :2] - W[:, 0, :2]; mu = gm4[0] + gm4[3]
    def f(x):
        a, ex, ey, l = x; e = np.hypot(ex, ey); w = np.arctan2(ey, ex)
        return np.concatenate([(kepler_state(mu, np.array([a]), np.array([e]), np.array([w]), np.array([l]), float(jd(T0)), float(t))[0][:2] - p) for t, p in zip(tt, xy)])
    r = least_squares(f, [19.2, -0.046, 0.01, 3.0], x_scale=[1, 0.05, 0.05, 0.1], xtol=1e-13, ftol=1e-13, gtol=1e-13)
    if r.cost > 1: r = least_squares(f, [19.2, -0.046, 0.01, 0.0], x_scale=[1, 0.05, 0.05, 0.1], xtol=1e-13, ftol=1e-13, gtol=1e-13)
    a, ex, ey, l = r.x; return a, np.hypot(ex, ey), np.arctan2(ey, ex), l, np.sqrt(mu / a**3), np.sqrt(2 * r.cost / len(tt))
def kep_true(M, e):
    E = M + e * np.sin(M)
    for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)), (1 - e * np.cos(E))
