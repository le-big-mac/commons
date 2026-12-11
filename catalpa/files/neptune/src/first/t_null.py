# t_null.py: two guards. (1) A world with NO unseen planet: what does the estimator say, and how large a gain in
# chi-square does noise alone give? (2) The one approximation (Uranus's own corrections taken out linearly):
# the refined answer for a planted case put through a full fit of nine unknowns.
import numpy as np, sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
from mach import *
from multiprocessing import Pool
S = None
def work(args):
    seed, fam = args
    z = np.random.default_rng(1000 + seed).standard_normal(len(S.yrs))
    r = search(S, z, fam)
    return np.degrees(r['pred']), r['chi0'] - r['chi2'], r['x'][4], r['x'][0]
if __name__ == '__main__':
    G = std_grid(); print(len(G), 'trial orbits in the grid'); ND = 160
    S = planted_setting(30.0, 0.0, 0.0, 10.0, 1e-9); S.load(G); prepare(S)
    print('a world with no planet: signal rms in sigma units', np.sqrt((S.yt**2).mean()))
    MARK = 329.7      # about where the real Neptune stood at 1847.0 (ecliptic of J2000), for the count "within 5 degrees by chance"
    with Pool(16) as pool:
        for fam in ('lv', 'free', 'bode', 'truec', 'truee'):
            t = time.time(); res = np.array(pool.map(work, [(k, fam) for k in range(ND)]))
            lon, gain, m, a = res.T
            sect = np.bincount((lon // 30).astype(int) % 12, minlength=12)
            off = np.abs((lon - MARK + 180) % 360 - 180)
            print(f'{fam:6s} {ND} draws: gain in chi2: median {np.median(gain):5.1f}, 90th {np.percentile(gain,90):5.1f}, 99th {np.percentile(gain,99):5.1f}, max {gain.max():5.1f}; mass median {np.median(m):.2f}, 90th {np.percentile(m,90):.2f}; '
                  f'within 5 deg of {MARK}: {np.mean(off<=5):.3f} (5/180 = 0.028), within 10: {np.mean(off<=10):.3f}; by 30-degree sector: {sect.tolist()}  [{time.time()-t:.0f} s]')
    # (2) the full fit
    from scipy.optimize import least_squares
    S = planted_setting(33.0, 0.08, 40.0, 250.0, 1.0); S.load(G); prepare(S)
    for fam in ('lv', 'bode'):
        r = search(S, None, fam)
        x = r['x']
        def fullres(q):
            st = S.st4.copy(); st[3, [0, 1, 3, 4]] += q[:4] * np.array([1e-6, 1e-6, 1e-9, 1e-9])
            mu = S.gm4[0] + q[8] * GMN
            ps = kepler_state(mu, np.array([q[4]]), np.array([q[5]]), np.array([q[6]]), np.array([q[7]]), S.t0, S.t0)[0]
            out = run(S.gm4, st, S.t0, np.concatenate([S.times, [S.tpred]]), np.concatenate([[q[8] * GMN], ps]), 'lon', 16.0)[0]
            th = run(S.gm4, S.st4, S.t0, S.times, DUMMY, 'lon', 16.0)[0][:, 0]
            d = (out[:-1, 0] - th + np.pi) % (2 * np.pi) - np.pi
            return S.w * (S.y - d * AS), out[-1, 1] % (2 * np.pi)
        alo, ahi, ehi = FAMILIES[fam]
        q0 = np.concatenate([np.zeros(4), x])
        lb = np.array([-np.inf] * 4 + [alo - 1e-7, -1e-7, -np.inf, -np.inf, 0]); ub = np.array([np.inf] * 4 + [ahi + 1e-7, ehi + 1e-7, np.inf, np.inf, MMAX])
        q0 = np.minimum(np.maximum(q0, lb + 1e-9), ub - 1e-9)
        f = least_squares(lambda q: fullres(q)[0], q0, bounds=(lb, ub), x_scale=np.array([10, 10, 10, 10, 1, 0.05, 0.5, 0.05, 1.0]), xtol=1e-10, ftol=1e-10, gtol=1e-10, diff_step=1e-5, max_nfev=400)
        pf = fullres(f.x)[1]
        print(f'case B, family {fam}: linear way chi2 {r["chi2"]:.3f}, predicted {np.degrees(r["pred"]):.2f}; full fit of nine unknowns chi2 {2*f.cost:.3f}, predicted {np.degrees(pf):.2f}; a {x[0]:.2f} and {f.x[4]:.2f}, e {x[1]:.3f} and {f.x[5]:.3f}, mass {x[4]:.3f} and {f.x[8]:.3f}')
