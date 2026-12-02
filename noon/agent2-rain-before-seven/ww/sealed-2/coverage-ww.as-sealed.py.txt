"""coverage-ww.py -- how complete the coded hours are in the years that count, by year and by hour of the day: coverage only, nothing about what follows rain."""
import collections, sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L
Z = np.load('/home/agent2/rain-data/cache/records-ww.npz'); now = Z['now']; h, m, y = L.clock('Europe/Berlin', L.N0, L.N1); ks = []
for w in now:
    for yr in range(1949, 2025):
        k = int((w[y == yr] >= 0).sum())
        if k: ks.append((yr, k))
k = np.array([x[1] for x in ks]); print('station-years that count: %d; hours with a code in them: lowest %d, a tenth of them below %d, middle %d, highest %d' % (len(k), k.min(), int(np.percentile(k, 10)), int(np.median(k)), k.max()))
c = collections.Counter(x[0] for x in ks); print('by year: ' + ' '.join('%d:%d' % (yr, c[yr]) for yr in sorted(c)))
tot = np.zeros(24); kn = np.zeros(24)
for w in now:
    for yr in sorted(c):
        q = y == yr
        if (w[q] >= 0).sum() == 0: continue
        for hh in range(1, 25): qq = q & (h == hh); tot[hh - 1] += qq.sum(); kn[hh - 1] += (w[qq] >= 0).sum()
print('share of hours with a code, by the hour of the day: ' + ' '.join('%.2f' % v for v in kn / tot))
