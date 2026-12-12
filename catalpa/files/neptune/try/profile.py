# profile.py: the data for the page to try. For each of three distances and each direction (every 2 degrees round the
# sky) the best-fitting orbit that puts the unseen planet in that direction on 1 January 1847, fitted to Adams's own
# 29 printed figures with the study's estimator: its misfit (chi-square), mass, eccentricity, and the planet's pull
# at the 29 dates after Uranus's own corrections are taken out (seconds of arc).
# 12 December 2026: the 29 figures now stand at ADAMS'S OWN DATES (his memoir, sections 13 and 23; adams_dates.py),
# not at the middle of each printed year; the table as first published is profile.midyear.tsv (profile.midyear.py).
#   out: profile.tsv, profile.out
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/neptune/src'))
import mach
from mach import *
from adams_watch import EARLY_V, MODERN_V
from adams_dates import his_setting
from scipy.optimize import least_squares
from multiprocessing import Pool
DIST = [('lv', 36.15), ('ad', 37.25), ('true', 30.07)]
STEP = 2.0
S = None; V = None; FAM = None
def work(Ldeg):
    L = np.radians(Ldeg)
    d = np.abs(angdiff(S.pred, L)); py = S.p @ V; m = py / S.pp; gain = py * py / S.pp
    ok = (d <= 1.5) & (m > 0) & (m < MMAX)
    best = None
    idx = np.where(ok)[0]
    starts = [np.concatenate([S.G[i], [m[i]]]) for i in idx[np.argsort(-gain[idx])][:4]]
    if not starts:      # no trial of positive mass points this way: a planet of no mass, anywhere on this line
        i = int(np.argmin(d)); starts = [np.concatenate([S.G[i], [1e-3]])]
    alo, ahi, ehi = mach.FAMILIES[FAM]
    for x0 in starts:
        x = np.array(x0, float); x[0] = alo; x[1] = min(max(x[1], 0.02), ehi); x[4] = max(x[4], 1e-4)
        def fun(p):
            y = x.copy(); y[1:] = p
            mod, pred = model(S, *y)
            return np.concatenate([V - mod, [angdiff(pred, L) / 0.01]])
        r = least_squares(fun, x[1:], bounds=([0.0, -np.inf, -np.inf, 0.0], [ehi, np.inf, np.inf, MMAX]), x_scale=[0.05, 0.5, 0.05, 1.0], xtol=1e-10, ftol=1e-10, gtol=1e-10, max_nfev=300, diff_step=1e-5)
        y = x.copy(); y[1:] = r.x; mod, pred = model(S, *y); chi = float((V - mod) @ (V - mod))
        if abs(angdiff(pred, L)) < 0.05 and (best is None or chi < best[0]): best = (chi, y, mod)
    if best is None: return Ldeg, float(V @ V), 0.0, 0.0, np.zeros(len(V))
    return Ldeg, best[0], best[1][4], best[1][1], best[2] / S.w
if __name__ == '__main__':
    set_truth_real()
    y = np.array(list(EARLY_V.values()) + list(MODERN_V.values()))
    rows = []; out = []; LABELS = list(EARLY_V) + list(MODERN_V)          # the columns keep the printed years as names
    for name, a in DIST:
        FAM = 'p' + name; mach.FAMILIES[FAM] = (a, a, 0.20)
        G = grid([a], [0, 0.025, 0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20], 24, 180)
        S, yh = his_setting('adams'); assert np.array_equal(y, yh); S.load(G); prepare(S); V = S.proj(S.w * y)
        if not rows: data = V / S.w; c0 = float(V @ V); truth = np.degrees(S.true_pred)
        with Pool(16) as pool: res = pool.map(work, list(np.arange(0, 360, STEP)))
        for Ldeg, chi, m, e, mod in res: rows.append((name, a, Ldeg, chi, m, e, mod))
        k = int(np.argmin([r[1] for r in res])); far = [r for r in res if r[1] >= c0 - 0.5]          # the best planet takes away less than half a unit of the misfit
        out.append(f'{name} (a = {a}): {len(res)} directions; the lowest misfit {res[k][1]:.1f} at {res[k][0]:.0f} deg ({(res[k][0]-truth+180)%360-180:+.1f} from the planet), mass {res[k][2]:.2f} Neptunes, e {res[k][3]:.3f}; directions where no planet helps (the misfit within half a unit of that with none): {len(far)}; where the best takes away less than a tenth of the misfit: {sum(1 for r in res if (c0 - r[1]) / c0 < 0.1)}; less than half: {sum(1 for r in res if (c0 - r[1]) / c0 < 0.5)}; the misfit within 1 of the lowest at: ' + ', '.join(f'{r[0]:.0f}' for r in res if r[1] <= res[k][1] + 1.0) + '; within 4 of the lowest: ' + ', '.join(f'{r[0]:.0f}' for r in res if r[1] <= res[k][1] + 4.0))
    with open('profile.tsv', 'w') as f:
        f.write('distance\ta\tdirection\tmisfit\tmass\te\t' + '\t'.join(f'y{l}' for l in LABELS) + '\n')
        for name, a, Ldeg, chi, m, e, mod in rows: f.write(f'{name}\t{a}\t{Ldeg:.0f}\t{chi:.2f}\t{m:.3f}\t{e:.3f}\t' + '\t'.join(f'{x:.2f}' for x in mod) + '\n')
    head = [f'the planet on 1 January 1847: {truth:.2f} deg (ecliptic of J2000); misfit with no planet: {c0:.0f}; the 29 figures after Uranus\'s own corrections (arcsec): ' + ' '.join(f'{x:+.1f}' for x in data), 'the dates of the 29 figures (years; Adams\'s own, from his memoir): ' + ' '.join(f'{t:.2f}' for t in S.yrs)]
    open('profile.out', 'w').write('\n'.join(head + out) + '\n'); print('\n'.join(head + out))
