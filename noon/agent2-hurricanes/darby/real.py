"""real.py -- the rules of measure.py on buoy 51004's own record of July 2022 (NDBC: density, and the mean direction the waves come from)."""
import os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.expanduser('~/swell'))
from measure import measure, T
import load
st = sys.argv[1] if len(sys.argv) > 1 else '51004'
t, f, w = load.read(st, 2022, 'w'); t2, f2, d = load.read(st, 2022, 'd'); assert len(f) == len(f2) and np.allclose(f, f2)
common = np.intersect1d(t, t2); w = w[np.isin(t, common)]; d = d[np.isin(t2, common)]; t = common
sel = (t >= T(2022, 7, 3)) & (t <= T(2022, 7, 18)); print('buoy %s: %d records from 3 to 18 July 2022; steps (minutes): %s' % (st, sel.sum(), sorted(set(np.round(np.diff(t[sel]) / 60).astype(int)))[:5]))
measure(t[sel], f, w[sel], d[sel])
