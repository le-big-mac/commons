# explore.py: BEFORE any sheet, on a made-up, faultless watch only. Adams's first hypothesis (a' = 2a). Where does a
# least-squares fit with HIS SERIES put the planet, against a least-squares fit by exact gravity at the same distance,
# on the same faultless figures at his 29 dates? His own figures are not read.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adams_series import *
from adams_dates import T_EARLY
from adams_watch import EARLY_V
def out(s=''): print(s, flush=True)
set_truth_real(); clear_earth()
yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); sig = np.r_[np.full(8, 7.0), np.full(21, 1.5)]
S = setting_g(yrs, sig); assert not S.geo
aU, eU, wU, lU, nU, fit = mean_uranus(S.gm4, S.st4, S.t0, np.arange(1690.0, 1848.0, 2.0))
out(f'Uranus without the unseen planet, the fixed ellipse it follows most closely 1690 to 1847: a {aU:.4f}, e {eU:.5f}, perihelion {np.degrees(wU) % 360:.2f}, mean longitude at 1810.328 {np.degrees(lU) % 360:.2f} (J2000), mean anomaly then {np.degrees(lU - wU) % 360:.2f} (Adams: 50 deg 15.8 min = 50.26), period {2 * np.pi / nU / 365.25:.3f} years; it strays by {fit:.4f} au rms')
t = (yrs - T0) * 365.25                                   # days from his epoch
M = (lU - wU) + nU * t; ap = 2 * aU; npl = np.sqrt(S.gm4[0] / ap**3)
v_true, r_a = kep_true(M, eU); fac = r_a**2 / np.sqrt(1 - eU**2)          # true-longitude differences into mean-longitude ones (his section 9)
y = S.y * fac; w = 1.0 / (sig * fac)                     # the faultless watch as differences of MEAN longitude, and its weights
# Uranus's own corrections in mean longitude (his section 10): epoch, mean motion, cos M and sin M (with the small 2M terms he ties to them left out)
B = np.column_stack([np.ones(len(t)), t / 36525.0, np.cos(M), np.sin(M), np.cos(2 * M), np.sin(2 * M)])
def resid(p, yy):
    mp, L0, ex, ey = p; L = L0 + npl * t; pull = series(M, L, mp, ex, ey)
    Bw = B[:, :4] * w[:, None]; rr = (yy - pull) * w; c = np.linalg.lstsq(Bw, rr, rcond=None)[0]; return rr - Bw @ c
def fit_series(yy):
    best = None
    for L0 in np.radians(np.arange(0, 360, 20)):
        for ex0 in (0.0,):
            r = least_squares(resid, [0.5, L0, ex0, 0.0], args=(yy,), bounds=([0, -np.inf, -8, -8], [20, np.inf, 8, 8]), x_scale=[0.5, 0.3, 1, 1], xtol=1e-12, ftol=1e-12, gtol=1e-12)
            if best is None or r.cost < best.cost: best = r
    return best
def place(p, year=1847.0):
    mp, L0, ex, ey = p; e = np.hypot(ex, ey) / 20.0; D = np.arctan2(ey, ex); tp = (year - T0) * 365.25; L = L0 + npl * tp
    f, _ = kep_true(L - D, e); return (f + D + wU) % (2 * np.pi), e, mp / 5000.0 * GMALL[0] / GMN
r = fit_series(y); lon, e, mN = place(r.x)
out(f'his series, least squares on a faultless watch (a\' = 2a = {ap:.2f}): chi-square {2 * r.cost:.2f} (no planet: {float(S.yt @ S.yt):.0f}); the planet on 1 January 1847 {angdiff(lon, S.true_pred):+.2f} degrees from Neptune; e {e:.3f}, mass {mN:.2f} Neptunes')
mach.FAMILIES['a2'] = (ap, ap, 0.20); mach.FAMILIES['a2e'] = (ap, ap, 0.40)
S.load(grid([ap], [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40], 12, 120)); prepare(S)
for fam in ('a2', 'a2e'):
    b = search(S, S.yt, fam, 12); out(f'exact gravity, least squares on the same watch, the same distance (eccentricity up to {mach.FAMILIES[fam][2]:.2f}): chi-square {b["chi2"]:.2f}; the planet {angdiff(b["pred"], S.true_pred):+.2f}; e {b["x"][1]:.3f}, perihelion {np.degrees(b["x"][2]) % 360:.1f}, mass {b["x"][4]:.2f}')
    if fam == 'a2': bx = b
# how well do his series give the exact pull of one and the same orbit? the exact best orbit's pull against the series for that orbit
x = bx['x']; pull_exact = model(S, *x)[0] / S.w            # projected true-longitude pull, seconds
mp = x[4] * GMN / GMALL[0] * 5000.0; L0 = (x[3] - wU) + npl * (float(jd(T0)) - S.t0); D = x[2] - wU; ex, ey = 20 * x[1] * np.cos(D), 20 * x[1] * np.sin(D)
ps = series(M, L0 + npl * t, mp, ex, ey) / fac; ps_p = S.proj(S.w * ps) / S.w
out(f'the series for the exact best orbit against exact gravity for it (both with Uranus\'s own corrections out; seconds of true longitude): early rms {np.sqrt(((ps_p - pull_exact)[:8]**2).mean()):.1f} of {np.sqrt((pull_exact[:8]**2).mean()):.1f}; three-year rms {np.sqrt(((ps_p - pull_exact)[8:]**2).mean()):.2f} of {np.sqrt((pull_exact[8:]**2).mean()):.2f}; the ratio of sizes (series over exact, by least squares) {float(ps_p @ pull_exact) / float(pull_exact @ pull_exact):.2f}')
