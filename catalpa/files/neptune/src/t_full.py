# t_full.py: the one approximation of the estimator (Uranus's own four corrections taken out linearly) against a fit
# of nine unknowns with nothing taken out, on the planted planet B (33 au, e 0.08, one mass), for two families,
# at two shifts, without noise and with noise draw 0.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mach import *
from scipy.optimize import least_squares
set_truth_planted(33, 0.08, 40, 269.8, 1)
G = std_grid()
for shift in (0.0, 60.0):
    s = make_setting(shift, 'adams'); s.load(G); prepare(s)
    th = run(s.gm4, s.st4, s.t0, s.times, DUMMY, 'lon', HTRIAL)[0][:, 0]
    for draw in (-1, 0):
        z = None if draw < 0 else np.random.default_rng([20261211, draw]).standard_normal(NSLOT)
        v = data_vector(s, z)
        yobs = s.y + (0 if z is None else z[s.slots] / s.w)
        for fam in ('lv36', 'bode', 'free'):
            r = search(s, v, fam); x = r['x']
            alo, ahi, ehi = FAMILIES[fam]
            def fullres(q):
                st = s.st4.copy(); st[3, [0, 1, 3, 4]] += q[:4] * np.array([1e-6, 1e-6, 1e-9, 1e-9])
                ps = kepler_state(s.gm4[0] + q[8] * GMN, np.array([q[4]]), np.array([q[5]]), np.array([q[6]]), np.array([q[7]]), s.t0, s.t0)[0]
                o = run(s.gm4, st, s.t0, np.concatenate([s.times, [s.tpred]]), np.concatenate([[q[8] * GMN], ps]), 'lon', HTRIAL)[0]
                d = (o[:-1, 0] - th + np.pi) % (2 * np.pi) - np.pi
                return s.w * (yobs - d * AS), o[-1, 1] % (2 * np.pi)
            q0 = np.concatenate([np.zeros(4), x])
            lb = np.array([-np.inf] * 4 + [alo - 1e-7, -1e-7, -np.inf, -np.inf, 0]); ub = np.array([np.inf] * 4 + [ahi + 1e-7, ehi + 1e-7, np.inf, np.inf, MMAX])
            q0 = np.minimum(np.maximum(q0, lb + 1e-9), ub - 1e-9)
            f = least_squares(lambda q: fullres(q)[0], q0, bounds=(lb, ub), x_scale=np.array([10, 10, 10, 10, 1, 0.05, 0.5, 0.05, 1.0]), xtol=1e-10, ftol=1e-10, gtol=1e-10, diff_step=1e-5, max_nfev=600)
            pf = fullres(f.x)[1]
            print(f'shift {shift:g}, {"no noise" if draw < 0 else "draw 0  "}, {fam:5s}: linear way chi2 {r["chi2"]:9.3f}, place {np.degrees(r["pred"]):8.3f} | nine unknowns chi2 {2*f.cost:9.3f}, place {np.degrees(pf):8.3f} | places differ by {abs(angdiff(r["pred"], pf)):.3f} deg; a {x[0]:.2f}/{f.x[4]:.2f}, e {x[1]:.3f}/{f.x[5]:.3f}, mass {x[4]:.3f}/{f.x[8]:.3f}')
