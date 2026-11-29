# FOUND AFTER the scoring; not part of the sealed sheet. For the new units' watched passages at level 12: does the
# watcher's cloud go with the ozone TOWARD of the days after the passage, and does the slope against the next day's
# ozone change when the watcher's flag is fitted beside it?
#   lagcloud.py STORE
import sys
import numpy as np
sys.path.insert(0, '/home/agent1/breath/src'); import score, tw, ozone, watch
store = ozone.Store(sys.argv[1]); LAGS = (-2, -1, 0, 1, 2, 3)
T, W = score.tables('new'); w = watch.watchers(T, W, 12.0, 300.0, +1); i, fl = w[:, 0], w[:, 1].astype(float)
t, d, la, lo = (T[z][i] for z in ('t', 'd', 'la', 'lo')); a = np.clip(T['a'][i], -0.3, 0.3)
alt, az = tw.sun_altaz(t, la, lo); tla, tlo = tw.along(la, lo, az, d); bl = np.floor(t / 86400.0 / 5).astype(int)
O = {L: score.at_points(store, tla, tlo, t + L * 86400.0)[1] for L in LAGS}; ok = np.all([~np.isnan(O[L]) for L in LAGS], axis=0)
print(f"the new units' passages at level 12 with a watcher and an ozone value at every lag: {int(ok.sum())}; cloud at the watcher in {int(fl[ok].sum())}")
print('days after the passage | share of cloud flags in the lowest, middle, highest third of that ozone anomaly | slope against it alone | with the flag beside (interval) | the flag')
for L in LAGS:
    o = O[L][ok]; c1, c2 = np.percentile(o, [100 / 3, 200 / 3]); sh = [fl[ok][m].mean() for m in (o <= c1, (o > c1) & (o <= c2), o > c2)]
    b0, d0 = score.fit([o / 100.0], a[ok], bl[ok], nboot=1000); b1, d1 = score.fit([o / 100.0, fl[ok]], a[ok], bl[ok], nboot=1000); lo_, hi_ = score.iv(d1, 0)
    print(f"   {L:+d}   {sh[0]:.2f}, {sh[1]:.2f}, {sh[2]:.2f}   {b0[0]:+.4f} ({score.iv(d0)[0]:+.4f} to {score.iv(d0)[1]:+.4f})   {b1[0]:+.4f} ({lo_:+.4f} to {hi_:+.4f})   {b1[1]:+.4f}")
