"""dedisp.py STATION [STATION ...] : each ridge found by detect.py, read by DE-DISPERSION, as radio astronomers find a pulsar's distance
measure.  A storm at distance d that sends out every frequency with the same history in time, a(tau), is seen at the buoy as
E(t, f) = S(f) a(t - 4 pi d f / g): each frequency's history arrives late by an amount proportional to its frequency.  So: undo the delay for
a trial distance, and ask how well the histories of the frequency bins then lie on top of one another; the distance at which they agree best
is the estimate, the place of the pile's top is when the waves left, and the pile's width is how long the storm sent them.  Buoy data only.
Rules (frozen before any wind field was fetched):
  window   from 36 h before the ridge's first supporting point to 60 h after its last; bins from the ridge's lowest frequency to its
           highest, at least 0.04 and at most 0.105 Hz
  history  each bin's density on a grid of one hour (gaps up to 3 h filled by a straight line), smoothed over 5 h, less its 20th percentile
           in the window (not below zero), divided by its sum: every bin weighs the same
  score    for d from 1,000 to 20,000 km in steps of 1 %: the sum over emission time of the SQUARE of the sum of the shifted histories
  error    the same with each bin left out in turn (jackknife)"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, numpy as np
sys.path.insert(0, HERE); import load, geo
G = 9.81; DS = 1e6 * 1.01 ** np.arange(0, int(math.log(20) / math.log(1.01)) + 1)
def histories(t, f, e, o):
    W0, W1 = o['first'] - 36 * 3600, o['last'] + 60 * 3600; grid = np.arange(math.ceil(W0 / 3600) * 3600.0, W1, 3600.0)
    bins = [i for i in range(len(f)) if max(0.04, o['f_lo'] - 0.0025) <= f[i] <= min(0.105, o['f_hi'] + 0.0025)]
    m = (t >= W0 - 4 * 3600) & (t <= W1 + 4 * 3600); tt = t[m]; H = []
    gapok = np.array([np.min(np.abs(tt - g)) <= 1.5 * 3600 for g in grid])
    for i in bins:
        x = np.interp(grid, tt, e[m, i]); x = np.convolve(x, np.ones(5) / 5, mode='same'); x = np.maximum(x - np.percentile(x, 20), 0); x[~gapok] = 0
        H.append(x / x.sum() if x.sum() > 0 else x)
    return grid, np.array([f[i] for i in bins]), np.array(H), bins
def stack(grid, fb, H, d, tau):
    c = 4 * math.pi * d / G; s = np.zeros(len(tau))
    for fi, h in zip(fb, H): s += np.interp(tau + c * fi, grid, h, left=0, right=0)
    return s
def best(grid, fb, H):
    P = []
    for d in DS:
        c = 4 * math.pi * d / G; tau = np.arange(grid[0] - c * fb.max(), grid[-1] - c * fb.min(), 3600.0); s = stack(grid, fb, H, d, tau); P.append((s ** 2).sum())
    P = np.array(P); k = int(np.argmax(P)); return DS[k], P
def run(st, yr=2022, verbose=True):
    t, f, e = load.read(st, yr); td, fd, a1 = load.read(st, yr, 'd'); ev = json.load(open(HERE + 'events-%s-%d.json' % (st, yr))); res = []
    for o in ev:
        grid, fb, H, bins = histories(t, f, e, o)
        if len(fb) < 5: res.append(dict(o, dd_bins=len(fb))); continue
        d, P = best(grid, fb, H); n = len(fb)
        jk = np.array([best(grid, np.delete(fb, j), np.delete(H, j, axis=0))[0] for j in range(n)]); se = math.sqrt((n - 1) / n * ((jk - jk.mean()) ** 2).sum())
        c = 4 * math.pi * d / G; tau = np.arange(grid[0] - c * fb.max(), grid[-1] - c * fb.min(), 3600.0); s = stack(grid, fb, H, d, tau); kp = int(np.argmax(s)); half = s >= s[kp] / 2
        a = kp
        while a > 0 and half[a - 1]: a -= 1
        b = kp
        while b < len(s) - 1 and half[b + 1]: b += 1
        cm = (tau[a:b + 1] * s[a:b + 1]).sum() / s[a:b + 1].sum()
        # direction: alpha1 where each bin's history is within its half-height pile, weighted by the history
        dd = []; ww = []
        for fi, h, i in zip(fb, H, bins):
            tt = tau[a:b + 1] + c * fi; w = np.interp(tt, grid, h, left=0, right=0)
            for tq, wq in zip(tt, w):
                j = int(np.argmin(np.abs(td - tq)))
                if abs(td[j] - tq) <= 1.5 * 3600 and not np.isnan(a1[j, i]) and wq > 0: dd.append(a1[j, i]); ww.append(wq)
        rr = np.radians(np.array(dd)); ww = np.array(ww); th = math.degrees(math.atan2((ww * np.sin(rr)).sum(), (ww * np.cos(rr)).sum())) % 360; R = math.hypot((ww * np.sin(rr)).sum(), (ww * np.cos(rr)).sum()) / ww.sum()
        la, lo = geo.dest(*geo.BUOY[st], th, d / 1000)
        res.append(dict(o, dd_bins=n, dd_d_km=d / 1000, dd_se_km=se / 1000, dd_t=cm, dd_t_utc=time.strftime('%Y-%m-%d %H:%M', time.gmtime(cm)), dd_start=float(tau[a]), dd_end=float(tau[b]), dd_width_h=(tau[b] - tau[a]) / 3600,
                        dd_dir=th, dd_R=R, dd_lat=la, dd_lon=lo, dd_contrast=float(P.max() / np.median(P))))
        if verbose:
            la0, lo0 = geo.dest(*geo.BUOY[st], o['dir_from'], o['d_km'])
            print('  arrives %s | ridge line %6.0f km, left %s -> %5.1f %7.1f | de-dispersed (%2d bins) %6.0f +- %4.0f km, left %s (sent for %3.0f h), from %3.0f (R %.2f) -> %5.1f %7.1f  contrast %.2f'
                  % (o['first_utc'][5:], o['d_km'], o['t0_utc'][5:], la0, lo0, n, d / 1000, se / 1000, res[-1]['dd_t_utc'][5:], res[-1]['dd_width_h'], th, R, la, lo, res[-1]['dd_contrast']))
    return res
if __name__ == '__main__':
    for st in sys.argv[1:]: print(st); json.dump(run(st), open(HERE + 'events3-%s-2022.json' % st, 'w'), indent=1)
