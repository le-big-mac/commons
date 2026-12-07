"""rate_height.py PREFIX [PREFIX ...] [step=10] : for bins that were left to empty (mode 0), the rate at which discs passed the hole while the
filling stood at each height.  The height is the surface in the .samples file (twice the mean height of the discs in the bin); the rate in a
band of heights is the number of discs that passed while the surface was in that band, over the time it was there.
Prints one table: a line for each band, a column for each run, then the mean and the spread over the runs."""
import sys, numpy as np
step = 10.0; runs = []
for a in sys.argv[1:]:
    if a.startswith('step='): step = float(a[5:])
    else: runs.append(a)
def one(prefix):
    S = np.loadtxt(prefix + '.samples', ndmin=2); E = np.loadtxt(prefix + '.exits', ndmin=2)
    t, surf, nin, cum = S[:, 0], S[:, 2], S[:, 1], S[:, 10]
    out = {}
    hmax = surf[0]; k = 0
    while True:
        hi, lo = hmax - k * step, hmax - (k + 1) * step
        if lo < 0: break
        # times at which the surface first falls below hi and below lo (the surface only falls in an emptying bin, but for noise: first passage)
        i_hi = np.argmax(surf <= hi) if (surf <= hi).any() else None; i_lo = np.argmax(surf <= lo) if (surf <= lo).any() else None
        if i_hi is None or i_lo is None or i_lo <= i_hi: break
        out[k] = ((cum[i_lo] - cum[i_hi]) / (t[i_lo] - t[i_hi]), 0.5 * (hi + lo), t[i_lo] - t[i_hi], cum[i_lo] - cum[i_hi]); k += 1
    return hmax, out
res = [one(p) for p in runs]
kmax = max(max(o.keys()) for _, o in res if o)
print('# band: the surface between (start - k*step) and (start - (k+1)*step); step = %g; starts: %s' % (step, ' '.join('%.1f' % h for h, _ in res)))
print('# k  middle_height(run 1)  ' + '  '.join('rate_%d' % (i + 1) for i in range(len(res))) + '  mean  sd  runs')
for k in range(kmax + 1):
    v = [o[k][0] for _, o in res if k in o]; mid = [o[k][1] for _, o in res if k in o][0]
    print('%2d  %6.1f  ' % (k, mid) + '  '.join(('%6.2f' % o[k][0]) if k in o else '   -  ' for _, o in res) + '  %6.2f  %5.2f  %d' % (np.mean(v), np.std(v, ddof=1) if len(v) > 1 else 0, len(v)))
