"""Referee's ridge reader. Rules fixed before looking at results:
 band: bins 0.0375..0.0925 Hz (index 2..13, uniform 0.005 Hz spacing)
 A2 chain: each bin's hourly series smoothed by a 7 h centred running mean; a PEAK is the maximum within +-18 h,
   >= 0.5 m^2/Hz and >= 2 x the minimum of the 72 h before it. A chain starts at a peak in a bin <= 0.0675 Hz and goes up bin by bin
   to the highest peak found 1..40 h later (per bin step; one missing bin allowed). >= 6 bins.
 A1: raw hourly spectra, window = chain's first time -12 h .. last time +12 h, band = chain's bins +-1; peak bin must be interior and
   >= 0.5 m^2/Hz; parabolic refinement in log E; Theil-Sen start, reject |res| > 0.0075 Hz, OLS, 3 rounds. se inflated for AR(1) residuals.
"""
import sys, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *

BINS = list(range(2, 14))
COUNT = {'peaks': 0, 'chains_tried': 0, 'a1_hours': 0, 'cands': 0}


def smooth(E, w=7):
    n = E.shape[0]
    ok = np.isfinite(E)
    val = np.where(ok, E, 0.0)
    c1 = np.cumsum(np.vstack([np.zeros((1, E.shape[1])), val]), 0)
    c2 = np.cumsum(np.vstack([np.zeros((1, E.shape[1])), ok.astype(float)]), 0)
    h = w // 2
    lo = np.clip(np.arange(n) - h, 0, n); hi = np.clip(np.arange(n) + h + 1, 0, n)
    s = c1[hi] - c1[lo]; k = c2[hi] - c2[lo]
    return np.where(k >= (w + 1) // 2, s / np.maximum(k, 1), np.nan)


def find_peaks_bin(x, half=18, emin=0.5, prom=2.0, back=72):
    peaks = []
    n = len(x)
    for i in range(half, n - half):
        v = x[i]
        if not np.isfinite(v) or v < emin:
            continue
        seg = x[i - half:i + half + 1]
        if not np.isfinite(seg).any() or np.nanargmax(seg) != half:
            continue
        b = x[max(0, i - back):i]
        if np.isfinite(b).sum() < 24:
            continue
        if v < prom * np.nanmin(b):
            continue
        peaks.append(i)
    return peaks


def chains(S, f, bins=BINS, dtmin=1, dtmax=40, minbins=6, fstart=0.0675, emin=0.5, prom=2.0):
    pk = {k: find_peaks_bin(S[:, k], emin=emin, prom=prom) for k in bins}
    COUNT['peaks'] += sum(len(v) for v in pk.values())
    used = set(); out = []
    for k0 in bins:
        if f[k0] > fstart + 1e-9:
            break
        for t0 in pk[k0]:
            if (k0, t0) in used:
                continue
            COUNT['chains_tried'] += 1
            ch = [(k0, t0)]; k = k0; t = t0; gap = 0
            for k1 in bins:
                if k1 <= k0:
                    continue
                step = k1 - k
                cand = [p for p in pk[k1] if t + dtmin * step <= p <= t + dtmax * step and (k1, p) not in used]
                if cand:
                    p = max(cand, key=lambda q: S[q, k1])
                    ch.append((k1, p)); k = k1; t = p; gap = 0
                else:
                    gap += 1
                    if gap > 1:
                        break
            if len(ch) >= minbins:
                out.append(ch); used.update(ch)
    return out


def ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x); xm = x.mean(); ym = y.mean()
    sxx = ((x - xm) ** 2).sum()
    b = ((x - xm) * (y - ym)).sum() / sxx
    a = ym - b * xm
    res = y - a - b * x
    s2 = (res ** 2).sum() / max(n - 2, 1)
    seb = np.sqrt(s2 / sxx)
    sea = np.sqrt(s2 * (1.0 / n + xm ** 2 / sxx))
    cov_ab = -xm * s2 / sxx
    r2 = 1 - (res ** 2).sum() / max(((y - ym) ** 2).sum(), 1e-30)
    return a, b, sea, seb, cov_ab, r2, res


