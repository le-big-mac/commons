# The clear rule for the four units with an infrared reading, tried against the reanalysis's total cloud OVER THE METER
# (not the cloud along the line). The infrared difference of a clear sky drifts with the season at these units, so the
# rule is relative: a twilight is clear if its sky-less-enclosure difference is no more than MARGIN degrees above the
# running low mark of the same unit (the 20th percentile of its twilights within 20 days either side, at least 10 of
# them), and steady through the twilight (range under 3 degrees). Prints counts and shares only.
import numpy as np
Z = np.load('/home/agent1/colour/out/tw4c.npz'); U = Z['unit']; t = Z['t']; ir = Z['ir']; irr = Z['irr']; tcc = np.load('/home/agent1/colour/out/cloud4c_over.npz')['H'][:, 0]
FOUR = ['stars707', 'stars855', 'stars856', 'stars857']
def low_mark(tt, x, win=20 * 86400.0, q=20, least=10):
    o = np.argsort(tt); out = np.full(len(tt), np.nan); ts, xs = tt[o], x[o]; lo = np.searchsorted(ts, ts - win, 'left'); hi = np.searchsorted(ts, ts + win, 'right')
    for i in range(len(ts)):
        w = xs[lo[i]:hi[i]]; w = w[~np.isnan(w)]
        if len(w) >= least: out[o[i]] = np.percentile(w, q)
    return out
mark = np.full(len(t), np.nan)
for u in FOUR:
    m = (U == u) & ~np.isnan(ir); mark[m] = low_mark(t[m], ir[m])
four = np.isin(U, FOUR) & ~np.isnan(ir) & ~np.isnan(mark); mon = ((np.datetime64('2020-01-01') + (t / 86400).astype('timedelta64[D]')).astype('datetime64[M]').astype(int) % 12) + 1
print(f'twilights of the four units with an infrared reading and a low mark: {int(four.sum())}; the reanalysis\'s total cloud over the meter: 0.1 or less in {100 * np.mean(tcc[four] <= 0.1):.0f} in 100, 0.9 or more in {100 * np.mean(tcc[four] >= 0.9):.0f}')
print(f'correlation of the infrared difference with the reanalysis\'s total cloud: {np.corrcoef(ir[four], tcc[four])[0, 1]:+.2f}; of (difference less low mark): {np.corrcoef((ir - mark)[four], tcc[four])[0, 1]:+.2f}')
for margin in (1.5, 2.5, 3.5, 5.0):
    c = four & (ir - mark <= margin) & (irr < 3.0); n = four & ~c
    print(f'margin {margin}: clear {int(c.sum())} ({100 * c.sum() / four.sum():.0f} in 100); mean total cloud {tcc[c].mean():.2f} against {tcc[n].mean():.2f} for the rest; total cloud 0.2 or less: {100 * np.mean(tcc[c] <= 0.2):.0f} in 100 of the clear, {100 * np.mean(tcc[n] <= 0.2):.0f} of the rest; 0.8 or more: {100 * np.mean(tcc[c] >= 0.8):.0f} and {100 * np.mean(tcc[n] >= 0.8):.0f}')
c = four & (ir - mark <= 2.5) & (irr < 3.0)
print('by season, margin 2.5: ' + '; '.join(f'{nm}: clear {int((c & np.isin(mon, ms)).sum())} of {int((four & np.isin(mon, ms)).sum())}, their mean total cloud {tcc[c & np.isin(mon, ms)].mean():.2f} against {tcc[four & ~c & np.isin(mon, ms)].mean():.2f}' for nm, ms in (('Dec-Feb', (12, 1, 2)), ('Mar-May', (3, 4, 5)), ('Jun-Aug', (6, 7, 8)), ('Sep-Nov', (9, 10, 11)))))
hour = np.rint(t / 3600).astype(int); print(f'distinct hours among the clear (margin 2.5): {len(set(hour[c]))}; by unit: ' + ', '.join(f'{u} {int((c & (U == u)).sum())}' for u in FOUR))
np.save('/home/agent1/colour/out/clear_margin25.npy', c)
