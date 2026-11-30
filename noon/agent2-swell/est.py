"""est.py : three readings of one ridge, all from the buoy alone.  (Frozen before any wind field was fetched.)
A storm at distance d that sends every frequency with the same history in time is seen as E(t, f) = S(f) a(t - c f), c = 4 pi d / g.
  R  the RIDGE LINE: the peak frequency at each hour, a straight line through those points (detect.py).  Its slope is NOT c: where the
     source's spectrum S is peaked, the maximum over f of S(f) a(t - c f) runs from the front of the arrival (low f) to its back (high f),
     and to second order   dt/df = c + k2 sigma^2 / c,   k2 = - d^2 ln S / df^2,  sigma = the spread in time of a().
  C  the ridge line CORRECTED: sigma from the width in time of each bin's history (half-height width / 2.355, the median over bins), k2 from a
     parabola through the logs of the bins' greatest densities; then c is the larger root of  c^2 - c_app c + k2 sigma^2 = 0  (if k2 <= 0 or
     the root is not real, no correction is made and that is said).
  T  the TRANSPOSED reading: for each bin, the centre in time of its history above half height; a straight line of those centres against
     frequency has slope c whatever a() is.
Each bin's history: its density within 48 h of where the ridge line crosses the bin, smoothed over 5 h, less the smallest value there."""
import sys, math, json, numpy as np
G = 9.81
def bin_history(t, e_i, tc):
    m = (t >= tc - 48 * 3600) & (t <= tc + 48 * 3600)
    if m.sum() < 30: return None
    tt = t[m]; x = e_i[m].copy(); ok = ~np.isnan(x)
    if ok.sum() < 30: return None
    tt, x = tt[ok], x[ok]; xs = np.array([x[np.abs(tt - q) <= 2.5 * 3600].mean() for q in tt]); xs = xs - xs.min()
    near = np.abs(tt - tc) <= 18 * 3600
    if not near.any(): return None
    k = int(np.flatnonzero(near)[np.argmax(xs[near])])
    if xs[k] <= 0: return None
    a = k
    while a > 0 and xs[a - 1] >= xs[k] / 2: a -= 1
    b = k
    while b < len(xs) - 1 and xs[b + 1] >= xs[k] / 2: b += 1
    if a == 0 or b == len(xs) - 1: return None             # the pile runs out of the window: no width
    w = xs[a:b + 1]; cen = (tt[a:b + 1] * w).sum() / w.sum()
    return {'peak': float(xs[k]), 'tpeak': float(tt[k]), 'fwhm': float(tt[b] - tt[a]) + 3600.0, 'centre': float(cen)}
def readings(t, f, e, o):
    """o: an event of detect.py (slope_hz_per_day, t0, f_lo, f_hi).  -> dict with the three distances (km) and what they rest on"""
    s = o['slope_hz_per_day'] / 86400; c_app = 1 / s; out = {'d_R': G * c_app / (4 * math.pi) / 1000, 't0_R': o['t0']}
    F = []; H = []
    for i in range(len(f)):
        if not (o['f_lo'] - 0.0025 <= f[i] <= o['f_hi'] + 0.0025): continue
        h = bin_history(t, e[:, i], o['t0'] + f[i] / s)
        if h: F.append(f[i]); H.append(h)
    out['bins'] = len(F)
    if len(F) < 5: return out
    F = np.array(F); sig = np.median([h['fwhm'] for h in H]) / 2.355; out['sigma_h'] = sig / 3600; out['fwhm_h'] = sig * 2.355 / 3600
    p = np.polyfit(F, np.log([h['peak'] for h in H]), 2); k2 = -2 * p[0]; out['k2'] = float(k2); out['f_peak'] = float(F[int(np.argmax([h['peak'] for h in H]))])
    disc = c_app ** 2 - 4 * k2 * sig ** 2
    if k2 > 0 and disc >= 0: c = (c_app + math.sqrt(disc)) / 2; out['C_made'] = True
    else: c = c_app; out['C_made'] = False
    out['d_C'] = G * c / (4 * math.pi) / 1000
    # the foot of the corrected line: the ridge passes through the true line where the source's spectrum peaks (there the two readings agree in time)
    fpk = -p[1] / (2 * p[0]) if p[0] < 0 else out['f_peak']; fpk = min(max(fpk, F.min()), F.max()); out['t0_C'] = (o['t0'] + fpk * c_app) - fpk * c
    T = np.array([h['centre'] for h in H]); A = np.vstack([F - F.mean(), np.ones(len(F))]).T; coef, *_ = np.linalg.lstsq(A, T, rcond=None); cT, tbar = coef
    r = T - A @ coef; sg = math.sqrt((r ** 2).sum() / (len(F) - 2)); out['d_T'] = G * cT / (4 * math.pi) / 1000; out['se_T'] = G * (sg / math.sqrt(((F - F.mean()) ** 2).sum())) / (4 * math.pi) / 1000
    out['t0_T'] = float(tbar - cT * F.mean()); out['scatter_T_h'] = sg / 3600
    return out
