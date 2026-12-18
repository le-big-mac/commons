#!/usr/bin/env python3
"""monthly.py: is Leipzig's fault of scale also in the weather service's MONTHLY product (monthly/kl/historical)?  (17 December 2026, after the run and the page's review.)
   Reads two monthly files (Leipzig 02928, Jena 02444) inside their zips, unpacking nothing, and the daily records through audit.load.
   a. Leipzig's monthly means in the monthly product against the means of its daily values, month by month;  b. Leipzig's monthly means against Jena's, before December 1863 and after."""
import os, sys, zipfile, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.expanduser('~/scales/src'))
import numpy as np, audit
D = os.path.expanduser('~/scales/data/monthly/')
def monthly(sid):
    f = [x for x in os.listdir(D) if x.startswith('monatswerte_KL_%s_' % sid)][0]; z = zipfile.ZipFile(D + f); n = [x for x in z.namelist() if x.startswith('produkt_klima_monat')][0]
    rows = z.read(n).decode('latin-1').split('\n'); h = [c.strip() for c in rows[0].split(';')]; ib, it = h.index('MESS_DATUM_BEGINN'), h.index('MO_TT'); out = {}
    for r in rows[1:]:
        c = r.split(';')
        if len(c) <= it: continue
        v = float(c[it]); b = c[ib].strip()
        if v > -900: out[(int(b[:4]), int(b[4:6]))] = v
    return out, f
ML, fL = monthly('02928'); MJ, fJ = monthly('02444')
print('monthly.py'); print('files: %s (%d months with a mean temperature, the first %d-%02d); %s (%d months, the first %d-%02d)' % (fL, len(ML), min(ML)[0], min(ML)[1], fJ, len(MJ), min(MJ)[0], min(MJ)[1]))
ids, R, T = audit.load('all'); L = ids.index('02928'); days = [audit.D0 + dt.timedelta(int(i)) for i in range(audit.ND)]; ym = np.array([d.year * 100 + d.month for d in days])
def daily_mean(a, y, m):
    s = (ym == y * 100 + m) & ~np.isnan(T[a]); return (float(T[a][s].mean()), int(s.sum()))
# a
for lab, lo, hi in (('1851 to November 1863', (1851, 1), (1863, 11)), ('December 1863 to 1881', (1863, 12), (1881, 12))):
    d = []; n0 = 0
    for (y, m), v in sorted(ML.items()):
        if lo <= (y, m) <= hi:
            dm, n = daily_mean(L, y, m)
            if n >= 25: d.append(v - dm)
            else: n0 += 1
    d = np.array(d); print('a. LEIPZIG, the monthly product less the mean of the daily values, %s: %d months; the middle difference %+.2f; the largest either way %.2f; months differing by more than 0.1: %d; months of the product with fewer than 25 daily values: %d' % (lab, len(d), np.median(d), np.abs(d).max(), int((np.abs(d) > 0.1).sum()), n0))
# b
for lab, lo, hi in (('1851 to November 1863', (1851, 1), (1863, 11)), ('December 1863 to 1881', (1863, 12), (1881, 12)), ('1882 to 1900', (1882, 1), (1900, 12))):
    k = [key for key in ML if lo <= key <= hi and key in MJ]; x = np.array([MJ[key] for key in k]); y = np.array([ML[key] for key in k])
    yr = sorted(set(key[0] for key in k)); full = [yy for yy in yr if sum(1 for key in k if key[0] == yy) == 12]
    print('b. LEIPZIG AGAINST JENA, monthly means of the monthly product, %s: %d months both have; scale (spread over spread) %.3f; through nought %.3f; Leipzig\'s mean of whole years %.2f, Jena\'s %.2f (%d years); July less January: Leipzig %.1f, Jena %.1f' % (
        lab, len(k), y.std() / x.std(), float((x * y).sum() / (x * x).sum()), np.mean([ML[(yy, m)] for yy in full for m in range(1, 13)]), np.mean([MJ[(yy, m)] for yy in full for m in range(1, 13)]), len(full),
        np.mean([ML[(yy, 7)] - ML[(yy, 1)] for yy in full]), np.mean([MJ[(yy, 7)] - MJ[(yy, 1)] for yy in full])))
