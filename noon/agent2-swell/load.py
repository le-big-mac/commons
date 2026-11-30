"""load.py : read NDBC historical spectral files (one station, one year) into arrays.  The files are downloaded data: they are only read.
    swden (w): spectral density, m^2/Hz;  swdir (d): alpha1, the mean direction the waves COME FROM, degrees from true north;  swr1 (j): r1 (x 0.01)."""
import gzip, os, calendar, numpy as np
DATA = os.path.expanduser('~/swell-data/ndbc')
def read(station, year, kind='w'):
    """-> (times [seconds since 1970 UTC], freqs [Hz], values [time x freq], NaN where the file has 999.00)"""
    L = gzip.open(os.path.join(DATA, '%s%s%d.txt.gz' % (station, kind, year)), 'rt').read().split('\n')
    head = L[0].split(); assert head[0] in ('#YY', 'YYYY') and head[4] == 'mm', head[:6]
    f = np.array([float(x) for x in head[5:]]); t = []; v = []
    for l in L[1:]:
        p = l.split()
        if len(p) != 5 + len(f): continue
        t.append(calendar.timegm((int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), 0))); v.append([float(x) for x in p[5:]])
    v = np.array(v); v[v >= 999] = np.nan
    return np.array(t, dtype=float), f, v
if __name__ == '__main__':
    import sys
    for s in sys.argv[1:]:
        t, f, e = read(s, 2022); dt = np.diff(t)
        print(s, len(t), 'spectra;', len(f), 'frequencies; steps of', sorted(set(np.round(dt / 60).astype(int)))[:6], 'minutes; gaps over 3 h:', int((dt > 3 * 3600).sum()), '; longest gap %.1f days' % (dt.max() / 86400), '; NaN share %.3f' % np.isnan(e).mean())
