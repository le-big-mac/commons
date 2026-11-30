"""detect.py STATION YEAR : find the rising ridges of swell in a year of a buoy's hourly spectra and fit to each the line of a point
source: f(t) = g (t - t0) / (4 pi d), so the slope gives the distance d and the foot of the line (f = 0) the time t0 the waves left.
Everything here uses the buoy alone.  Rules (frozen before any wind field was fetched):
  ridge points   in each spectrum, every local maximum over frequency between 0.035 and 0.105 Hz whose density is at least 0.5 m^2/Hz and at
                 least 1.5 times the smaller of its two neighbours' ... its frequency refined by a parabola through the logs of three bins
  lines          a line through f = 0 is tried for every t0 on a grid of 3 hours and every distance from 1,500 to 18,000 km in steps of 2.5 %;
                 a point supports a line if it lies within 0.004 Hz of it; a line's score is the number of DIFFERENT HOURS that support it between
                 its first and last support, and it is kept if those hours are at least 24 (MINH), cover at least 60 % of the hours in between, and span
                 at least 0.02 Hz; the best line is taken, its points removed, and so on
  refit          least squares of f on t through the supporting points (not forced through anything): slope and intercept with their errors
  direction      the energy-weighted circular mean of the buoy's alpha1 (where the waves come from) at the supporting points"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, calendar, time, numpy as np
sys.path.insert(0, HERE); import load
G = 9.81; FMIN, FMAX = 0.035, 0.105; EMIN = 0.5; TOL = 0.004; MINH = 24
def ridge_points(t, f, e):
    pts = []
    band = [i for i in range(1, len(f) - 1) if FMIN <= f[i] <= FMAX]
    for k in range(len(t)):
        row = e[k]
        for i in band:
            a, b, c = row[i - 1], row[i], row[i + 1]
            if not (b >= EMIN and b >= a and b >= c and b >= 1.5 * min(a, c) and b > 0): continue
            # parabola through the logs (uneven bins: use frequencies as abscissae)
            x = f[i - 1:i + 2]; y = np.log(np.maximum(row[i - 1:i + 2], 1e-3)); p = np.polyfit(x, y, 2)
            fp = -p[1] / (2 * p[0]) if p[0] < 0 else f[i]; fp = min(max(fp, x[0]), x[2])
            pts.append((t[k], fp, b, k, i))
    return np.array(pts)
def find_lines(pts, t):
    T = pts[:, 0]; F = pts[:, 1]; hour = np.round(T / 3600).astype(np.int64); alive = np.ones(len(pts), bool); lines = []
    dists = 1.5e6 * 1.025 ** np.arange(0, int(math.log(18e6 / 1.5e6) / math.log(1.025)) + 1); slopes = G / (4 * math.pi * dists)       # Hz per second
    t0s = np.arange(T.min() - 20 * 86400, T.max(), 3 * 3600.0)
    while True:
        best = None
        Ta, Fa, Ha = T[alive], F[alive], hour[alive]
        if len(Ta) < MINH: break
        for s in slopes:
            # each point votes for the t0 of the line of this slope through it: t0 = T - F / s; a line gathers the points whose t0 agree within TOL / s
            tz = Ta - Fa / s; order = np.argsort(tz); tz_s = tz[order]; w = TOL / s
            lo = np.searchsorted(tz_s, t0s - w); hi = np.searchsorted(tz_s, t0s + w); n = hi - lo
            for j in np.argsort(n)[::-1][:6]:
                if n[j] < MINH: break
                idx = order[lo[j]:hi[j]]; hs = np.unique(Ha[idx])
                if len(hs) < MINH: continue
                span_h = hs.max() - hs.min() + 1; fr = Fa[idx]
                if len(hs) < 0.6 * span_h or fr.max() - fr.min() < 0.02: continue
                score = len(hs)
                if best is None or score > best[0]: best = (score, s, t0s[j], idx)
        if best is None: break
        score, s, t0, idx = best; gi = np.flatnonzero(alive)[idx]
        lines.append((s, t0, gi)); alive[gi] = False
        # points close to the taken line are spent too (a broad ridge gives two maxima side by side)
        near = np.abs(F - s * (T - t0)) < 2 * TOL; tt = T[gi]; near &= (T >= tt.min() - 6 * 3600) & (T <= tt.max() + 6 * 3600); alive[near] = False
    return lines
def circ_mean(deg, w):
    r = np.radians(deg); x = (w * np.cos(r)).sum(); y = (w * np.sin(r)).sum(); return (math.degrees(math.atan2(y, x)) % 360, math.hypot(x, y) / w.sum())
def main(st, yr):
    t, f, e = load.read(st, yr); td, fd, a1 = load.read(st, yr, 'd'); assert np.allclose(f, fd)
    dirs = {int(round(tt / 60)): row for tt, row in zip(td, a1)}
    pts = ridge_points(t, f, e); lines = find_lines(pts, t); out = []
    for s, t0, gi in lines:
        P = pts[gi]; T, F, W = P[:, 0], P[:, 1], P[:, 2]
        A = np.vstack([T - T.mean(), np.ones(len(T))]).T; coef, res, rk, sv = np.linalg.lstsq(A, F, rcond=None); slope, fbar = coef
        resid = F - A @ coef; n = len(T); sig = math.sqrt((resid ** 2).sum() / (n - 2)); sxx = ((T - T.mean()) ** 2).sum(); se_slope = sig / math.sqrt(sxx)
        d = G / (4 * math.pi * slope); se_d = d * se_slope / slope
        t0fit = T.mean() - fbar / slope; se_t0 = math.sqrt((sig / slope) ** 2 / n + (fbar * se_slope / slope ** 2) ** 2)
        dd = []; ww = []
        for (tt, ff, w, k, i) in P:
            row = dirs.get(int(round(tt / 60)))
            if row is not None and not np.isnan(row[int(i)]): dd.append(row[int(i)]); ww.append(w)
        th, R = circ_mean(np.array(dd), np.array(ww)) if dd else (float('nan'), 0.0)
        out.append({'station': st, 'slope_hz_per_day': slope * 86400, 'd_km': d / 1000, 'se_d_km': se_d / 1000, 't0': t0fit, 't0_utc': time.strftime('%Y-%m-%d %H:%M', time.gmtime(t0fit)), 'se_t0_h': se_t0 / 3600,
                    'first': float(T.min()), 'last': float(T.max()), 'first_utc': time.strftime('%Y-%m-%d %H:%M', time.gmtime(T.min())), 'hours': int(len(np.unique(np.round(T / 3600)))), 'points': int(n),
                    'f_lo': float(F.min()), 'f_hi': float(F.max()), 'rms_hz': sig, 'dir_from': th, 'dir_R': R, 'dir_n': len(dd), 'peak_density': float(W.max()), 'grid_slope': s * 86400, 'grid_t0': t0})
    out.sort(key=lambda o: o['first'])
    json.dump(out, open(HERE + 'events-%s-%d.json' % (st, yr), 'w'), indent=1)
    print('%s %d: %d spectra, %d ridge points, %d lines' % (st, yr, len(t), len(pts), len(out)))
    for o in out: print('  arrives %s  %3d h  f %.3f-%.3f  d %6.0f +- %4.0f km  left %s +- %4.1f h  from %3.0f deg (R %.2f)  rms %.4f  peak %.1f' % (o['first_utc'], o['hours'], o['f_lo'], o['f_hi'], o['d_km'], o['se_d_km'], o['t0_utc'], o['se_t0_h'], o['dir_from'], o['dir_R'], o['rms_hz'], o['peak_density']))
if __name__ == '__main__': main(sys.argv[1], int(sys.argv[2]))
