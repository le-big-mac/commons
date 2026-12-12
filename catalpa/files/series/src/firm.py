# firm.py (AFTERWARDS; on no sheet): how firm is the answer of Adams's series on his own figures (+3.50 degrees)?
#   (a) the misfit along the planet's place: the best series solution that puts the planet exactly at each place, on his
#       figures and on a faultless watch; and the same by exact gravity at the same distance
#   (b) the early figures weighed otherwise, left out, and with Flamsteed's 1690
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adams_series import *
from adams_dates import T_EARLY
from adams_watch import EARLY_V, MODERN_V, F1690
from multiprocessing import Pool
def out(s=''): print(s, flush=True)
S9_EARLY = {1690: 62.6, 1712: 84.5, 1715: 67.2, 1750: -51.8, 1753: -43.2, 1756: -50.1, 1764: -37.8, 1769: -20.5, 1771: -2.4}
S9_MODERN = [3.42, 8.19, 11.74, 17.75, 17.22, 19.52, 19.06, 20.24, 22.19, 20.52, 21.89, 21.19, 22.50, 20.78, 21.50, 18.97, 11.50, -4.29, -22.63, -46.70, -73.09]
set_truth_real(); clear_earth()
class W:          # one watch: dates, errors, his figures (mean longitude), a faultless watch (mean longitude)
    def __init__(self, labs, early_sig, hyp=1):
        self.yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in labs] + [T0 + UNIT * k for k in range(-10, 11)]); self.sig = np.r_[np.full(len(labs), early_sig), np.full(21, 1.5)]; self.ne = len(labs)
        self.S = setting_g(self.yrs, self.sig); S = self.S
        self.aU, self.eU, self.wU, self.lU, self.nU, _ = mean_uranus(S.gm4, S.st4, S.t0, np.arange(1690.0, 1848.0, 2.0))
        self.t = (self.yrs - T0) * 365.25; self.M = (self.lU - self.wU) + self.nU * self.t; self.hyp = hyp; self.ap = self.aU / RATIO[hyp]; self.npl = np.sqrt(S.gm4[0] / self.ap**3)
        _, r_a = kep_true(self.M, self.eU); self.fac = r_a**2 / np.sqrt(1 - self.eU**2); self.w = 1.0 / (self.sig * self.fac)
        self.y9 = np.array([S9_EARLY[l] for l in labs] + S9_MODERN); self.y0 = S.y * self.fac
        self.B = np.column_stack([np.ones(len(self.t)), self.t / 36525.0, np.cos(self.M), np.sin(self.M)]) * self.w[:, None]
        self.y8 = np.array([F1690 if l == 1690 else EARLY_V[l] for l in labs] + list(MODERN_V.values()))
    def resid(self, p, yy):
        mp, L0, ex, ey = p; rr = (yy - series(self.M, L0 + self.npl * self.t, mp, ex, ey, self.hyp)) * self.w; return rr - self.B @ np.linalg.lstsq(self.B, rr, rcond=None)[0]
    def place(self, p, year=1847.0):
        mp, L0, ex, ey = p; e = np.hypot(ex, ey) / 20.0; D = np.arctan2(ey, ex); f, _ = kep_true(L0 + self.npl * (year - T0) * 365.25 - D, e); return (f + D + self.wU) % (2 * np.pi), e, mp / 5000.0 * GMALL[0] / GMN
    def fit(self, yy, target=None, emax=8.0):
        """Least squares with his series; target: the planet's place (degrees from Neptune) held, or None."""
        best = None
        for L0 in np.radians(np.arange(0, 360, 20)) if target is None else np.radians(np.degrees(self.S.true_pred - self.wU) + target + np.arange(-30, 31, 15) - np.degrees(self.npl * (1847.0 - T0) * 365.25)):
            def f(p):
                r = self.resid(p, yy)
                return r if target is None else np.concatenate([r, [(angdiff(self.place(p)[0], self.S.true_pred) - target) / 0.005]])
            r = least_squares(f, [0.5, L0, 0.0, 0.0], bounds=([0, -np.inf, -emax, -emax], [20, np.inf, emax, emax]), x_scale=[0.5, 0.3, 1, 1], xtol=1e-12, ftol=1e-12, gtol=1e-12)
            c = float((self.resid(r.x, yy)**2).sum())
            if (target is None or abs(angdiff(self.place(r.x)[0], self.S.true_pred) - target) < 0.03) and (best is None or c < best[0]): best = (c, r.x)
        return best
HYP = int(os.environ.get('HYP', 1)); Wm = W(list(EARLY_V), 7.0, HYP)
def prof(args):
    kind, tg = args; b = Wm.fit(Wm.y9 if kind == 'his' else Wm.y0, target=tg)
    return kind, tg, (b[0], Wm.place(b[1])[1], Wm.place(b[1])[2]) if b else None