def centroid_time(S, k, p, frac=0.5):
    """centre in time of the arrival in bin k: centroid of smoothed energy over the contiguous stretch >= frac*peak around p"""
    v = S[p, k]; lo = p; hi = p
    while lo - 1 >= 0 and np.isfinite(S[lo - 1, k]) and S[lo - 1, k] >= frac * v:
        lo -= 1
    while hi + 1 < S.shape[0] and np.isfinite(S[hi + 1, k]) and S[hi + 1, k] >= frac * v:
        hi += 1
    w = S[lo:hi + 1, k]; t = np.arange(lo, hi + 1)
    return float((w * t).sum() / w.sum())


def read_bins(S, f, ch, use='peak'):
    """A2: time against frequency. returns dict"""
    ks = [k for k, p in ch]
    if use == 'peak':
        ts = np.array([p for k, p in ch], float)
    else:
        ts = np.array([centroid_time(S, k, p) for k, p in ch])
    fs = f[ks]
    a, b, sea, seb, cov, r2, res = ols(fs, ts)   # t = a + b f, b in h/Hz
    d = G * b * 3600 / (4 * np.pi) / 1000.0
    sd = G * seb * 3600 / (4 * np.pi) / 1000.0
    return dict(d=d, sd=sd, t0=a, st0=sea, r2=r2, n=len(ks), b=b, a=a, rms=float(np.sqrt((res ** 2).mean())), ts=ts, fs=fs)


def peak_freqs(E, f, k_lo, k_hi, h_lo, h_hi, emin=0.5):
    ks = np.arange(max(k_lo - 1, 1), min(k_hi + 1, 14) + 1)
    T = []; F = []; EE = []
    for h in range(max(h_lo, 0), min(h_hi, E.shape[0] - 1) + 1):
        e = E[h, ks]
        COUNT['a1_hours'] += 1
        if not np.all(np.isfinite(e)):
            continue
        j = int(np.argmax(e))
        if j == 0 or j == len(ks) - 1 or e[j] < emin:
            continue
        y = np.log(np.maximum(e[j - 1:j + 2], 0.01))
        den = y[0] - 2 * y[1] + y[2]
        delta = 0.5 * (y[0] - y[2]) / den if den < 0 else 0.0
        delta = float(np.clip(delta, -0.5, 0.5))
        T.append(h); F.append(f[ks[j]] + delta * 0.005); EE.append(e[j])
    return np.array(T, float), np.array(F), np.array(EE)


def theil_sen(x, y):
    i, j = np.triu_indices(len(x), 1)
    dx = x[j] - x[i]; ok = dx != 0
    m = np.median((y[j] - y[i])[ok] / dx[ok])
    c = np.median(y - m * x)
    return c, m


def read_classical(E, f, ch, pad=12, emin=0.5, tol=0.0075, refine=True):
    k_lo = ch[0][0]; k_hi = ch[-1][0]
    h_lo = min(p for k, p in ch) - pad; h_hi = max(p for k, p in ch) + pad
    T, F, EE = peak_freqs(E, f, k_lo, k_hi, h_lo, h_hi, emin)
    if not refine:
        F = np.round((F - 0.0325) / 0.005) * 0.005 + 0.0325
    if len(T) < 24:
        return None
    c, m = theil_sen(T, F)
    keep = np.abs(F - c - m * T) <= tol
    for _ in range(3):
        if keep.sum() < 24:
            return None
        c, m, sec, sem, cov, r2, res = ols(T[keep], F[keep])
        keep = np.abs(F - c - m * T) <= tol
    if keep.sum() < 24:
        return None
    c, m, sec, sem, cov, r2, res = ols(T[keep], F[keep])
    if m <= 0:
        return None
    rho = np.corrcoef(res[:-1], res[1:])[0, 1] if len(res) > 3 else 0.0
    rho = float(np.clip(rho, 0, 0.95))
    infl = np.sqrt((1 + rho) / (1 - rho))
    sem *= infl; sec *= infl; cov *= infl ** 2
    d = G / (4 * np.pi * m / 3600.0) / 1000.0
    sd = d * sem / m
    t0 = -c / m
    st0 = np.sqrt(sec ** 2 / m ** 2 + c ** 2 * sem ** 2 / m ** 4 - 2 * c * cov / m ** 3)
    return dict(d=d, sd=sd, t0=t0, st0=st0, m=m, c=c, n=int(keep.sum()), ntot=len(T), r2=r2, rho=rho, T=T, F=F, keep=keep,
                span=(float(F[keep].min()), float(F[keep].max())))


