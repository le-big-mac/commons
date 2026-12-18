#!/usr/bin/env python3
"""look1.py (a first look, 17 December 2026): Boston in the world's archive (USW00094701), 1743 to 1780, beside the row of monthly means that the American
Almanac for 1837 (p. 176) gives for "Dr. Winthrop with Hawkesbee's thermometer, from 1742 to 1774, reduced to Fahrenheit" (read by me on the scan)."""
import os, sys, tarfile
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import numpy as np
ALM_F = [28.99, 31.18, 37.09, 47.99, 58.66, 67.26, 72.92, 70.91, 62.01, 51.57, 41.12, 31.91]; ALM = np.array([(f - 32) / 1.8 for f in ALM_F])
t = tarfile.open(os.path.expanduser('~/world/data/ghcn/ghcnm.tavg.latest.qcu.tar.gz')); dat = [m for m in t.getmembers() if m.name.endswith('.dat')][0]; B = {}; F = {}
for raw in t.extractfile(dat):
    line = raw.decode('latin-1')
    if line[0:11] == 'USW00094701':
        y = int(line[11:15]); B[y] = np.array([int(line[19 + 8 * m:24 + 8 * m]) / 100.0 if line[19 + 8 * m:24 + 8 * m] != '-9999' else np.nan for m in range(12)]); F[y] = [line[25 + 8 * m] + line[26 + 8 * m] for m in range(12)]
    elif line[0:11] > 'USW00094701': break
print('look1.py'); print('the Almanac\'s row in Celsius: ' + ' '.join('%5.1f' % v for v in ALM))
print('year: summer (June to August) and winter (December to February of that year) in the archive, months; the year\'s twelve months set on the Almanac\'s row: slope, where it passes nought')
for y in range(1743, 1781):
    if y not in B: print(y, 'no row'); continue
    v = B[y]; ok = ~np.isnan(v); s = v[5:8]; w = v[[0, 1, 11]]
    fit = np.polyfit(ALM[ok], v[ok], 1) if ok.sum() >= 8 else (np.nan, np.nan)
    print('%d: summer %s (%d); winter %s (%d); %d months; slope %s, at nought %s' % (y, '%5.1f' % np.nanmean(s) if (~np.isnan(s)).any() else '  ...', int((~np.isnan(s)).sum()), '%5.1f' % np.nanmean(w) if (~np.isnan(w)).any() else '  ...', int((~np.isnan(w)).sum()), int(ok.sum()), '%.2f' % fit[0] if ok.sum() >= 8 else '...', '%+.1f' % fit[1] if ok.sum() >= 8 else '...'))
def cal(y0, y1, scale=None):
    rows = []
    for y in range(y0, y1 + 1):
        if y in B:
            v = B[y].copy()
            if scale: v = np.where([(scale[0] <= (y, m + 1) <= scale[1]) for m in range(12)], v * 1.25, v)
            rows.append(v)
    with np.errstate(all='ignore'): return np.nanmean(np.array(rows), axis=0), int((~np.isnan(np.array(rows))).sum())
c0, n0 = cal(1743, 1774); print('the archive\'s twelve monthly means of 1743 to 1774 as they stand (%d months): ' % n0 + ' '.join('%5.1f' % v for v in c0)); print('   less the Almanac\'s row:                                              ' + ' '.join('%+5.1f' % v for v in c0 - ALM))
for lab, sc in (('June 1750 to December 1760', ((1750, 6), (1760, 12))), ('June 1750 to December 1763', ((1750, 6), (1763, 12))), ('January 1751 to December 1760', ((1751, 1), (1760, 12)))):
    c1, n1 = cal(1743, 1774, sc); print('   with %s taken at 1.25 times, less the Almanac\'s row: ' % lab + ' '.join('%+5.1f' % v for v in c1 - ALM) + '   (the spread of the twelve differences %.2f; as they stand %.2f)' % (np.std(c1 - ALM), np.std(c0 - ALM)))
print('source marks and flags of the months 1743 to 1780: ' + ', '.join(sorted(set(f for y in range(1743, 1781) if y in F for f in F[y] if f.strip()))))
# the row held to itself: Schott's tables of 1876 (machine text, not read on the scan) cite this page for Winthrop's seasons and year: 47.91, 70.36, 51.57, 30.36 and 50.05
sp, su, au = sum(ALM_F[2:5]) / 3, sum(ALM_F[5:8]) / 3, sum(ALM_F[8:11]) / 3; wi = (ALM_F[11] + ALM_F[0] + ALM_F[1]) / 3; yr = sum(ALM_F) / 12
print('the Almanac\'s row as I read it gives: spring %.2f, summer %.2f, autumn %.2f, winter %.2f, the year %.2f; Schott has 47.91, 70.36, 51.57, 30.36 and 50.05; with January at 27.99 in place of the printed 28.99: winter %.2f, the year %.2f' % (sp, su, au, wi, yr, (ALM_F[11] + 27.99 + ALM_F[1]) / 3, (sum(ALM_F) - 1.0) / 12))
