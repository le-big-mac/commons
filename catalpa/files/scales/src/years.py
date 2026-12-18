#!/usr/bin/env python3
"""years.py: each station-decade that audit.py marked, looked at YEAR BY YEAR (as the sheet promised): the station's yearly figure against every partner with 250 or
more common days in that year, each pair's ratio over that pair's usual ratio (the median over all the years the pair has), the median taken over the partners.
   years.py ID KIND FROM TO      KIND = warmth | rain | wet"""
import os, sys, zipfile
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/scales/src'))
import numpy as np, audit
ids, R, T = audit.load('all'); nm = audit.names(); sid, kind, y0, y1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); a = ids.index(sid); V = T if kind == 'warmth' else R
ok = ~np.isnan(V); years = np.arange(1759, 2026); rat = np.full((len(ids), len(years)), np.nan)
for b in range(len(ids)):
    if b == a: continue
    both = ok[a] & ok[b]
    if both.sum() < 2000: continue
    for j, y in enumerate(years):
        sel = both & (audit.YR == y)
        if sel.sum() < 250: continue
        x, z = V[a][sel].astype(float), V[b][sel].astype(float)
        rat[b, j] = (x.std() / z.std()) if kind == 'warmth' else (x.sum() / z.sum() if z.sum() > 0 else np.nan) if kind == 'rain' else ((x >= 1.0 - 1e-9).sum() / max(1, (z >= 1.0 - 1e-9).sum()))
with np.errstate(all='ignore'): rel = rat / np.nanmedian(rat, axis=1)[:, None]
print('%s %s, %s, year by year (the station against its partners, each pair over its own usual ratio; the median, and the number of partners)' % (sid, nm.get(sid, '?'), kind))
line = []
for j, y in enumerate(years):
    if y0 <= y <= y1:
        v = rel[:, j]; v = v[~np.isnan(v)]
        if len(v) >= 2: line.append('%d: %.2f (%d)' % (y, np.median(v), len(v)))
for i in range(0, len(line), 8): print('   ' + '  '.join(line[i:i + 8]))
if kind != 'warmth':
    x = R[a]; print('   the station\'s own years: year, days on record, rain in mm, days of 1.0 mm or more, days with any rain, the largest day')
    out = []
    for y in range(y0, y1 + 1):
        s = (audit.YR == y) & ~np.isnan(x)
        if s.sum() >= 250: out.append('%d: %d d, %.0f mm, %d wet, %d any, max %.1f' % (y, s.sum(), x[s].sum(), (x[s] >= 1.0 - 1e-9).sum(), (x[s] > 0).sum(), x[s].max()))
    for i in range(0, len(out), 4): print('     ' + ' | '.join(out[i:i + 4]))