def direction(E, D, R, f, ch, half=6):
    """A3: per bin, energy-weighted vector mean of alpha1 over +-half h about the bin's peak time; overall mean"""
    per = []; X = 0; Y = 0
    for k, p in ch:
        hs = np.arange(max(p - half, 0), min(p + half, E.shape[0] - 1) + 1)
        e = E[hs, k]; a = D[hs, k]; r = R[hs, k]
        ok = np.isfinite(e) & np.isfinite(a)
        if ok.sum() == 0:
            per.append((f[k], np.nan, np.nan, 0)); continue
        x = (e[ok] * np.sin(np.radians(a[ok]))).sum(); y = (e[ok] * np.cos(np.radians(a[ok]))).sum()
        X += x; Y += y
        rl = np.hypot(x, y) / e[ok].sum()
        per.append((f[k], float(np.degrees(np.arctan2(x, y)) % 360), float(np.nanmean(r[ok])), float(rl)))
    theta = float(np.degrees(np.arctan2(X, Y)) % 360)
    dirs = np.array([p[1] for p in per]); fs = np.array([p[0] for p in per])
    ok = np.isfinite(dirs)
    dev = angdiff(dirs[ok], theta)
    slope = np.polyfit(fs[ok], dev, 1)[0] if ok.sum() >= 3 else np.nan
    return dict(theta=theta, per=per, spread=float(np.std(dev)), rng=float(dev.max() - dev.min()) if ok.any() else np.nan,
                slope_per_001=float(slope * 0.01))


class Wind:
    def __init__(self):
        self.th, self.lat, self.lon, self.u, self.v, self.land = load_wind()
        self.LAT, self.LON = np.meshgrid(self.lat, self.lon, indexing='ij')
        self.geo = {}
        self.xyz = np.stack([np.cos(np.radians(self.LAT)) * np.cos(np.radians(self.LON)),
                             np.cos(np.radians(self.LAT)) * np.sin(np.radians(self.LON)), np.sin(np.radians(self.LAT))], -1)

    def geom(self, st):
        if st not in self.geo:
            blat, blon = BUOYS[st]
            r, brg = gc_dist_bearing(blat, blon, self.LAT, self.LON)
            _, beta = gc_dist_bearing(self.LAT, self.LON, blat, blon)
            self.geo[st] = (r, brg, beta)
        return self.geo[st]

    def blocked(self, st, lat, lon, n=600):
        """is there a land cell (mask >= 0.5) on the great circle from (lat,lon) to the buoy?"""
        blat, blon = BUOYS[st]
        la, lo = gc_points(lat, lon, blat, blon, n)
        j = np.abs(la[:, None] - self.lat[None, :]).argmin(1)
        i = np.round((lo % 360) / (self.lon[1] - self.lon[0])).astype(int) % len(self.lon)
        return bool((self.land[j, i] >= 0.5).any()), int((self.land[j, i] >= 0.5).sum())


