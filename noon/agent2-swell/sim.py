"""sim.py : the ruler.  Made-up storms of known distance and length, seen through a buoy like the real ones (the same 47 bins, hourly,
with the scatter of a measured spectrum and a floor of other sea), then read by the same programs (detect.py, est.py).
Three kinds of made-up source:
  A  separable: a Pierson-Moskowitz spectrum with peak fp, sent with a Gaussian history of the given length (FWHM)
  B  separable, sent at full strength for the given length and then cut off (a box)
  C  NOT separable: the peak frequency falls from 0.10 Hz to fp over the first half of the storm and then stays (a growing sea)"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, math, json, numpy as np
sys.path.insert(0, HERE); import detect, est
G = 9.81
F = np.array([.0200, .0325, .0375, .0425, .0475, .0525, .0575, .0625, .0675, .0725, .0775, .0825, .0875, .0925, .1000, .1100, .1200, .1300, .1400, .1500, .1600, .1700, .1800, .1900, .2000, .2100, .2200, .2300, .2400, .2500, .2600, .2700, .2800, .2900, .3000, .3100, .3200, .3300, .3400, .3500, .3650, .3850, .4050, .4250, .4450, .4650, .4850])
def pm(f, fp): return (fp / f) ** 5 * np.exp(-1.25 * (fp / f) ** 4) / math.exp(-1.25)
def make(kind, d_km, fwhm_h, fp=0.065, peak=20.0, dof=30, rng=None):
    rng = rng or np.random.default_rng(1); c = 4 * math.pi * d_km * 1000 / G; t = np.arange(0, 30 * 86400, 3600.0); tau0 = 6 * 86400.0
    E = np.zeros((len(t), len(F)))
    for i, f in enumerate(F):
        tau = t - c * f - tau0                        # emission time of what arrives now at this frequency, from the storm's middle
        if kind == 'A': a = np.exp(-0.5 * (tau / (fwhm_h * 3600 / 2.355)) ** 2); S = pm(f, fp)
        elif kind == 'B': a = (np.abs(tau) <= fwhm_h * 1800).astype(float); S = pm(f, fp)
        else:
            a = (np.abs(tau) <= fwhm_h * 1800).astype(float); x = np.clip((tau + fwhm_h * 1800) / (fwhm_h * 1800), 0, 1); fpt = 0.10 + (fp - 0.10) * x; S = pm(f, fpt) * (0.1 + 0.9 * x)
        E[:, i] = peak * S * a
    floor = 0.15 * (1 + 3 * np.exp(-0.5 * ((F - 0.12) / 0.03) ** 2))            # a little other sea, most of it near 0.12 Hz
    E = (E + floor) * rng.chisquare(dof, E.shape) / dof
    return t, F, E, tau0
def read(kind, d_km, fwhm_h, seed):
    t, f, E, tau0 = make(kind, d_km, fwhm_h, rng=np.random.default_rng(seed)); pts = detect.ridge_points(t, f, E); lines = detect.find_lines(pts, t)
    if not lines: return None
    s, t0g, gi = max(lines, key=lambda L: len(L[2])); P = pts[gi]; T_, F_ = P[:, 0], P[:, 1]
    A = np.vstack([T_ - T_.mean(), np.ones(len(T_))]).T; coef, *_ = np.linalg.lstsq(A, F_, rcond=None); slope, fbar = coef
    o = {'slope_hz_per_day': slope * 86400, 't0': T_.mean() - fbar / slope, 'f_lo': float(F_.min()), 'f_hi': float(F_.max())}
    r = est.readings(t, f, E, o); r['tau0'] = tau0; r['lines'] = len(lines); return r
if __name__ == '__main__':
    print('kind   d    FWHM | lines |  R: ridge line   |  C: corrected (made?)  |  T: transposed   | width read (h) | t0 errors R, C, T (h)')
    for kind in 'ABC':
        for d in (3000, 6000, 9500):
            for w in (12, 24, 48, 72):
                rs = [read(kind, d, w, seed) for seed in range(6)]; rs = [r for r in rs if r and 'd_T' in r]
                if not rs: print('%s %6d %4d | no ridge found' % (kind, d, w)); continue
                m = lambda k: np.median([r[k] for r in rs])
                print('  %s  %5d  %3d  |  %d/6  |  %6.0f (x%.2f)  |  %6.0f (x%.2f) %d/%d   |  %6.0f (x%.2f)  |   %5.1f        |  %+6.1f %+6.1f %+6.1f'
                      % (kind, d, w, len(rs), m('d_R'), m('d_R') / d, m('d_C'), m('d_C') / d, sum(r['C_made'] for r in rs), len(rs), m('d_T'), m('d_T') / d, m('fwhm_h'),
                         np.median([(r['t0_R'] - r['tau0']) / 3600 for r in rs]), np.median([(r['t0_C'] - r['tau0']) / 3600 for r in rs]), np.median([(r['t0_T'] - r['tau0']) / 3600 for r in rs])))
