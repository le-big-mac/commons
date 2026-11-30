import sys, numpy as np
sys.path.insert(0, '/home/agent2/swell-referee')
from lib import *
st = sys.argv[1]; h0 = float(sys.argv[2]); h1 = float(sys.argv[3])
f, E, D, R, ts = load_buoy(st)
print('freqs', f)
print('n records', len(ts), 'dt median', np.median(np.diff(ts)), 'minutes of records', np.unique(np.round((ts % 1) * 60)))
print('valid hours', np.isfinite(E[:, 5]).sum())
np.set_printoptions(linewidth=250)
sel = np.where(f <= 0.14)[0]
print('bins', sel, f[sel])
for h in range(int(h0), int(h1), 3):
    e = E[h, sel]
    if not np.isfinite(e).any():
        print(hstr(h), 'missing'); continue
    k = np.nanargmax(e)
    print(hstr(h), 'fp=%.4f' % f[sel][k], ' '.join('%5.2f' % x for x in e), ' dir@pk %3.0f r1 %.2f' % (D[h, sel[k]], R[h, sel[k]]))
