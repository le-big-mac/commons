# hollows.py (AFTERWARDS): every hollow of the formulas' misfit on Adams's own figures (my weights), from 36 starts in the
# planet's longitude and 5 in its eccentricity; with the eccentricity free (each part up to 0.40) and held to 0.20 or less.
#   HYP=1|2 hollows.py -> out/hollows{HYP}.out
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import firm
from firm import *
HYP = firm.HYP; Wk = firm.Wm
def fit_e(Wk, yy, emax, starts=36):
    """Least squares with his series, the planet's eccentricity held to emax (in units of 1/20) or less: every hollow found."""
    found = []
    for L0 in np.radians(np.arange(0, 360, 360 / starts)):
        for e0, D0 in ((0.2, 0.0), (1.5, 0.0), (1.5, np.pi / 2), (1.5, np.pi), (1.5, 3 * np.pi / 2)):
            f = lambda q: Wk.resid([q[0], q[1], q[2] * np.cos(q[3]), q[2] * np.sin(q[3])], yy)
            r = least_squares(f, [0.5, L0, min(e0, emax), D0], bounds=([0, -np.inf, 0, -np.inf], [20, np.inf, emax, np.inf]), x_scale=[0.5, 0.3, 1, 1], xtol=1e-12, ftol=1e-12, gtol=1e-12)
            p = np.array([r.x[0], r.x[1], r.x[2] * np.cos(r.x[3]), r.x[2] * np.sin(r.x[3])]); found.append((float((Wk.resid(p, yy)**2).sum()), p))
    return sorted(found, key=lambda t: t[0])
def hollows(Wk, yy, emax):
    out_ = []
    for c, p in fit_e(Wk, yy, emax):
        lon, e, mN = Wk.place(p); off = angdiff(lon, Wk.S.true_pred)
        if mN < 0.02 or any(abs(angdiff(np.radians(off), np.radians(o[1]))) < 3.0 and abs(c - o[0]) < 0.5 for o in out_): continue
        out_.append((c, off, e, mN))
    return out_
if __name__ == '__main__':
    lines = [f"hypothesis {HYP} (a' = {Wk.ap:.2f}): the hollows of the formulas' misfit on his own figures, my weights (chi-square, the planet's place from Neptune, e, mass in Neptunes)"]
    for name, emax in (('eccentricity free (each part up to 0.40)', None), ('eccentricity 0.20 or less', 4.0)):
        if emax is None:
            H_ = []
            for L0 in np.radians(np.arange(0, 360, 10)):
                for ex0, ey0 in ((0, 0), (2, 0), (0, 2), (-2, 0), (0, -2)):
                    r = least_squares(lambda p: Wk.resid(p, Wk.y9), [0.5, L0, ex0, ey0], bounds=([0, -np.inf, -8, -8], [20, np.inf, 8, 8]), x_scale=[0.5, 0.3, 1, 1], xtol=1e-12, ftol=1e-12, gtol=1e-12)
                    c = float((Wk.resid(r.x, Wk.y9)**2).sum()); lon, e, mN = Wk.place(r.x); off = angdiff(lon, Wk.S.true_pred)
                    if mN < 0.02 or any(abs(angdiff(np.radians(off), np.radians(o[1]))) < 3.0 and abs(c - o[0]) < 0.5 for o in H_): continue
                    H_.append((c, off, e, mN))
            H_.sort()
        else: H_ = hollows(Wk, Wk.y9, emax)
        lines.append(f'  {name}: ' + '; '.join(f'{c:.2f} at {off:+.2f} (e {e:.3f}, mass {mN:.2f})' for c, off, e, mN in H_[:6]))
    open(os.path.expanduser(f'~/series/out/hollows{HYP}.out'), 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
