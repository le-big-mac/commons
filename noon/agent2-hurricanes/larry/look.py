"""look.py -- AFTER THE FACT: every six hours from 5 to 12 September 2021, at each buoy: the loudest band (period, s), the energy in the bands of 19 to 10 s
(m2), and the storm's distance by the track (km)."""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import *
tr = track(); print('time (UTC)     ' + '   '.join('%s: period  m2    km ' % b for b in BUOY))
D = {b: read(b, 'w') for b in BUOY}; KM = {b: dist_from(b, tr)[0] for b in BUOY}
for h in range(0, 7 * 24 + 1, 6):
    tt = T(2021, 9, 5) + h * 3600; row = []
    for b in BUOY:
        t, f, w = D[b]; sel = np.where((f >= F_LO) & (f <= F_HI))[0]; i = np.argmin(np.abs(t - tt)); s = np.nan_to_num(w[i, sel]); km = np.interp(tt, tr[0], KM[b])
        row.append('%5.1f %6.2f %5.0f' % (1 / f[sel][np.argmax(s)], s.sum() * 0.005, km))
    print(when(tt) + '   ' + '           '.join(row))
