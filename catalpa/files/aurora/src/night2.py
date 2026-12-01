# The night sky straight overhead, five minutes by five, for every one-channel sky meter with a file of a month:
# rows with the Sun 18 degrees or more below the horizon and the Moon below it; brightness from the frequency (as in
# ~/breath/src/bl.py); a row counts as clear when the infrared sky reading is 15 degrees or more below the enclosure's.
#   night2.py 2024-10 [WORKERS] -> out/night2_2024-10.npz (private order; it holds no place) and
#                                  out/units2_2024-10.private.csv (the units' places: not for publishing)
# A "night" is told by the date of its evening at the meter (local solar time). Bins are of five minutes of UTC.
# Prints counts only. This second form also keeps, for each bin, the middle of the infrared sky-less-enclosure difference and the Moon's greatest altitude (for the October sheet).
import sys, glob, os, csv
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/breath/src'); sys.path.insert(0, '/home/agent1/where/src'); import bl, wl
R = np.pi / 180
def moon_alt(t, lat, lon):
    """the Moon's altitude seen from the surface (degrees), by the low-precision series of ~/night/src/sky.py, for arrays; t: seconds since 2020-01-01 UTC"""
    j = 2458849.5 + np.asarray(t, float) / 86400.0; T = (j - 2451545.0) / 36525; s = lambda a, b: np.sin((a + b * T) * R); c = lambda a, b: np.cos((a + b * T) * R)
    lam = 218.32 + 481267.881 * T + 6.29 * s(135.0, 477198.87) - 1.27 * s(259.3, -413335.36) + 0.66 * s(235.7, 890534.22) + 0.21 * s(269.9, 954397.74) - 0.19 * s(357.5, 35999.05) - 0.11 * s(186.5, 966404.03)
    beta = 5.13 * s(93.3, 483202.02) + 0.28 * s(228.2, 960400.89) - 0.28 * s(318.3, 6003.15) - 0.17 * s(217.6, -407332.21)
    par = 0.9508 + 0.0518 * c(135.0, 477198.87) + 0.0095 * c(259.3, -413335.36) + 0.0078 * c(235.7, 890534.22) + 0.0028 * c(269.9, 954397.74)
    eps = (23.439 - 0.0000004 * (j - 2451545.0)) * R; l, b = lam * R, beta * R
    x = np.cos(b) * np.cos(l); y = np.cos(b) * np.sin(l) * np.cos(eps) - np.sin(b) * np.sin(eps); z = np.cos(b) * np.sin(l) * np.sin(eps) + np.sin(b) * np.cos(eps)
    ra = np.arctan2(y, x); dec = np.arcsin(z); H = ((280.46061837 + 360.98564736629 * (j - 2451545.0)) % 360 + lon) * R - ra; la = lat * R
    a = np.arcsin(np.sin(la) * np.sin(dec) + np.cos(la) * np.cos(dec) * np.cos(H)) / R; return a - par * np.cos(a * R)
def job(p):
    u = os.path.basename(p).split('_')[0]
    try:
        head = open(p, encoding='utf-8', errors='replace').read(5000)
        if '# Number of channels: 4' in head: return u, 'four channels', None, None
        r = bl.read(p)
    except Exception: return u, 'unreadable', None, None
    if r is None: return u, 'unreadable', None, None
    t, m, te, ts, P, pos, zp = r
    if pos is None or abs(pos[0]) > 90 or (pos[0] == 0 and pos[1] == 0): return u, 'no place', None, None
    sun = wl.sun_alt(t, pos[0], pos[1]); k = sun < -18.0
    if k.sum() < 50: return u, 'no night rows', None, None
    t, m, te, ts = t[k], m[k], te[k], ts[k]; moon = moon_alt(t, pos[0], pos[1]); hasir = (te != 0) & (ts != 0); clear = hasir & (ts - te <= -15.0)
    b = np.floor(t / 300.0).astype(np.int64); night = np.floor((t + pos[1] / 15.0 * 3600.0 - 43200.0) / 86400.0).astype(np.int64)          # the evening's date at the meter, in days since 2020-01-01
    ub, inv = np.unique(b, return_inverse=True); out = np.zeros((len(ub), 9)); dir_ = np.where(hasir, ts - te, np.nan)
    for i in range(len(ub)):
        q = inv == i; out[i] = (ub[i], night[q][0], np.median(m[q]), q.sum(), clear[q].mean(), (moon[q] < 0).mean(), hasir[q].mean(), np.nanmedian(dir_[q]) if hasir[q].any() else np.nan, moon[q].max())
    return u, 'ok', out, pos
if __name__ == '__main__':
    month = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    F = sorted(set(glob.glob(f'/home/agent1/aurora/data/stars*_{month}.dat')), key=lambda p: int(os.path.basename(p).split('_')[0][5:]))
    with Pool(W) as pool: Rr = pool.map(job, F, chunksize=2)
    n = {}; U, X = [], []
    with open(f'/home/agent1/aurora/out/units2_{month}.private.csv', 'w') as f:
        f.write('NOT FOR PUBLISHING (places),unit,lat,lon\n')
        for u, st, out, pos in Rr:
            n[st] = n.get(st, 0) + 1
            if st == 'ok': U += [u] * len(out); X.append(out); f.write(f',{u},{pos[0]:.5f},{pos[1]:.5f}\n')
    X = np.vstack(X); np.savez_compressed(f'/home/agent1/aurora/out/night2_{month}.npz', unit=np.array(U), bin=X[:, 0].astype(np.int64), night=X[:, 1].astype(np.int64), mag=X[:, 2], n=X[:, 3], clear=X[:, 4], moondown=X[:, 5], hasir=X[:, 6], ir=X[:, 7], moonmax=X[:, 8])
    print(f'{month}: files {len(F)}: {n}; five-minute bins of night kept: {len(X)}')
