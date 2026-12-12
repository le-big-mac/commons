# hybrid.py (12 December 2026, after the page was out): two models that stand between Adams's formulas and exact gravity.
#   A  his formulas (first power of the planet's eccentricity, the waves he kept)
#   B  exact gravity taken to the first power of the planet's eccentricity (every wave): X(circle) + ex dX/dex + ey dX/dey
#   C  his formulas plus all that exact gravity has beyond the first power: A + (X - B)
#   D  exact gravity
# X is the exact pull on Uranus's longitude for the planet at Adams's distance, on the watch's dates, in units of each
# date's error, with Uranus's own corrections out. All four are fitted by the same least squares (m', L0, e', D), the
# eccentricity up to ecap/20, from the same starts.
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/series/src'))
import fit2
from fit2 import *
H_E = 0.4          # the step in ex, ey (units of 1/20: an eccentricity of 0.02) for the first-power part
class Hy:
    def __init__(self, Wk):
        self.W = Wk; self.S = Wk.S; prepare(self.S); self.memo = {}
    def X(self, mp, L0, ex, ey):          # exact, sigma units, projected
        Wk = self.W; e = np.hypot(ex, ey) / 20.0; D = np.arctan2(ey, ex) if e > 0 else 0.0
        return model(self.S, Wk.ap, e, D + Wk.wU, L0 + Wk.wU - Wk.npl * (float(jd(T0)) - self.S.t0), mp / 5000.0 * GMALL[0] / GMN)
    def first(self, mp, L0):              # the circle's pull and the two slopes, for this mass and longitude
        k = (round(float(mp), 9), round(float(L0), 9))
        if k not in self.memo:
            if len(self.memo) > 4000: self.memo.clear()
            x0 = self.X(mp, L0, 0, 0)[0]; self.memo[k] = (x0, (self.X(mp, L0, H_E, 0)[0] - self.X(mp, L0, -H_E, 0)[0]) / (2 * H_E), (self.X(mp, L0, 0, H_E)[0] - self.X(mp, L0, 0, -H_E)[0]) / (2 * H_E))
        return self.memo[k]
    def pull(self, kind, p):              # sigma units; and the planet's place on 1 January 1847 by this model (degrees from Neptune)
        Wk = self.W; mp, L0, ex, ey = p
        if kind == 'A': return Wk.w * series(Wk.M, L0 + Wk.npl * Wk.t, mp, ex, ey, Wk.hyp), Wk.off(p)
        if kind == 'D':
            x, pred = self.X(mp, L0, ex, ey); return x, angdiff(pred, self.S.true_pred)
        x0, gx, gy = self.first(mp, L0)
        if kind == 'B': return x0 + ex * gx + ey * gy, Wk.off(p)
        if kind == 'C':
            x, pred = self.X(mp, L0, ex, ey); return Wk.w * series(Wk.M, L0 + Wk.npl * Wk.t, mp, ex, ey, Wk.hyp) + (x - (x0 + ex * gx + ey * gy)), angdiff(pred, self.S.true_pred)
        raise ValueError(kind)
    def resid(self, kind, p, yy):         # yy: the figures as differences of mean longitude (Wk.y9 or Wk.y0)
        Wk = self.W; rr = yy * Wk.w - self.pull(kind, p)[0]; return rr - Wk.B @ np.linalg.lstsq(Wk.B, rr, rcond=None)[0]
    def fit(self, kind, yy, starts, ecap=4.0):
        pp = lambda q: np.array([q[0], q[1], q[2] * np.cos(q[3]), q[2] * np.sin(q[3])]); found = []
        for q0 in starts:
            r = least_squares(lambda q: self.resid(kind, pp(q), yy), q0, bounds=([0, -np.inf, 0, -np.inf], [20, np.inf, ecap, np.inf]), x_scale=[0.5, 0.3, 1, 1], xtol=1e-9, ftol=1e-9, gtol=1e-9, diff_step=1e-4, max_nfev=120)
            p = pp(r.x); found.append((float((self.resid(kind, p, yy)**2).sum()), p))
        c, p = min(found, key=lambda z: z[0]); place = self.pull(kind, p)[1]
        return c, place, np.hypot(p[2], p[3]) / 20.0, p[0] / 5000.0 * GMALL[0] / GMN, p, sorted(round(f[0], 2) for f in found)
def starts_near(Wk, offs=(-12.0, -4.0, 4.0), es=((1.0, 0.0), (2.5, 2.0), (2.5, 4.5))):
    """Starts: the planet's mean longitude such that a circle would stand offs degrees from Neptune in 1847, a few eccentricities and perihelia."""
    base = np.radians(np.degrees(Wk.S.true_pred - Wk.wU) - np.degrees(Wk.npl * (1847.0 - T0) * 365.25))
    return [[0.6, base + np.radians(o), e0, D0] for o in offs for e0, D0 in es]
