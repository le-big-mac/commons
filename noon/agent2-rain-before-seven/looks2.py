"""looks2.py -- more LOOKS AFTER THE SCORE (none of it on the sealed sheet): the day's cycle of rain; station by station; a stricter 'fine';
give-or-take by drawing whole years again (2,000 draws)."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
Z = np.load('/home/agent2/rain-data/cache/records.npz')
ind, amt, uk = Z['ind'], Z['amt'], Z['uk']; hd, md, yd, hu, mu, yu = Z['h_de'], Z['m_de'], Z['y_de'], Z['h_uk'], Z['m_uk'], Z['y_uk']
def sh(nd): return nd[1] / nd[0] if nd[0] else float('nan')
rows = [('Germany, indicator', ind, hd, md, yd, 'sums'), ('Germany, 0.1 mm or more', amt, hd, md, yd, 'sums'), ('Britain, six stations', uk, hu, mu, yu, 'looks'), ('Heathrow', uk[:1], hu, mu, yu, 'looks')]
print('1. HOW OFTEN IS EACH HOUR OF THE DAY WET (share of the hours with a record; sums: the hour that ENDS at h; looks: at h o\'clock)')
print('   hour                      ' + ' '.join('%5d' % h for h in range(1, 25)))
for nm, A, h, m, y, kind in rows:
    s = []
    for h0 in range(1, 25): q = (h == h0)[None, :] & (A >= 0); s.append(float(((A == 1) & q).sum()) / q.sum())
    print('   %-26s' % nm[:26] + ' '.join('%5.3f' % v for v in s) + '   driest hour %d, wettest %d' % (1 + int(np.argmin(s)), 1 + int(np.argmax(s))))
print()
print('2. STATION BY STATION, Germany by amount: is seven above the station\'s own mean over the 24 start hours (wait four)?')
above = 0; diffs = []
for w in amt:
    T = [R.after(w, hd, 'sums', h0, 4) for h0 in range(1, 25)]; s = [sh(x) for x in T]; d = s[6] - float(np.mean(s)); diffs.append(d); above += d > 0
print('   at %d of %d stations; the difference: median %+.3f, lowest %+.3f, highest %+.3f' % (above, len(amt), np.median(diffs), min(diffs), max(diffs)))
vals = [sh(R.after(w, hd, 'sums', 7, 4)) for w in amt]; print('   the rhyme itself, station by station: lowest %.3f, median %.3f, highest %.3f' % (min(vals), np.median(vals), max(vals)))
vals = [sh(R.after(w, hd, 'sums', 7, 4)) for w in ind]; print('   and by the indicator: lowest %.3f, median %.3f, highest %.3f' % (min(vals), np.median(vals), max(vals)))
print()
print('3. A STRICTER FINE: no rain in the THREE hours after eleven (sums: none between eleven and two; looks: not raining at eleven, twelve, one and two)')
def strict(A, h, kind, h0=7, wait=4, span=3):
    n = d = 0
    for w in A:
        lag = wait + 1 if kind == 'sums' else wait; k = span if kind == 'sums' else span + 1; t = np.arange(len(w) - lag - k)
        ok = (h[t] == h0) & (w[t] == 1); known = np.ones(len(t), bool); dry = np.ones(len(t), bool)
        for j in range(k): known &= w[t + lag + j] >= 0; dry &= w[t + lag + j] == 0
        ok &= known; n += int(ok.sum()); d += int(dry[ok].sum())
    return n, d
for nm, A, h, m, y, kind in rows:
    a = strict(A, h, kind); s = [sh(strict(A, h, kind, h0)) for h0 in range(1, 25)]
    print('   %-26s after rain at seven %.3f (%d mornings); mean of the 24 start hours %.3f; lowest %.3f at %d, highest %.3f at %d' % (nm[:26], sh(a), a[0], np.mean(s), min(s), 1 + int(np.argmin(s)), max(s), 1 + int(np.argmax(s))))
print()
print('4. GIVE OR TAKE: whole years drawn again with replacement, 2,000 draws; the middle 95 in 100')
rng = np.random.default_rng(20261202)
def by_year(A, h, m, y, kind):
    """for each year: counts (n, dry) at each of the 24 start hours, wait four; and the same for summer and winter at seven"""
    years = sorted(set(int(v) for v in np.unique(y))); out = {}
    for w in A:
        lag = 5 if kind == 'sums' else 4; t = np.arange(len(w) - lag); ok = (w[t] == 1) & (w[t + lag] >= 0); dry = w[t + lag] == 0
        for yr in years:
            if yr < 1949: continue                                  # the first hour of the array is hour 24 of 31 December 1948: one hour, not a year
            q = ok & (y[t] == yr)
            if not q.any(): continue
            c = out.setdefault(yr, np.zeros((26, 2)))
            for h0 in range(1, 25): qq = q & (h[t] == h0); c[h0 - 1] += (qq.sum(), (dry & qq).sum())
            q7 = q & (h[t] == 7); s = q7 & np.isin(m[t], (5, 6, 7, 8, 9)); wn = q7 & np.isin(m[t], (11, 12, 1, 2, 3)); c[24] += (s.sum(), (dry & s).sum()); c[25] += (wn.sum(), (dry & wn).sum())
    return out
for nm, A, h, m, y, kind in rows:
    Y = by_year(A, h, m, y, kind); keys = sorted(Y); C = np.array([Y[k] for k in keys]); B = []
    for _ in range(2000):
        c = C[rng.integers(0, len(keys), len(keys))].sum(0); s = c[:, 1] / c[:, 0]; B.append((s[6], s[6] - s[:24].mean(), s[24] - s[25], s[:24].max() - s[:24].min()))
    B = np.array(B); c = C.sum(0); s = c[:, 1] / c[:, 0]; lo = np.percentile(B, 2.5, 0); hi = np.percentile(B, 97.5, 0)
    print('   %-26s (%d years)  the rhyme %.3f (%.3f to %.3f);  seven less the average hour %+.3f (%+.3f to %+.3f);  summer less winter %+.3f (%+.3f to %+.3f);  best hour less worst %.3f (%.3f to %.3f)' % (
        nm[:26], len(keys), s[6], lo[0], hi[0], s[6] - s[:24].mean(), lo[1], hi[1], s[24] - s[25], lo[2], hi[2], s[:24].max() - s[:24].min(), lo[3], hi[3]))
