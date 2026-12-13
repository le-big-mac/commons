# first.py (13 December 2026): Le Verrier's kind of solution, emulated. The unseen planet's pull on Uranus's geocentric
# longitude taken to the FIRST POWER of the planet's eccentricity, as his theory took it: for a planet at distance a with
# mean longitude lam at the epoch (1800), the pull is  m * X0 + (m e cos w) * GX + (m e sin w) * GY,  where X0 is the exact
# pull of a circular planet of one Neptune mass and GX, GY its exact slopes in e cos w and e sin w at e = 0 (all by the
# integrator, at the watch's dates, in units of each row's error, with Uranus's own four corrections taken out). For a
# given a and lam the three unknowns m, m e cos w, m e sin w are then found by linear least squares, as he found his
# m', m'h', m'l'; a and lam are searched. This is his METHOD's shape, not his arithmetic: his series, his 33 mean
# conditions, his whole-number multipliers and his second-degree fits in two auxiliary variables are not copied.
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src'))
import watch
from watch import *
H_E = 0.02          # the step in the eccentricity for the slopes
class First:
    def __init__(self, S):
        self.S = S; prepare(S); self.memo = {}
    def cols(self, a, lam):
        k = (round(float(a), 6), round(float(lam) % (2 * np.pi), 9))
        if k not in self.memo:
            S = self.S; m = lambda e, w: model(S, a, e, w, lam, 1.0)[0]
            x0 = m(0.0, 0.0); gx = (m(H_E, 0.0) - m(H_E, np.pi)) / (2 * H_E); gy = (m(H_E, np.pi / 2) - m(H_E, -np.pi / 2)) / (2 * H_E)
            self.memo[k] = np.column_stack([x0, gx, gy])
        return self.memo[k]
    def at(self, v, a, lam, ecap=None):
        """The least squares at this a and lam: chi-square, mass (Neptunes), e, w (radians). With ecap, the eccentricity is held to it (the best on the circle of that size, if the free answer lies outside)."""
        C = self.cols(a, lam); c, *_ = np.linalg.lstsq(C, v, rcond=None); m = c[0]
        if m <= 0: return np.inf, m, np.nan, np.nan
        e = np.hypot(c[1], c[2]) / m; w = np.arctan2(c[2], c[1])
        if ecap is not None and e > ecap:
            best = (np.inf, 0, 0, 0)
            for ww in np.radians(np.arange(0, 360, 2.0)):
                u = C[:, 0] + ecap * (np.cos(ww) * C[:, 1] + np.sin(ww) * C[:, 2]); mm = float(u @ v) / float(u @ u)
                if mm > 0:
                    ch = float(((v - mm * u) ** 2).sum())
                    if ch < best[0]: best = (ch, mm, ecap, ww)
            return best
        return float(((v - C @ c) ** 2).sum()), float(m), float(e), float(w)
    def best(self, v, a, ecap=None, step=3.0):
        """The best mean longitude at distance a: a scan round the circle, then a finer one about the best."""
        L = np.radians(np.arange(0.0, 360.0, step)); r = [self.at(v, a, l, ecap) for l in L]; i = int(np.argmin([x[0] for x in r])); sc = [(L[j], r[j][0]) for j in range(len(L))]
        for d in (step / 6.0, step / 36.0):
            LL = L[i] + np.radians(np.arange(-6, 7) * d) if d == step / 6.0 else lam + np.radians(np.arange(-6, 7) * d); rr = [self.at(v, a, l, ecap) for l in LL]; j = int(np.argmin([x[0] for x in rr])); lam = LL[j]; res = rr[j]
        return dict(a=a, lam=float(lam % (2 * np.pi)), chi2=res[0], m=res[1], e=res[2], w=res[3], scan=sc)
    def place(self, r, exact=True):
        """Where that planet stands on 1 January 1847: by its ellipse alone (as he reckoned his), and by exact gravity from the same elements at the epoch."""
        S = self.S; mu = S.gm4[0] + r['m'] * GMN
        st = kepler_state(mu, np.array([r['a']]), np.array([min(r['e'], 0.95)]), np.array([r['w']]), np.array([r['lam']]), S.t0, S.tpred)[0]; two = float(np.arctan2(st[1], st[0]) % (2 * np.pi))
        ex = model(S, r['a'], min(r['e'], 0.95), r['w'], r['lam'], r['m'])[1] if exact else np.nan
        return angdiff(two, S.true_pred), (angdiff(ex, S.true_pred) if exact else np.nan)
def lv_planet(S):
    """Le Verrier's printed planet as elements at the epoch of the setting (1800), J2000 equinox: from run_lv.lv_orbit (elements on 1 January 1847), carried back along its own ellipse."""
    import run_lv
    ep, lam, a_, e_, vp_, mN = run_lv.lv_orbit(); mu = S.gm4[0] + mN * GMN; n = np.sqrt(mu / a_ ** 3)          # radians a day
    return a_, e_, np.radians(vp_), float((np.radians(lam) - n * (jd(ep) - S.t0)) % (2 * np.pi)), mN
