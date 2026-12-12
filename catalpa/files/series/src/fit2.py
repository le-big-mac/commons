# fit2.py (AFTERWARDS; 12 December 2026, after a fresh reader of the draft page found that my copy of Adams's method left
# out the two terms he ties to Uranus's corrections, his sections 10 and 22): the fit by his formulas with Uranus corrected
# as he corrects it: a constant, a rate, and the two waves of the mean anomaly M each with its tied wave of 2M,
#     cos M + (e/4) cos 2M   and   sin M + (e/4) sin 2M      (e: Uranus's eccentricity),
# which in his own letters is cos nt dx1 + sin nt dy1 + cos 2nt dx2 + sin 2nt dy2 with dx2, dy2 tied to dx1, dy1 by
# 0.007460 and 0.008974 (replay.py holds this to his printed table). firm.py's class W is the copy without the tie.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('HYP', '1')
import firm
from firm import *
E_STARTS = ((0.2, 0.0), (1.5, 0.0), (1.5, np.pi / 2), (1.5, np.pi), (1.5, 3 * np.pi / 2))
class W2(firm.W):
    def __init__(self, labs, early_sig, hyp=1, tied=True):
        super().__init__(labs, early_sig, hyp); self.tied = tied; k = self.eU / 4 if tied else 0.0
        self.B = np.column_stack([np.ones(len(self.t)), self.t / 36525.0, np.cos(self.M) + k * np.cos(2 * self.M), np.sin(self.M) + k * np.sin(2 * self.M)]) * self.w[:, None]
    def chi(self, p, yy): return float((self.resid(p, yy)**2).sum())
    def off(self, p): return angdiff(self.place(p)[0], self.S.true_pred)
    def left(self, p, yy):          # leftovers in seconds of true longitude: rms of the early ones, of the three-year ones
        r = self.resid(p, yy) / self.w / self.fac; return float(np.sqrt((r[:self.ne]**2).mean())) if self.ne else float('nan'), float(np.sqrt((r[self.ne:]**2).mean()))
    def fits(self, yy, target=None, ecap=4.0, starts=18):
        """Every solution found by least squares from many starts, lowest first: (chi-square, p = [m', L0, ex, ey]).
        ecap: the planet's eccentricity may not pass ecap/20. target: the planet's place (degrees from Neptune) held."""
        L0s = np.radians(np.arange(0, 360, 360 / starts)) if target is None else np.radians(np.degrees(self.S.true_pred - self.wU) + target + np.arange(-30, 31, 15) - np.degrees(self.npl * (1847.0 - T0) * 365.25))
        pp = lambda q: np.array([q[0], q[1], q[2] * np.cos(q[3]), q[2] * np.sin(q[3])]); found = []
        for L0 in L0s:
            for e0, D0 in E_STARTS:
                def f(q):
                    p = pp(q); r = self.resid(p, yy)
                    return r if target is None else np.concatenate([r, [(self.off(p) - target) / 0.005]])
                r = least_squares(f, [0.5, L0, min(e0, ecap), D0], bounds=([0, -np.inf, 0, -np.inf], [20, np.inf, ecap, np.inf]), x_scale=[0.5, 0.3, 1, 1], xtol=1e-12, ftol=1e-12, gtol=1e-12)
                p = pp(r.x)
                if target is None or abs(self.off(p) - target) < 0.03: found.append((self.chi(p, yy), p))
        return sorted(found, key=lambda z: z[0])
    def fit(self, yy, target=None, ecap=4.0, starts=18):
        f = self.fits(yy, target, ecap, starts); return f[0] if f else None
    def hollows(self, yy, ecap=4.0, starts=36):
        out_ = []
        for c, p in self.fits(yy, None, ecap, starts):
            lon, e, mN = self.place(p); off = self.off(p)
            if mN < 0.02 or any(abs(angdiff(np.radians(off), np.radians(o[1]))) < 3.0 and abs(c - o[0]) < 0.5 for o in out_): continue
            out_.append((c, off, e, mN))
        return out_
OWN = {1: dict(lam=325 + 7 / 60, vp=315 + 57 / 60, e=0.16103, m=0.0001656), 2: dict(lam=323 + 2 / 60, vp=299 + 11 / 60, e=0.120615, m=0.00015003)}          # his sections 31 and 48
def prec(year):
    T = (year - 2000.0) / 100.0; return -(5028.796195 * T + 1.1054348 * T * T) / 3600.0
EP = 2000.0 + (2395575.5 - J2000) / 365.25          # 6 October 1846
def his_p(Wk, hyp):
    """Adams's own printed planet as the four numbers of the fit (from his elements of 6 October 1846), as in own.py."""
    o = OWN[hyp]; p0 = prec(EP); L_ep = np.radians(o['lam'] + p0) - Wk.wU; L0 = L_ep - Wk.npl * (EP - T0) * 365.25; D = np.radians(o['vp'] + p0) - Wk.wU
    return np.array([o['m'] * 5000.0, L0, 20 * o['e'] * np.cos(D), 20 * o['e'] * np.sin(D)])
