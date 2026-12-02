"""looks6.py -- A LOOK AFTER THE SCORE: the give-or-take of "Britain, any drop" (synoptic reports alone), by drawing whole years again (2,000 draws):
the rhyme, and seven less the average hour.  As looks2.py does it for the other readings."""
import numpy as np
Z = np.load('/home/agent2/rain-data/cache/records.npz'); Z2 = np.load('/home/agent2/rain-data/cache/records2.npz'); h, y = Z['h_uk'], Z['y_uk']
A = np.where(Z2['syn'] == 1, Z2['hour'], -1).astype(np.int8); years = [int(v) for v in np.unique(y) if v >= 1949]; Y = {}
for w in A:
    t = np.arange(len(w) - 5); ok = (w[t] == 1) & (w[t + 5] >= 0); dry = w[t + 5] == 0
    for yr in years:
        q = ok & (y[t] == yr)
        if not q.any(): continue
        c = Y.setdefault(yr, np.zeros((24, 2)))
        for h0 in range(1, 25): qq = q & (h[t] == h0); c[h0 - 1] += (qq.sum(), (dry & qq).sum())
keys = sorted(Y); C = np.array([Y[k] for k in keys]); rng = np.random.default_rng(20261202); B = []
for _ in range(2000): c = C[rng.integers(0, len(keys), len(keys))].sum(0); s = c[:, 1] / c[:, 0]; B.append((s[6], s[6] - s.mean()))
B = np.array(B); c = C.sum(0); s = c[:, 1] / c[:, 0]; lo = np.percentile(B, 2.5, 0); hi = np.percentile(B, 97.5, 0)
print('Britain, any drop (%d years): the rhyme %d of %d = %.3f (%.3f to %.3f); seven less the average hour %+.3f (%+.3f to %+.3f)' % (len(keys), c[6, 1], c[6, 0], s[6], lo[0], hi[0], s[6] - s.mean(), lo[1], hi[1]))
