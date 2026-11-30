"""east2.py BUOY -- the second reading, fixed before buoys 51002 and 51101 were looked at by direction: the eastward part of a bin is E r1 sin(a) (density,
first moment, mean direction the waves come from), never below zero, in a three-hour running mean.  Prints, for each bin, the hour of its largest value
within each window named in the sheet."""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.expanduser('~/swell'))
from measure import T, when
import load
st = sys.argv[1]; t, f, w = load.read(st, 2022, 'w'); t2, _, d = load.read(st, 2022, 'd'); t3, _, r = load.read(st, 2022, 'j')
c = np.intersect1d(np.intersect1d(t, t2), t3); w = w[np.isin(t, c)]; d = d[np.isin(t2, c)]; r = r[np.isin(t3, c)]; t = c
if np.nanmax(r) > 1.5: r = r * 0.01
sel = (t >= T(2022, 7, 3)) & (t <= T(2022, 7, 19)); t, w, d, r = t[sel], w[sel], d[sel], r[sel]
east = np.nan_to_num(np.clip(w * r * np.sin(np.radians(d)), 0, None)); sm = np.array([np.convolve(east[:, k], np.ones(3) / 3, mode='same') for k in range(len(f))]).T
print('buoy %s: %d records, 3 to 19 July 2022; steps (minutes) %s' % (st, len(t), sorted(set(np.round(np.diff(t) / 60).astype(int)))[:4]))
WIN = {'12 July 00:00 to 17 July 00:00': (T(2022, 7, 12), T(2022, 7, 17)), '12 July 00:00 to 18 July 00:00': (T(2022, 7, 12), T(2022, 7, 18)), '11 July 00:00 to 15 July 12:00': (T(2022, 7, 11), T(2022, 7, 15, 12))}
for name, (a, b) in WIN.items():
    print('largest eastward part within ' + name + ':')
    for k in range(len(f)):
        if 0.057 <= f[k] <= 0.101:
            i = np.where((t >= a) & (t <= b))[0]; j = i[np.argmax(sm[i, k])]; print('   %.4f Hz (%4.1f s): %s   (%.2f; the median of 3 to 9 July: %.2f)' % (f[k], 1 / f[k], when(t[j]), sm[j, k], np.median(sm[(t >= T(2022, 7, 3)) & (t < T(2022, 7, 9)), k])))
