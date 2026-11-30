"""east.py -- AFTER THE FACT (the sealed sheet had failed): a second way of parting the waves from the east from the swell from the south, which share
the buoy's bins.  The buoy gives, bin by bin, the density E, the mean direction a the waves come from and the first moment r1.  If a bin holds waves from
the east (90 degrees) and waves from the south (180), each narrow, then the eastward part is E r1 sin(a) and the southward part is -E r1 cos(a).
Prints, for each bin, when the eastward part first rises and when it is largest, 9 to 16 July, beside what the storms' tracks would give."""
import json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.expanduser('~/swell'))
from measure import T, when, G
import load
st = '51004'; t, f, w = load.read(st, 2022, 'w'); t2, _, d = load.read(st, 2022, 'd'); t3, _, r = load.read(st, 2022, 'j')
c = np.intersect1d(np.intersect1d(t, t2), t3); w = w[np.isin(t, c)]; d = d[np.isin(t2, c)]; r = r[np.isin(t3, c)]; t = c
if np.nanmax(r) > 1.5: r = r * 0.01
sel = (t >= T(2022, 7, 3)) & (t <= T(2022, 7, 18)); t, w, d, r = t[sel], w[sel], d[sel], r[sel]
east = np.clip(w * r * np.sin(np.radians(d)), 0, None); south = np.clip(-w * r * np.cos(np.radians(d)), 0, None)
np.savez(os.path.join(HERE, 'east.npz'), t=t, f=f, east=east, south=south, dens=w)
tr = json.load(open(os.path.join(HERE, 'track.json'))); tt = np.array([x['unix'] for x in tr], float); km = np.array([x['km'] for x in tr])
bins = [k for k in range(len(f)) if 0.057 <= f[k] <= 0.111]
print('bin      period  eastward part: median 3-9 July | 11 July | 12 | 13 | 14 | 15 | 16 July (daily means)   largest (9 July to 16 July 06:00)        from Darby at its strongest (11 July 18:00, 2,996 km) the bin would arrive')
for k in bins:
    bg = np.nanmedian(east[(t >= T(2022, 7, 3)) & (t < T(2022, 7, 9)), k]); days = [np.nanmean(east[(t >= T(2022, 7, dd)) & (t < T(2022, 7, dd + 1)), k]) for dd in (11, 12, 13, 14, 15, 16)]
    win = (t >= T(2022, 7, 9)) & (t <= T(2022, 7, 16, 6)); i = np.where(win)[0][np.nanargmax(east[win, k])]
    arr = T(2022, 7, 11, 18) + 2996e3 * 4 * np.pi * f[k] / G
    print('%.4f  %5.1f s   %5.2f | %s   %6.2f on %s   %s' % (f[k], 1 / f[k], bg, ' '.join('%5.2f' % x for x in days), east[i, k], when(t[i]), when(arr)))
