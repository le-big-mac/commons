# looks2.py (AFTERWARDS; on no sheet): three looks the checker made in its read of the draft page (check-self-31), made
# again here by my own program before they are told.
#   looks2.py H   at his distance: the best orbit that puts the planet EXACTLY at a given place (his printed place; 5.76
#                 behind; 10.94 behind), and his shape held, on the whole watch, the modern rows alone, without 1690,
#                 and with the old sightings at 14 seconds
#   looks2.py I   Adams's figures at Adams's distance with Adams's printed shape held
#   looks2.py J   do neighbouring figures stand together? Adams's 21 three-year figures and Le Verrier's modern rows,
#                 against vectors of independent errors
import numpy as np, sys, os
sys.path.insert(0, os.path.expanduser('~/leverrier/src')); sys.path.insert(0, os.path.expanduser('~/neptune/src')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_lv, watch, looks
from watch import *
from scipy.optimize import least_squares
from multiprocessing import Pool
def out(s=''): print(s, flush=True)
S = None
def at_place(args):
    """The best orbit at distance a (eccentricity up to 0.20) whose planet stands off degrees from Neptune on the day predicted for."""
    v, a, off = args; L = S.true_pred + np.radians(off); best = None
    d = np.abs(angdiff(S.pred, L)); py = S.p @ v; m = py / S.pp; gain = py * py / S.pp; ok = (d <= 1.5) & (m > 0) & (m < MMAX) & (np.abs(S.G[:, 0] - a) < 1e-6)
    idx = np.where(ok)[0]; starts = [np.concatenate([S.G[i], [m[i]]]) for i in idx[np.argsort(-gain[idx])][:6]]
    for x0 in starts:
        x = np.array(x0, float); x[0] = a; x[1] = min(max(x[1], 0.02), 0.20); x[4] = max(x[4], 1e-4)
        def fun(p):
            y = x.copy(); y[1:] = p; mod, pred = model(S, *y); return np.concatenate([v - mod, [angdiff(pred, L) / 0.005]])
        r = least_squares(fun, x[1:], bounds=([0.0, -np.inf, -np.inf, 0.0], [0.20, np.inf, np.inf, MMAX]), x_scale=[0.05, 0.5, 0.05, 1.0], xtol=1e-10, ftol=1e-10, gtol=1e-10, max_nfev=400, diff_step=1e-5)
        y = x.copy(); y[1:] = r.x; mod, pred = model(S, *y); chi = float((v - mod) @ (v - mod))
        if abs(angdiff(pred, L)) < 0.03 and (best is None or chi < best[0]): best = (chi, y)
    return off, best
def part_H():
    global S
    ep, lam, a_, e_, vp_, mN = run_lv.lv_orbit(); G = grid([36.15], [0, 0.025, 0.05, 0.075, 0.10, 0.125, 0.15, 0.175, 0.20], 24, 360)
    mach.FAMILIES['lv36'] = (36.15, 36.15, 0.20)
    out('(H) at his distance (36.15; eccentricity up to 0.20): chi-square of the best orbit; of the best orbit that puts the planet exactly at his printed place (1.04 behind), at 5.76 behind, at 10.94 behind; and with his shape held (e 0.10761, his perihelion)')
    for name, kind, kw in (('the whole watch (115 rows)', 'main', {}), ('the modern rows alone (103)', 'modern', {}), ("without Flamsteed's 1690 (114)", 'no1690', {}), ('the old sightings at 14 seconds (115)', 'main', dict(early=14.0))):
        S, y = his_watch(kind, figures=True, **kw); S.load(G); prepare(S); v = S.proj(S.w * y)
        b = search(S, v, 'lv36', 12)
        with Pool(3) as pool: R = dict(pool.map(at_place, [(v, 36.15, o) for o in (-1.04, -5.76, -10.94)]))
        c, x, pred = looks_held(v, 36.15, e_, np.radians(vp_))
        out(f'  {name:40s} best {b["chi2"]:6.2f} at {angdiff(b["pred"], S.true_pred):+6.2f} | at his place {R[-1.04][0]:6.2f} (e {R[-1.04][1][1]:.3f}, perihelion {np.degrees(R[-1.04][1][2]) % 360:5.1f}, mass {R[-1.04][1][4]:.2f}) | at -5.76: {R[-5.76][0]:6.2f} | at -10.94: {R[-10.94][0]:6.2f} | his shape held: {c:6.2f} at {angdiff(pred, S.true_pred):+6.2f}')
def looks_held(v, a, e, vp):
    looks.S = S          # looks.held_fit uses its own module's setting
    return looks.held_fit(v, a, e, vp, 1.0, {'lam', 'm'})
def part_I():
    global S
    from adams_dates import T0, UNIT, T_EARLY
    from adams_watch import EARLY_V, MODERN_V
    def prec(year):
        T = (year - 2000.0) / 100.0; return -(5028.796195 * T + 1.1054348 * T * T) / 3600.0
    ep = 2000.0 + (2395575.5 - J2000) / 365.25; aA, eA, vpA, mA = 37.2474, 0.120615, np.radians(299 + 11 / 60 + prec(ep)), 0.00015003 * GMALL[0] / GMN          # Adams's second orbit as Herschel prints it (the Neptune study's theirs.py)
    clear_earth(); yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); S = setting_g(yrs, np.r_[np.full(8, 7.0), np.full(21, 1.5)]); assert not S.geo
    mach.FAMILIES['ad'] = (aA, aA, 0.20); S.load(grid([aA], [0, 0.05, 0.10, 0.15, 0.20], 12, 120)); prepare(S); ya = np.array(list(EARLY_V.values()) + list(MODERN_V.values())); v = S.proj(S.w * ya); looks.S = S
    out(f'(I) Adams\'s 29 figures at his dates, his distance ({aA}); errors 7 and 1.5 seconds; his printed orbit: e {eA}, perihelion {np.degrees(vpA) % 360:.2f} deg of J2000, mass {mA:.2f} Neptunes; the trial orbit\'s elements are of 1800.0')
    b = search(S, v, 'ad', 12); lo = (v - model(S, *b['x'])[0]) / S.w
    out(f'  the best orbit at his distance:      chi-square {b["chi2"]:6.1f}; the planet {angdiff(b["pred"], S.true_pred):+6.2f}; e {b["x"][1]:.3f}, perihelion {np.degrees(b["x"][2]) % 360:5.1f}, mass {b["x"][4]:.2f}; leftovers rms: old sightings {np.sqrt((lo[:8]**2).mean()):.1f}, three-year figures {np.sqrt((lo[8:]**2).mean()):.2f}')
    for name, m0, free in (('his eccentricity and perihelion held: ', 1.0, {'lam', 'm'}), ('his eccentricity, perihelion and mass:', mA, {'lam'})):
        c, x, pred = looks.held_fit(v, aA, eA, vpA, m0, free); lo = (v - model(S, *x)[0]) / S.w
        out(f'  {name} chi-square {c:6.1f}; the planet {angdiff(pred, S.true_pred):+6.2f}; mass {x[4]:.2f}; leftovers rms: old sightings {np.sqrt((lo[:8]**2).mean()):.1f}, three-year figures {np.sqrt((lo[8:]**2).mean()):.2f}')
