#!/usr/bin/env python3
"""looks.py: the marked records in figures for the page (after audit.py real and years.py): for each, the station's yearly figure against its partners (each pair
over its own usual ratio; the median over partners), summed up as the middle (median) of the years before and after the change; and Leipzig's oldest rows."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/scales/src'))
import numpy as np, audit
ids, R, T = audit.load('all'); nm = audit.names(); years = np.arange(1759, 2026); P = print
def yearly(sid, kind):
    a = ids.index(sid); V = T if kind == 'warmth' else R; ok = ~np.isnan(V); rat = np.full((len(ids), len(years)), np.nan)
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
    out = {}
    for j, y in enumerate(years):
        v = rel[:, j]; v = v[~np.isnan(v)]
        if len(v) >= 2: out[int(y)] = (float(np.median(v)), len(v))
    return out
def mid(d, a, b): v = [d[y][0] for y in range(a, b + 1) if y in d]; return (np.median(v), len(v)) if v else (float('nan'), 0)
P('looks.py: the marked records, year by year, summed up (the middle of the yearly figures; the number of years)')
tsv = ['station\tkind\tyear\tfigure\tpartners']
for sid, kind, spans in (('02928', 'warmth', ((1825, 1862), (1864, 1900))), ('02522', 'rain', ((1876, 1887), (1888, 1910))), ('05498', 'rain', ((1869, 1870), (1873, 1887), (1888, 1910))), ('03790', 'rain', ((1892, 1902), (1903, 1920))),
                         ('03631', 'wet', ((1898, 1921), (1922, 1929), (1930, 1950))), ('04748', 'wet', ((1861, 1864), (1865, 1878), (1880, 1900)))):
    d = yearly(sid, kind); P('   %s %-20s %-7s ' % (sid, nm[sid][:20], kind) + '; '.join('%d to %d: %.2f (%d years)' % (a, b, *mid(d, a, b)) for a, b in spans))
    for y in sorted(d): tsv.append('%s\t%s\t%d\t%.4f\t%d' % (sid, kind, y, d[y][0], d[y][1]))
open(os.path.expanduser('~/scales/out/years.tsv'), 'w').write('\n'.join(tsv) + '\n')
a = ids.index('02928'); x = T[a]
P('   Leipzig\'s oldest rows: mean of the daily means in whole years (350 days or more): ' + '; '.join('%d to %d: %.2f (%d years)' % (p, q, np.mean([np.nanmean(x[audit.YR == y]) for y in range(p, q + 1) if (~np.isnan(x[audit.YR == y])).sum() >= 350]), sum(1 for y in range(p, q + 1) if (~np.isnan(x[audit.YR == y])).sum() >= 350)) for p, q in ((1759, 1773), (1809, 1839), (1840, 1862), (1864, 1900), (1901, 1950), (1951, 2000))))
j = ids.index('02444'); both = ~np.isnan(x) & ~np.isnan(T[j]); cutd = (audit.dt.date(1863, 12, 1) - audit.D0).days; idx = np.where(both)[0]
np.savez_compressed(os.path.expanduser('~/scales/out/leipzig-jena.npz'), day=idx.astype(np.int32), leipzig=x[idx], jena=T[j][idx], cut=cutd)
P('   Leipzig and Jena: %d days both have; %d before 1 December 1863, %d from then on (kept for the picture in out/leipzig-jena.npz)' % (len(idx), int((idx < cutd).sum()), int((idx >= cutd).sum())))