def storm_rule(W, st, theta, f_c, t_c, sector=30.0, tol=18.0, rmin=1000.0, rmax=16000.0, latmax=65.0, stamp=0.0,
               areaw=False, uthr=10.0, rad=1500.0, dtc=24.0):
    r, brg, beta = W.geom(st)
    base = (W.land < 0.5) & (np.abs(W.LAT) <= latmax) & (r >= rmin) & (r <= rmax) & (np.abs(angdiff(brg, theta)) <= sector)
    travel = 4 * np.pi * r * 1000.0 * f_c / G / 3600.0
    th = W.th + stamp
    its = np.where((th >= t_c - travel[base].max() - tol - 1) & (th <= t_c - travel[base].min() + tol + 1))[0] if base.any() else []
    sb = np.sin(np.radians(beta)); cb = np.cos(np.radians(beta))
    I = []; J = []; K = []; UU = []
    for it in its:
        m = base & (np.abs(th[it] + travel - t_c) <= tol)
        if not m.any():
            continue
        jj, ii = np.where(m)
        U = W.u[it][m] * sb[m] + W.v[it][m] * cb[m]
        I.append(np.full(len(jj), it)); J.append(jj); K.append(ii); UU.append(U)
    if not I:
        return None
    I = np.concatenate(I); J = np.concatenate(J); K = np.concatenate(K); UU = np.concatenate(UU)
    COUNT['cands'] += len(UU)
    q = int(np.argmax(UU))
    Umax = float(UU[q]); la0 = W.lat[J[q]]; lo0 = W.lon[K[q]]; t0 = th[I[q]]
    dd, _ = gc_dist_bearing(la0, lo0, W.LAT[J, K], W.LON[J, K])
    near = (dd <= rad) & (np.abs(th[I] - t0) <= dtc)
    w = np.maximum(UU - uthr, 0.0) ** 2 * near
    if areaw:
        w = w * np.cos(np.radians(W.LAT[J, K]))
    blat, blon = BUOYS[st]
    out = dict(Umax=Umax, lat_max=float(la0), lon_max=float(lo0), t_max=float(t0), r_max=float(r[J[q], K[q]]), ncand=len(UU),
               nnear=int(near.sum()), npos=int((w > 0).sum()))
    far = ~((dd <= 2 * rad) & (np.abs(th[I] - t0) <= 2 * dtc))   # a RIVAL: the strongest candidate well outside the chosen storm
    if far.any():
        q2 = int(np.argmax(np.where(far, UU, -1e9)))
        out.update(rival_U=float(UU[q2]), rival_r=float(r[J[q2], K[q2]]), rival_lat=float(W.lat[J[q2]]), rival_lon=float(W.lon[K[q2]]), rival_t=float(th[I[q2]]))
    else:
        out.update(rival_U=np.nan, rival_r=np.nan, rival_lat=np.nan, rival_lon=np.nan, rival_t=np.nan)
    if w.sum() <= 0:
        out.update(lat=float(la0), lon=float(lo0), t=float(t0), r=float(r[J[q], K[q]]), brg=float(brg[J[q], K[q]]), weak=True,
                   r_wmean=float(r[J[q], K[q]]))
        return out
    v = (W.xyz[J, K] * w[:, None]).sum(0); v /= np.linalg.norm(v)
    la = float(np.degrees(np.arcsin(v[2]))); lo = float(np.degrees(np.arctan2(v[1], v[0])))
    rs, bs = gc_dist_bearing(blat, blon, la, lo)
    out.update(lat=la, lon=lo, t=float((w * th[I]).sum() / w.sum()), r=float(rs), brg=float(bs), weak=False,
               r_wmean=float((w * r[J, K]).sum() / w.sum()))
    return out