if __name__ == '__main__':
    TG = list(range(-24, 25, 2))
    with Pool(14) as pool: R = {(k, tg): v for k, tg, v in pool.map(prof, [(k, tg) for k in ('his', 'made') for tg in TG])}
    b = Wm.fit(Wm.y9); b0 = Wm.fit(Wm.y0)
    out(f'Adams\'s series of his hypothesis {HYP} (a\' = {Wm.ap:.2f})'); out(f'(a) his series, least squares: his figures chi-square {b[0]:.2f} at {angdiff(Wm.place(b[1])[0], Wm.S.true_pred):+.2f}; a faultless watch {b0[0]:.2f} at {angdiff(Wm.place(b0[1])[0], Wm.S.true_pred):+.2f}')
    out('    the planet held at a place (degrees from Neptune): chi-square, e, mass on his figures | on a faultless watch')
    for tg in TG:
        h, m = R['his', tg], R['made', tg]
        out(f'    {tg:+4d}   ' + (f'{h[0]:7.2f}  {h[1]:.3f}  {h[2]:5.2f}' if h else '   none') + '  |  ' + (f'{m[0]:7.2f}  {m[1]:.3f}  {m[2]:5.2f}' if m else '   none'))
    # exact gravity along the place, the same distance, his figures
    sys.path.insert(0, os.path.expanduser('~/leverrier/after')); import looks2
    S = Wm.S; ap = Wm.ap; S.load(grid([ap], [0, 0.025, 0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20], 24, 360)); prepare(S); looks2.S = S; v = S.proj(S.w * Wm.y8)
    def ex_at(args):
        vv, a, off = args; L = S.true_pred + np.radians(off); best = None
        d = np.abs(angdiff(S.pred, L)); py = S.p @ vv; m = py / S.pp; gain = py * py / S.pp; ok = (d <= 1.5) & (m > 0) & (m < MMAX); idx = np.where(ok)[0]
        for x0 in [np.concatenate([S.G[i], [m[i]]]) for i in idx[np.argsort(-gain[idx])][:6]]:
            x = np.array(x0, float); x[0] = a; x[1] = min(max(x[1], 0.02), 0.20); x[4] = max(x[4], 1e-4)
            def fun(p):
                yv = x.copy(); yv[1:] = p; mod, pred = model(S, *yv); return np.concatenate([vv - mod, [angdiff(pred, L) / 0.005]])
            r = least_squares(fun, x[1:], bounds=([0.0, -np.inf, -np.inf, 0.0], [0.20, np.inf, np.inf, MMAX]), x_scale=[0.05, 0.5, 0.05, 1.0], xtol=1e-10, ftol=1e-10, gtol=1e-10, max_nfev=400, diff_step=1e-5)
            yv = x.copy(); yv[1:] = r.x; mod, pred = model(S, *yv); chi = float((vv - mod) @ (vv - mod))
            if abs(angdiff(pred, L)) < 0.03 and (best is None or chi < best[0]): best = (chi, yv)
        return best
    out('    exact gravity, the same distance (e up to 0.20), his figures, the planet held at a place: ' + '; '.join(f'{tg:+d}: {ex_at((v, ap, float(tg)))[0]:.1f}' for tg in (-16, -12, -8, -6, -4, -2, 0, 2, 4, 8)))
    out('(b) his series, least squares, his figures, the early figures weighed otherwise (seconds): the planet, e, mass, chi-square | exact gravity at the same distance (e to 0.20)')
    for name, labs, es in (('7 (as above)', list(EARLY_V), 7.0), ('3.5', list(EARLY_V), 3.5), ('14', list(EARLY_V), 14.0), ('28', list(EARLY_V), 28.0), ('left out', [], 7.0), ('7, with Flamsteed\'s 1690', [1690] + list(EARLY_V), 7.0)):
        Wk = W(labs, es, HYP); bb = Wk.fit(Wk.y9); lon, e, mN = Wk.place(bb[1])
        Sk = Wk.S; mach.FAMILIES['a2'] = (Wk.ap, Wk.ap, 0.20); Sk.load(grid([Wk.ap], [0, 0.05, 0.10, 0.15, 0.20], 12, 120)); prepare(Sk); x = search(Sk, Sk.proj(Sk.w * Wk.y8), 'a2', 12)
        out(f'    {name:28s} {angdiff(lon, Sk.true_pred):+7.2f}  {e:.3f}  {mN:5.2f}  {bb[0]:7.2f} | {angdiff(x["pred"], Sk.true_pred):+7.2f}  {x["x"][1]:.3f}  {x["x"][4]:5.2f}  {x["chi2"]:7.2f}')
