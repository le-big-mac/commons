# real_adams.py: Adams's series (adams_series.py), least squares, on HIS OWN figures (section 9: differences of mean
# longitude, as his page 7 prints them; the same as section 8's times the factor of his section 9), at his dates;
# and exact gravity at the same distance (twice Uranus's) on the same figures.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adams_series import *
from adams_dates import T_EARLY
from adams_watch import EARLY_V, MODERN_V
def out(s=''): print(s, flush=True)
S9_EARLY = {1712: 84.5, 1715: 67.2, 1750: -51.8, 1753: -43.2, 1756: -50.1, 1764: -37.8, 1769: -20.5, 1771: -2.4}
S9_MODERN = [3.42, 8.19, 11.74, 17.75, 17.22, 19.52, 19.06, 20.24, 22.19, 20.52, 21.89, 21.19, 22.50, 20.78, 21.50, 18.97, 11.50, -4.29, -22.63, -46.70, -73.09]
set_truth_real(); clear_earth()
yrs = np.array([T0 + UNIT * T_EARLY[l][0] for l in EARLY_V] + [T0 + UNIT * k for k in range(-10, 11)]); sig = np.r_[np.full(8, 7.0), np.full(21, 1.5)]
S = setting_g(yrs, sig); assert not S.geo
aU, eU, wU, lU, nU, fit = mean_uranus(S.gm4, S.st4, S.t0, np.arange(1690.0, 1848.0, 2.0))
t = (yrs - T0) * 365.25; M = (lU - wU) + nU * t; ap = 2 * aU; npl = np.sqrt(S.gm4[0] / ap**3)
v_true, r_a = kep_true(M, eU); fac = r_a**2 / np.sqrt(1 - eU**2); w = 1.0 / (sig * fac)
y9 = np.array([S9_EARLY[l] for l in EARLY_V] + S9_MODERN); y8 = np.array(list(EARLY_V.values()) + list(MODERN_V.values()))
assert np.abs(y8 * fac - y9).max() < 0.35          # his two tables agree through my factor (my ellipse is not quite his)
B = np.column_stack([np.ones(len(t)), t / 36525.0, np.cos(M), np.sin(M)])
def resid(p, yy):
    mp, L0, ex, ey = p; pull = series(M, L0 + npl * t, mp, ex, ey); Bw = B * w[:, None]; rr = (yy - pull) * w; c = np.linalg.lstsq(Bw, rr, rcond=None)[0]; return rr - Bw @ c
def fit_series(yy, emax=8.0):
    best = None
    for L0 in np.radians(np.arange(0, 360, 20)):
        r = least_squares(resid, [0.5, L0, 0.0, 0.0], args=(yy,), bounds=([0, -np.inf, -emax, -emax], [20, np.inf, emax, emax]), x_scale=[0.5, 0.3, 1, 1], xtol=1e-12, ftol=1e-12, gtol=1e-12)
        if best is None or r.cost < best.cost: best = r
    return best
def place(p, year):
    mp, L0, ex, ey = p; e = np.hypot(ex, ey) / 20.0; D = np.arctan2(ey, ex); L = L0 + npl * (year - T0) * 365.25
    f, _ = kep_true(L - D, e); return (f + D + wU) % (2 * np.pi), e, mp / 5000.0 * GMALL[0] / GMN, np.degrees(D + wU) % 360
r = fit_series(y9); lon, e, mN, peri = place(r.x, 1847.0); res = resid(r.x, y9) / w / fac          # leftovers back in true longitude, seconds
off_series = angdiff(lon, S.true_pred)
out(f'his series, least squares, his own figures (a\' = 2a = {ap:.2f}): chi-square {2 * r.cost:.1f}; the planet on 1 January 1847 {off_series:+.2f} degrees from Neptune; e {e:.3f}, perihelion {peri:.1f} (J2000), mass {mN:.2f} Neptunes; leftovers rms: early {np.sqrt((res[:8]**2).mean()):.1f}, three-year {np.sqrt((res[8:]**2).mean()):.2f}')
mach.FAMILIES['a2'] = (ap, ap, 0.20); mach.FAMILIES['a2e'] = (ap, ap, 0.40)
S.load(grid([ap], [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40], 12, 120)); prepare(S); v = S.proj(S.w * y8); X = {}
for fam in ('a2', 'a2e'):
    b = search(S, v, fam, 12); lo = (v - model(S, *b['x'])[0]) / S.w; X[fam] = angdiff(b['pred'], S.true_pred)
    out(f'exact gravity, least squares, the same figures, the same distance (eccentricity up to {mach.FAMILIES[fam][2]:.2f}): chi-square {b["chi2"]:.1f}; the planet {X[fam]:+.2f}; e {b["x"][1]:.3f}, perihelion {np.degrees(b["x"][2]) % 360:.1f}, mass {b["x"][4]:.2f}; leftovers rms: early {np.sqrt((lo[:8]**2).mean()):.1f}, three-year {np.sqrt((lo[8:]**2).mean()):.2f}')
# his own first orbit (as Herschel prints it; the Neptune study's theirs.py): its place on 1 January 1847 by a Kepler ellipse
def prec(year):
    T = (year - 2000.0) / 100.0; return -(5028.796195 * T + 1.1054348 * T * T) / 3600.0
epA = 2000.0 + (2395575.5 - J2000) / 365.25; lamA, aA, eA, vpA = np.radians(325 + 7 / 60 + prec(epA)), 2 * 19.191, 0.16103, np.radians(315 + 57 / 60 + prec(epA))
fA, _ = kep_true(lamA - vpA + np.sqrt(GMALL[0] / aA**3) * (float(jd(1847.0)) - float(jd(epA))), eA); offA = angdiff((fA + vpA) % (2 * np.pi), S.true_pred)
out(f'his own first orbit (a 38.38, e 0.161, mass 3.21 Neptunes): its planet on 1 January 1847 {offA:+.2f} degrees from Neptune')
out('the lines:')
L = lambda i, held, txt: out(f'  {i}: {"HELD" if held else "FAILED"}. {txt}')
L('A1', off_series <= -2.0, f'the series on his figures: {off_series:+.2f} (the line: 2.0 or more behind)')
L('A2', abs(off_series - X['a2']) <= 3.0, f'the series less exact gravity (e to 0.20): {off_series - X["a2"]:+.2f}; (e to 0.40): {off_series - X["a2e"]:+.2f} (the line: within 3.0, the first)')
L('A3', abs(off_series - offA) <= 3.0, f'the series less his first orbit\'s place: {off_series - offA:+.2f} (the line: within 3.0)')
L('A4', mN >= 2.5, f'the series\' mass: {mN:.2f} Neptunes (the line: 2.5 or more)')
L('A5', abs(e - 0.161) <= 0.04, f'the series\' eccentricity: {e:.3f} (the line: within 0.04 of 0.161)')
