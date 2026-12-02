"""looks.py -- LOOKS AFTER THE SCORE (2 December 2026, after score-1.first.out): none of this was on the sealed sheet.
From the cache of the records (cache.py).  First it makes the sheet's two head counts again, so that the cache is shown to be what was scored."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
Z = np.load('/home/agent2/rain-data/cache/records.npz')
ind, amt, uk = Z['ind'], Z['amt'], Z['uk']; hd, md, hu, mu = Z['h_de'], Z['m_de'], Z['h_uk'], Z['m_uk']; hdc, huc = Z['h_de_clock'], Z['h_uk_clock']
def pool(A, h, kind, h0, wait, months=None, m=None):
    n = d = 0
    for w in A: a, b = R.after(w, h, kind, h0, wait, months, m); n += a; d += b
    return n, d
def sh(nd): return nd[1] / nd[0] if nd[0] else float('nan')
g = pool(ind, hd, 'sums', 7, 4); u = R.after(uk[0], hu, 'looks', 7, 4)
assert g == (332077, 143617) and u == (2500, 1532), (g, u)
print('the cache gives the sheet\'s counts again: Germany %d of %d, Heathrow %d of %d' % (g[1], g[0], u[1], u[0]))
print()
print('1. HOW OFTEN IS AN HOUR WET (of the hours with a record)')
for nm, A in (('Germany, by the indicator (any precipitation in the hour)', ind), ('Germany, by amount (0.1 mm or more in the hour)', amt), ('Britain, six stations (raining at the look)', uk), ('Heathrow', uk[:1])):
    k = int((A >= 0).sum()); w = int((A == 1).sum()); print('   %-62s %.3f  (%d of %d)' % (nm, w / k, w, k))
print()
print('2. THE RHYME BY THREE MEASURES: P(dry four hours on | wet at seven), and the mean over the 24 start hours')
rows = [('Germany, indicator', ind, hd, 'sums'), ('Germany, 0.1 mm or more', amt, hd, 'sums'), ('Britain, six stations', uk, hu, 'looks'), ('Heathrow', uk[:1], hu, 'looks')]
T = {}
for nm, A, h, kind in rows:
    T[nm] = [pool(A, h, kind, h0, 4) for h0 in range(1, 25)]; s = [sh(x) for x in T[nm]]
    print('   %-26s at seven %.3f (%d mornings); mean of 24 hours %.3f; lowest %.3f at %d o\'clock; highest %.3f at %d o\'clock' % (nm, s[6], T[nm][6][0], np.mean(s), min(s), 1 + int(np.argmin(s)), max(s), 1 + int(np.argmax(s))))
print()
print('3. BY START HOUR (wait of four hours): share dry')
print('   hour   ' + ' '.join('%5d' % h for h in range(1, 25)))
for nm, *_ in rows: print('   %-26s' % nm[:26] + ' '.join('%5.3f' % sh(x) for x in T[nm]))
print()
print('4. BY THE WAIT, from seven o\'clock: share dry k hours on (and, in brackets, the mean over the 24 start hours)')
for nm, A, h, kind in rows:
    out = []
    for k in (1, 2, 3, 4, 5, 6, 8, 10, 12):
        s7 = sh(pool(A, h, kind, 7, k)); mean = np.mean([sh(pool(A, h, kind, h0, k)) for h0 in range(1, 25)]); out.append('%d: %.3f (%.3f)' % (k, s7, mean))
    print('   %-26s' % nm[:26] + '  '.join(out))
print()
print('5. SUMMER AND WINTER (May to September; November to March), at seven, wait four')
for nm, A, h, kind in rows:
    m = md if kind == 'sums' else mu; a = pool(A, h, kind, 7, 4, (5, 6, 7, 8, 9), m); b = pool(A, h, kind, 7, 4, (11, 12, 1, 2, 3), m)
    print('   %-26s summer %.3f (%d)   winter %.3f (%d)' % (nm[:26], sh(a), a[0], sh(b), b[0]))
print()
print('6. BY THE CLOCK AS IT IS KEPT NOW (summer time): at seven, wait four')
for nm, A, h, kind in rows:
    hc = hdc if kind == 'sums' else huc; s = [sh(pool(A, hc, kind, h0, 4)) for h0 in range(1, 25)]
    print('   %-26s at seven %.3f; mean of 24 hours %.3f' % (nm[:26], s[6], np.mean(s)))
print()
print('7. THE ORDINARY MORNING: dry at (after) eleven on all days, and after rain at seven')
for nm, A, h, kind in rows:
    n = d = 0
    for w in A: a, b = R.base(w, h, kind, 11); n += a; d += b
    print('   %-26s all days %.3f; after rain at seven %.3f' % (nm[:26], d / n, sh(T[nm][6])))
