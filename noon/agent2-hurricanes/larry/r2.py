"""r2.py STORM-ID -- a second reading of the onsets, made AFTER the sheet on Larry failed and looked at on Larry first: the onset line is laid only through the
bins from the LOUD bin (the one whose three-record mean reaches the largest density in the window) towards shorter waves.  (The longer bins begin late because
the storm makes them late, not because they travel slowly.)  Everything else is lib.py's.  With a storm's id, a window and a background window:
   python -I r2.py AL122021 2021-09-03 2021-09-12 2021-08-20 2021-09-01"""
import os, sys, calendar, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import *
sid = sys.argv[1]; day = lambda s: float(calendar.timegm(tuple(int(x) for x in s.split('-')) + (0, 0, 0))); W0, W1, B0, B1 = (day(x) for x in sys.argv[2:6])
tr = track(sid); print('%s: %d fixes, %s to %s; first with 100 kt or more: %s' % (sid, len(tr[0]), when(tr[0][0]), when(tr[0][-1]), when(tr[0][np.argmax(tr[3] >= 100)]) if (tr[3] >= 100).any() else 'never')); res = {}
for b in BUOY:
    t, f, w = read(b, 'w'); km, _ = dist_from(b, tr); sel = np.where((f >= F_LO) & (f <= F_HI))[0]; fs = f[sel]; d = np.nan_to_num(w[:, sel])
    bg = np.array([np.nanmedian(w[(t >= B0) & (t < B1), k]) for k in sel]); idx = np.where((t >= W0) & (t <= W1))[0]; onset = []; top = []
    for j in range(len(sel)):
        ok = (d[:, j] > 3 * bg[j]) & (d[:, j] > 0.05); on = None
        for i in idx:
            if i + 6 <= len(t) and ok[i:i + 6].all() and t[i + 5] - t[i] <= 6 * 3600: on = t[i]; break
        onset.append(on); sm = np.convolve(d[:, j], np.ones(3) / 3, mode='same'); top.append(sm[idx].max())
    loud = int(np.argmax(top)); got = [(fs[j], onset[j]) for j in range(loud, len(sel)) if onset[j] is not None and onset[j] > W0 + 3600]
    line = None
    if len(got) >= 5:
        x = np.array([a for a, _ in got]); y = np.array([c for _, c in got]); k, t0 = np.polyfit(x, y, 1); dist = k * G / (4 * np.pi) / 1000; rho = float(np.corrcoef(np.argsort(np.argsort(x)), np.argsort(np.argsort(y)))[0, 1])
        tk = float(np.interp(t0, tr[0], km)) if tr[0][0] <= t0 <= tr[0][-1] else None; line = {'km': float(dist), 't0': float(t0), 'rho': rho, 'track_km': tk, 'ratio': dist / tk if tk else None, 'n': len(got)}
    res[b] = line
    print('buoy %s: loud bin %.1f s (%.1f m2/Hz); nearest the storm %.0f km on %s; %s' % (b, 1 / fs[loud], top[loud], km.min(), when(tr[0][np.argmin(km)]),
          ('onset line through %d bins from there: %.0f km, left on %s, rank correlation %.2f; %s' % (line['n'], line['km'], when(line['t0']), line['rho'], ('the track then %.0f km: ratio %.2f' % (line['track_km'], line['ratio'])) if line['track_km'] else 'no fix of the track then')) if line else 'fewer than five bins with an onset inside the window: no line'))
json.dump(res, open(os.path.join(HERE, 'r2.%s.json' % sid), 'w'), indent=0)
rs = [r['ratio'] for r in res.values() if r and r['ratio']]; print('ratios that exist: %s' % ' '.join('%.2f' % x for x in rs))
