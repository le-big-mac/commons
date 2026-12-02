"""looks-ww.py -- LOOKS AFTER THE SECOND SCORE (2 December 2026, after score-2.first.out): Germany by the weather report, beside the published
readings.  From the caches (cache-ww.py; ../cache.py; ../cache2.py).  Needs the codes themselves for the split by kind: those are read again from the
zips (codes only)."""
import csv, os, sys, zipfile
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import load as L, rain as R
Z = np.load('/home/agent2/rain-data/cache/records-ww.npz'); now, hour = Z['now'], Z['hour']; h, m, y = L.clock('Europe/Berlin', L.N0, L.N1)
def pool(A, kind, h0, wait, months=None):
    n = d = 0
    for w in A: a, b = R.after(w, h, kind, h0, wait, months, m); n += a; d += b
    return n, d
sh = lambda nd: nd[1] / nd[0] if nd[0] else float('nan')
g = pool(now, 'looks', 7, 4); assert g == (36608, 19376), g
print('the cache gives the second sheet\'s count again: %d of %d' % (g[1], g[0])); print()
print('1. BY START HOUR (wait four): share dry')
print('   hour      ' + ' '.join('%5d' % k for k in range(1, 25)))
for nm, A, kind in (('the look', now, 'looks'), ('the hour', hour, 'sums')):
    T = [pool(A, kind, k, 4) for k in range(1, 25)]; s = [sh(x) for x in T]
    print('   %-9s ' % nm + ' '.join('%5.3f' % v for v in s)); print('      at seven %.3f (%d mornings); mean of the 24 %.3f; seven less the mean %+.3f; lowest %.3f at %d; highest %.3f at %d' % (s[6], T[6][0], np.mean(s), s[6] - np.mean(s), min(s), 1 + int(np.argmin(s)), max(s), 1 + int(np.argmax(s))))
print()
print('2. BY THE WAIT, from seven: ' + '  '.join('%d: look %.3f, hour %.3f' % (k, sh(pool(now, 'looks', 7, k)), sh(pool(hour, 'sums', 7, k))) for k in (1, 2, 3, 4, 6, 8, 12)))
print()
print('3. SUMMER AND WINTER at seven, wait four: ' + '; '.join('%s: May to September %.3f (%d), November to March %.3f (%d)' % (nm, sh(a), a[0], sh(b), b[0]) for nm, a, b in (('the look', pool(now, 'looks', 7, 4, (5, 6, 7, 8, 9)), pool(now, 'looks', 7, 4, (11, 12, 1, 2, 3))), ('the hour', pool(hour, 'sums', 7, 4, (5, 6, 7, 8, 9)), pool(hour, 'sums', 7, 4, (11, 12, 1, 2, 3))))))
print()
bn = bd = 0
for w in now: a, b = R.base(w, h, 'looks', 11); bn += a; bd += b
print('4. ALL DAYS: not raining at eleven %.3f of the time; after rain at seven %.3f' % (bd / bn, sh(g)))
print()
print('5. BY THE KIND OF WEATHER AT SEVEN (the look, wait four): the code read again from the files')
KINDS = [('drizzle', range(50, 60)), ('rain', range(60, 70)), ('snow and sleet', range(70, 80)), ('showers', range(80, 91)), ('thunderstorm', range(91, 100))]; cnt = {k: [0, 0, 0, 0] for k, _ in KINDS}; inst = 0
for i, r in enumerate(csv.DictReader(open('/home/agent2/rain/ww/stations-ww.csv', encoding='utf-8'))):
    if not (now[i] >= 0).any(): continue
    Zf = zipfile.ZipFile(os.path.join('/home/agent2/rain-data/dwd-ww', r['file'])); name = [n for n in Zf.namelist() if n.startswith('produkt_')][0]; code = np.full(len(h), -1, np.int16)
    for line in Zf.read(name).decode('latin-1').split('\n')[1:]:
        p = line.split(';', 4)
        if len(p) < 4: continue
        t = L.hours_since(p[1].strip()) - L.N0
        if 0 <= t < len(h):
            try: code[t] = int(p[3])
            except ValueError: pass
    w = now[i]; t = np.arange(len(w) - 4); ok = (h[t] == 7) & (w[t] == 1) & (w[t + 4] >= 0); dry = w[t + 4] == 0; win = np.isin(m[t], (11, 12, 1, 2, 3)); inst += int((ok & (code[t] >= 100)).sum())
    for k, rg in KINDS:
        q = ok & np.isin(code[t] % 100, list(rg)); cnt[k][0] += int(q.sum()); cnt[k][1] += int((q & dry).sum()); cnt[k][2] += int((q & win).sum()); cnt[k][3] += int((q & win & dry).sum())
tot = sum(v[0] for v in cnt.values()); assert tot == g[0], (tot, g[0])
for k, _ in KINDS: v = cnt[k]; print('   %-15s %6d mornings (%.3f of all), dry at eleven %.3f;   November to March: %6d, dry %.3f' % (k, v[0], v[0] / tot, v[1] / v[0] if v[0] else float('nan'), v[2], v[3] / v[2] if v[2] else float('nan')))
print('   mornings whose code at seven is an instrument\'s: %d' % inst)
print()
print('6. GIVE OR TAKE (whole years drawn again, 2,000 draws; the middle 95 in 100)')
rng = np.random.default_rng(20261202); years = [int(v) for v in np.unique(y) if v >= 1949]
for nm, A, kind in (('the look', now, 'looks'), ('the hour', hour, 'sums')):
    lag = 4 if kind == 'looks' else 5; Y = {}
    for w in A:
        t = np.arange(len(w) - lag); ok = (w[t] == 1) & (w[t + lag] >= 0); dry = w[t + lag] == 0
        for yr in years:
            q = ok & (y[t] == yr)
            if not q.any(): continue
            c = Y.setdefault(yr, np.zeros((26, 2)))
            for h0 in range(1, 25): qq = q & (h[t] == h0); c[h0 - 1] += (qq.sum(), (dry & qq).sum())
            q7 = q & (h[t] == 7); s_ = q7 & np.isin(m[t], (5, 6, 7, 8, 9)); w_ = q7 & np.isin(m[t], (11, 12, 1, 2, 3)); c[24] += (s_.sum(), (dry & s_).sum()); c[25] += (w_.sum(), (dry & w_).sum())
    keys = sorted(Y); C = np.array([Y[k] for k in keys]); B = []
    for _ in range(2000): c = C[rng.integers(0, len(keys), len(keys))].sum(0); s = c[:, 1] / c[:, 0]; B.append((s[6], s[6] - s[:24].mean(), s[24] - s[25]))
    B = np.array(B); c = C.sum(0); s = c[:, 1] / c[:, 0]; lo = np.percentile(B, 2.5, 0); hi = np.percentile(B, 97.5, 0)
    print('   %-9s (%d years)  the rhyme %.3f (%.3f to %.3f); seven less the average hour %+.3f (%+.3f to %+.3f); summer less winter %+.3f (%+.3f to %+.3f)' % (nm, len(keys), s[6], lo[0], hi[0], s[6] - s[:24].mean(), lo[1], hi[1], s[24] - s[25], lo[2], hi[2]))