def describe(st, f, E, D, R, S, ch, W=None, verbose=True):
    a2 = read_bins(S, f, ch, 'peak'); a2c = read_bins(S, f, ch, 'cent')
    a1 = read_classical(E, f, ch)
    dr = direction(E, D, R, f, ch)
    out = dict(st=st, ch=ch, a1=a1, a2=a2, a2c=a2c, dir=dr)
    f_c = 0.5 * (f[ch[0][0]] + f[ch[-1][0]])
    out['f_c'] = f_c
    if a1 is not None:
        out['t_c'] = a1['t0'] + f_c / a1['m']
        if W is not None:
            out['storm'] = storm_rule(W, st, dr['theta'], f_c, out['t_c'])
    if verbose:
        print('RIDGE at', st, 'bins %.4f..%.4f' % (f[ch[0][0]], f[ch[-1][0]]), 'n bins', len(ch))
        for (k, p), pr, tc in zip(ch, dr['per'], a2c['ts']):
            print('   f=%.4f  t_peak %s  E_smooth %.2f  t_centre %s  dir %5.1f  r1 %.2f  R %.2f' % (f[k], hstr(p), S[p, k], hstr(tc), pr[1], pr[2], pr[3]))
        if a1:
            print(' A1 classical: n kept %d of %d hours with a peak; m=%.4e Hz/h; d = %.0f +- %.0f km; t0 = %s +- %.1f h; r2 %.3f; rho %.2f; f span %.4f..%.4f'
                  % (a1['n'], a1['ntot'], a1['m'], a1['d'], a1['sd'], hstr(a1['t0']), a1['st0'], a1['r2'], a1['rho'], a1['span'][0], a1['span'][1]))
        else:
            print(' A1 classical: failed')
        print(' A2 by bins (time of max): d = %.0f +- %.0f km; t0 = %s +- %.1f h; r2 %.3f; rms %.1f h; n %d' % (a2['d'], a2['sd'], hstr(a2['t0']), a2['st0'], a2['r2'], a2['rms'], a2['n']))
        print(' A2 by bins (centre in time): d = %.0f +- %.0f km; t0 = %s +- %.1f h; r2 %.3f' % (a2c['d'], a2c['sd'], hstr(a2c['t0']), a2c['st0'], a2c['r2']))
        print(' A3 direction: theta = %.1f; std across bins %.1f; range %.1f; slope %.1f deg per 0.01 Hz' % (dr['theta'], dr['spread'], dr['rng'], dr['slope_per_001']))
        if 'storm' in out and out['storm']:
            s = out['storm']
            print(' B2 fixed rule: f_c %.4f t_c %s; candidates %d; U_max %.1f m/s at %.1f %.1f, %s, r %.0f km' % (f_c, hstr(out['t_c']), s['ncand'], s['Umax'], s['lat_max'], s['lon_max'], hstr(s['t_max']), s['r_max']))
            print('    centre: lat %.1f lon %.1f time %s r_storm %.0f km bearing %.1f (weighted mean of r: %.0f); n near %d, with weight %d; weak %s'
                  % (s['lat'], s['lon'], hstr(s['t']), s['r'], s['brg'], s['r_wmean'], s['nnear'], s['npos'], s['weak']))
            if a1:
                print('    ratios: A1/r_storm = %.3f   A2/r_storm = %.3f  (A2 centre: %.3f)' % (a1['d'] / s['r'], a2['d'] / s['r'], a2c['d'] / s['r']))
                print('    t0(A1) - t_storm = %.1f h ; t0(A2) - t_storm = %.1f h' % (a1['t0'] - s['t'], a2['t0'] - s['t']))
    return out


if __name__ == '__main__':
    W = Wind()
    print('wind: times', len(W.th), hstr(W.th[0]), hstr(W.th[-1]), 'lat', W.lat[0], W.lat[-1], 'lon', W.lon[0], W.lon[-1],
          'u range', W.u.min(), W.u.max(), 'land cells', int((W.land >= 0.5).sum()), 'of', W.land.size)
    res = {}
    for st in ['51004', '51101', '51002']:
        f, E, D, R, ts = load_buoy(st)
        S = smooth(E)
        chs = chains(S, f)
        print('\n=====', st, ': chains in the year', len(chs), '; record minute offset mean %.2f h' % np.mean(ts - np.round(ts)))
        for ch in chs:
            t1 = ch[0][1]
            if 4680 <= t1 <= 4896:   # 15 Jul 00:00 .. 24 Jul 00:00
                res[st] = describe(st, f, E, D, R, S, ch, W)
                a1 = res[st]['a1']
                if a1:
                    # block bootstrap of A1 (12 h blocks)
                    rng = np.random.default_rng(1)
                    T = a1['T'][a1['keep']]; F = a1['F'][a1['keep']]
                    nb = int(np.ceil(len(T) / 12)); ds = []; t0s = []
                    for _ in range(2000):
                        st_ = rng.integers(0, len(T) - 12 + 1, nb)
                        idx = (st_[:, None] + np.arange(12)[None, :]).ravel()
                        c, m, *_ = ols(T[idx], F[idx])
                        if m > 0:
                            ds.append(G / (4 * np.pi * m / 3600) / 1000); t0s.append(-c / m)
                    print('    A1 block bootstrap (12 h blocks, %d resamples): d sd %.0f km (16-84%%: %.0f..%.0f); t0 sd %.1f h' % (len(ds), np.std(ds), np.percentile(ds, 16), np.percentile(ds, 84), np.std(t0s)))
                    # A1 with bin-centre peaks (no refinement)
                    a1b = read_classical(E, f, ch, refine=False)
                    if a1b:
                        print('    A1 with unrefined bin-centre peaks: d = %.0f +- %.0f km, t0 %s' % (a1b['d'], a1b['sd'], hstr(a1b['t0'])))
    print('COUNT', COUNT)
