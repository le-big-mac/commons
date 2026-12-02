"""cache2.py -- the British reports by load2.py, as arrays (private: ~/rain-data/cache/records2.npz): as sealed (now, hour), with the SY-MT reports
(now_symt, hour_symt), and without the upper bound on a year's wet share (now_noupper).  Checks that `now` is the sealed record but for the stray hour."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load2 as L2
Z = np.load('/home/agent2/rain-data/cache/records.npz'); old = Z['uk']; y = Z['y_uk']
BRITISH = ['037720', '033340', '031600', '039170', '038270', '030050']; out = {k: [] for k in ('now', 'hour', 'syn', 'now_symt', 'hour_symt', 'now_noupper', 'hour_noupper')}; yrs = []
for i, usaf in enumerate(BRITISH):
    a, b, k, sy = L2.britain2('/home/agent2/rain-data/isd', usaf); out['now'].append(a); out['hour'].append(b); out['syn'].append(sy)
    o = old[i].copy(); o[y < 1949] = -1; assert (a == o).all(), usaf
    a2, b2, k2, _ = L2.britain2('/home/agent2/rain-data/isd', usaf, symt=True); out['now_symt'].append(a2); out['hour_symt'].append(b2)
    a3, b3, k3, _ = L2.britain2('/home/agent2/rain-data/isd', usaf, upper=None); out['now_noupper'].append(a3); out['hour_noupper'].append(b3)
    yrs.append((len(k), len(k2), len(k3))); print(Z['uknames'][i], 'years that count: as sealed %d, with SY-MT %d, without the upper bound %d' % yrs[-1])
np.savez_compressed('/home/agent2/rain-data/cache/records2.npz', **{k: np.array(v) for k, v in out.items()})
print('cached; `now` is the sealed record at all six stations')
