"""tmax.py : for each ridge found by detect.py, the OTHER reading of the same ridge: for every frequency bin, the hour at which that bin's
density was greatest; a line through those (time against frequency) has slope 4 pi d / g.  If a storm sends out every frequency with the
same time history (whatever its length), this reading gives the true distance, while the peak frequency at each hour runs from the front of
the arrival at low frequencies to its back at high ones and so overstates the distance by about g * duration / (4 pi * band).  Buoy data only."""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, json, math, time, numpy as np
sys.path.insert(0, HERE); import load, geo
G = 9.81
def smooth(x, t, half=2.5 * 3600):
    out = np.empty_like(x)
    for k in range(len(t)):
        m = np.abs(t - t[k]) <= half; out[k] = np.nanmean(x[m])
    return out
def run(st, yr, verbose=True):
    t, f, e = load.read(st, yr); td, fd, a1 = load.read(st, yr, 'd'); ev = json.load(open(HERE + 'events-%s-%d.json' % (st, yr))); res = []
    for o in ev:
        s = o['slope_hz_per_day'] / 86400; bins = [i for i in range(len(f)) if o['f_lo'] - 0.0025 <= f[i] <= o['f_hi'] + 0.0025]
        T = []; F = []; W = []; D = []
        for i in bins:
            tc = o['t0'] + f[i] / s                      # where the fitted ridge crosses this bin
            m = (t >= tc - 30 * 3600) & (t <= tc + 30 * 3600)
            if m.sum() < 20: continue
            x = smooth(e[m, i], t[m]); k = int(np.argmax(x))
            if k == 0 or k == len(x) - 1: continue        # the greatest value at the window's edge is no maximum
            T.append(t[m][k]); F.append(f[i]); W.append(x[k])
            j = int(np.argmin(np.abs(td - t[m][k]))); D.append(a1[j, i])
        if len(T) < 5: res.append(dict(o, tmax_n=len(T))); continue
        T = np.array(T); F = np.array(F); A = np.vstack([F - F.mean(), np.ones(len(F))]).T; coef, *_ = np.linalg.lstsq(A, T, rcond=None); b, tbar = coef
        r = T - A @ coef; sig = math.sqrt((r ** 2).sum() / (len(T) - 2)); se_b = sig / math.sqrt(((F - F.mean()) ** 2).sum())
        d = G * b / (4 * math.pi); t0 = tbar - b * F.mean()
        Dd = np.array(D); ok = ~np.isnan(Dd); rr = np.radians(Dd[ok]); w = np.array(W)[ok]; th = math.degrees(math.atan2((w * np.sin(rr)).sum(), (w * np.cos(rr)).sum())) % 360
        res.append(dict(o, tmax_n=len(T), tmax_d_km=d / 1000, tmax_se_d_km=G * se_b / (4 * math.pi) / 1000, tmax_t0=t0, tmax_t0_utc=time.strftime('%Y-%m-%d %H:%M', time.gmtime(t0)), tmax_rms_h=sig / 3600, tmax_dir=th))
    if verbose:
        for o in res:
            if 'tmax_d_km' not in o: print('  arrives %s: too few bins' % o['first_utc'][5:]); continue
            la, lo = geo.dest(*geo.BUOY[st], o['tmax_dir'], o['tmax_d_km']); la0, lo0 = geo.dest(*geo.BUOY[st], o['dir_from'], o['d_km'])
            print('  arrives %s  peak-at-each-hour: %6.0f km, left %s, -> %5.1f %7.1f | greatest-hour-of-each-bin (%2d bins): %6.0f +- %4.0f km, left %s, from %3.0f -> %5.1f %7.1f (scatter %4.1f h)'
                  % (o['first_utc'][5:], o['d_km'], o['t0_utc'][5:], la0, lo0, o['tmax_n'], o['tmax_d_km'], o['tmax_se_d_km'], o['tmax_t0_utc'][5:], o['tmax_dir'], la, lo, o['tmax_rms_h']))
    return res
if __name__ == '__main__':
    for st in sys.argv[1:]: print(st); json.dump(run(st, 2022), open(HERE + 'events2-%s-2022.json' % st, 'w'), indent=1)