def part_J():
    global S
    from adams_dates import T0, UNIT, T_EARLY
    from adams_watch import EARLY_V, MODERN_V
    lik = lambda r: float(np.corrcoef(r[:-1], r[1:])[0, 1])
    S, y = his_watch('main', figures=True); odd = (S.proj(S.w * y) - S.yt)[S.nearly:]; z = np.array([lik(S.proj(noise(k)[S.slots])[S.nearly:]) for k in range(400)])
    out(f'(J) the likeness of neighbouring figures (the correlation of each with the next), in units of each one\'s error. Le Verrier\'s 103 modern rows, what is odd in them: {lik(odd):+.2f}; 400 vectors of independent errors treated alike: middle {np.median(z):+.2f}, largest {z.max():+.2f}; vectors as large as his: {int((z >= lik(odd)).sum())}')
    clear_earth(); yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); S = setting_g(yrs, np.r_[np.full(8, 7.0), np.full(21, 1.5)])
    ya = np.array(list(EARLY_V.values()) + list(MODERN_V.values())); odd = (S.proj(S.w * ya) - S.yt)[8:]; rng = lambda k: np.random.default_rng([20261216, k]).standard_normal(29); z = np.array([lik(S.proj(rng(k))[8:]) for k in range(400)])
    out(f'    Adams\'s 21 three-year figures, what is odd in them (rms {np.sqrt(((odd / S.w[8:])**2).mean()):.2f} seconds, where the error assumed is 1.5): {lik(odd):+.2f}; 400 vectors of independent errors treated alike (seed 20261216): middle {np.median(z):+.2f}, largest {z.max():+.2f}; vectors as large as his: {int((z >= lik(odd)).sum())}')
if __name__ == '__main__':
    set_truth_real()
    {'H': part_H, 'I': part_I, 'J': part_J}[sys.argv[1]]()
