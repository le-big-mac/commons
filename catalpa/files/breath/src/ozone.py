# Daily total ozone from NASA's level-3 grids (OMPS on NOAA-20; 1 degree; Dobson units; 0 where nothing was measured),
# as served by NASA Ozone Watch, and what it was at a given place and instant.
#
#   read_grid(path)            one day's grid: array (180, 360), rows south to north, columns west to east, nan for 0
#   Store(folder)              every day's grid in a folder (files named by fetch_ozone.py: o3_YYYYMMDD.txt)
#   Store.series(lat, lon)     the daily values of the cell holding a place (a missing day filled from the mean of the
#                              eight cells round it that day, else left nan), and their anomalies: each day's value less
#                              the middle of the values within 15 days either side (10 or more of them, the day itself
#                              left out)
#   Store.at(lat, lon, t)      value and anomaly at instants t (seconds since 2020-01-01 UTC): straight lines in time
#                              between the daily values, each day's grid taken as holding at 13:30 local solar time of
#                              its date at that longitude (the satellite's afternoon pass)
import os, re, glob, datetime as dt
import numpy as np
EPOCH = dt.datetime(2020, 1, 1); WINDOW = 15; LEAST = 10
def read_grid(path):
    L = open(path, encoding='ascii', errors='replace').read().split('\n')
    body = L[3:]; vals = []
    for line in body:
        s = line[1:76] if len(line) > 1 else ''                   # one leading space, then fields of three characters, 25 to a line
        s = s.split('lat')[0]
        for i in range(0, len(s), 3):
            f = s[i:i + 3].strip()
            if f: vals.append(int(f))
    a = np.array(vals, float)
    if a.size != 180 * 360: raise ValueError(f'{path}: {a.size} values, not 64800')
    a = a.reshape(180, 360); a[a <= 0] = np.nan
    return a
class Store:
    def __init__(self, folder):
        self.days = {}                                             # days since EPOCH -> grid
        for p in sorted(glob.glob(os.path.join(folder, 'o3_????????.txt'))):
            d = dt.datetime.strptime(os.path.basename(p)[3:11], '%Y%m%d')
            try: self.days[(d - EPOCH).days] = read_grid(p)
            except Exception as e: print(f'NOT READ {os.path.basename(p)}: {e}')
        self.d0 = min(self.days); self.d1 = max(self.days); self._cache = {}
    def series(self, lat, lon):
        i = int(np.clip(np.floor(lat + 90.0), 0, 179)); j = int(np.floor(((lon + 180.0) % 360.0))) % 360
        if (i, j) in self._cache: return self._cache[(i, j)]
        n = self.d1 - self.d0 + 1; v = np.full(n, np.nan)
        for d, g in self.days.items():
            x = g[i, j]
            if np.isnan(x):
                nb = [g[ii, jj % 360] for ii in (i - 1, i, i + 1) for jj in (j - 1, j, j + 1) if 0 <= ii < 180 and not (ii == i and jj % 360 == j)]
                nb = [y for y in nb if not np.isnan(y)]
                if len(nb) >= 3: x = float(np.mean(nb))
            v[d - self.d0] = x
        a = np.full(n, np.nan)
        for k in range(n):
            if np.isnan(v[k]): continue
            w = np.r_[v[max(0, k - WINDOW):k], v[k + 1:k + WINDOW + 1]]; w = w[~np.isnan(w)]
            if len(w) >= LEAST: a[k] = v[k] - np.median(w)
        self._cache[(i, j)] = (v, a); return v, a
    def at(self, lat, lon, t):
        """value and anomaly at instants t for one place"""
        v, a = self.series(lat, lon); t = np.atleast_1d(np.asarray(t, float))
        # the grid of day d holds at 13:30 local solar time: UTC seconds = d*86400 + 13.5 h - lon/15 h
        x = (t - (13.5 - lon / 15.0) * 3600.0) / 86400.0 - self.d0      # in days from the first grid's instant
        k = np.floor(x).astype(int); f = x - k; n = len(v)
        ok = (k >= 0) & (k + 1 < n); val = np.full(len(t), np.nan); an = np.full(len(t), np.nan)
        kk = np.clip(k, 0, n - 2)
        val[ok] = (v[kk] * (1 - f) + v[kk + 1] * f)[ok]; an[ok] = (a[kk] * (1 - f) + a[kk + 1] * f)[ok]
        return val, an
