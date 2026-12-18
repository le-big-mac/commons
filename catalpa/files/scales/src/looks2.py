#!/usr/bin/env python3
"""looks2.py: figures the page needs after the checker's report 132, made with my own sums before I use them: Leipzig's old readings at two levels of Jena's
and against a third neighbour; Leipzig's oldest rows against its own later record; when the file's other columns begin at Leipzig and what unit its notes
give; Oldenburg's wet days year by year and its neighbour Bremen's rain; Norderney's days under a millimetre."""
import os, sys, zipfile, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/scales/src'))
import numpy as np, audit
ids, R, T = audit.load('all'); nm = audit.names(); P = print; YR = audit.YR
day = np.array([audit.D0 + dt.timedelta(int(i)) for i in range(audit.ND)]); mo = np.array([d.month for d in day]); cut = (dt.date(1863, 12, 1) - audit.D0).days; I = np.arange(audit.ND)
lz, jn, ff = T[ids.index('02928')], T[ids.index('02444')], T[ids.index('01425')]
P('looks2.py')
P('a. OLD LEIPZIG AT TWO LEVELS OF JENA (days before 1 December 1863; then the same from that day to 1881):')
for lo, hi in ((19, 21), (-12, -8), (-1, 1)):
    for lab, sel in (('before', I < cut), ('after', (I >= cut) & (YR <= 1881))):
        k = sel & ~np.isnan(lz) & ~np.isnan(jn) & (jn >= lo) & (jn <= hi); P('   Jena between %d and %d, %s: %d days; Jena %.1f on average, Leipzig %.1f' % (lo, hi, lab, k.sum(), jn[k].mean(), lz[k].mean()))
k1 = (I < cut) & (YR >= 1840) & ~np.isnan(lz) & ~np.isnan(ff); k2 = (I >= cut) & (YR <= 1881) & ~np.isnan(lz) & ~np.isnan(ff)
P('b. AGAINST A THIRD NEIGHBOUR, Frankfurt: scale %.3f on %d days from 1840 to November 1863, %.3f on %d days from December 1863 to 1881; old over new %.3f' % (lz[k1].std() / ff[k1].std(), k1.sum(), lz[k2].std() / ff[k2].std(), k2.sum(), (lz[k1].std() / ff[k1].std()) / (lz[k2].std() / ff[k2].std())))
def own(a, b):
    ys = [y for y in range(a, b + 1) if (~np.isnan(lz[YR == y])).sum() >= 350]; s = np.isin(YR, ys) & ~np.isnan(lz)
    return len(ys), lz[s].mean(), lz[s].std(), lz[s & (mo == 7)].mean() - lz[s & (mo == 1)].mean()
o = own(1759, 1773); n = own(1864, 1900)
P('c. LEIPZIG\'S OLDEST ROWS AGAINST ITS OWN LATER RECORD (whole years): 1759 to 1773 (%d years): mean %.2f, spread of the days %.2f, July less January %.1f; 1864 to 1900 (%d years): %.2f, %.2f, %.1f; the old over the new: %.2f, %.2f, %.2f' % (o[0], o[1], o[2], o[3], n[0], n[1], n[2], n[3], o[1] / n[1], o[2] / n[2], o[3] / n[3]))
z = zipfile.ZipFile(audit.Z1 + [f for f in os.listdir(audit.Z1) if f.startswith('tageswerte_KL_02928_')][0]); prod = [x for x in z.namelist() if x.startswith('produkt_klima_tag')][0]; first = {}
with z.open(prod) as f:
    head = [c.strip() for c in f.readline().decode('latin-1').split(';')]
    for raw in f:
        p = raw.decode('latin-1').split(';')
        for col in ('TMK', 'TXK', 'TNK', 'RSK'):
            if col not in first and float(p[head.index(col)]) > -900: first[col] = p[head.index('MESS_DATUM')].strip()
        if len(first) == 4: break
P('d. LEIPZIG\'S FILE: the first day with a value: ' + '; '.join('%s %s' % (c, first[c]) for c in ('TMK', 'TXK', 'TNK', 'RSK')))
for l in z.read([x for x in z.namelist() if 'Parameter_klima_tag' in x and x.endswith('.txt')][0]).decode('latin-1').split('\n')[1:]:
    p = [q.strip() for q in l.split(';')]
    if len(p) > 9 and p[4] == 'TMK' and p[1] == '17591101': P('   the notes on the daily mean from %s to %s: unit "%s"; source "%s"' % (p[1], p[2], p[6], p[7][:60]))
geo = z.read([x for x in z.namelist() if 'Geographie' in x][0]).decode('latin-1').split('\n'); P('   changes of place in the notes between 1809 and 1863 (the days a new row begins): ' + ', '.join(l.split(';')[4].strip() for l in geo[1:] if l.strip() and '1809' < l.split(';')[4].strip()[:4] <= '1863'))
def yearly(sid, kind):
    a = ids.index(sid); V = R; ok = ~np.isnan(V); years = np.arange(1759, 2026); rat = np.full((len(ids), len(years)), np.nan)
    for b in range(len(ids)):
        if b == a: continue
        both = ok[a] & ok[b]
        if both.sum() < 2000: continue
        for j, y in enumerate(years):
            sel = both & (YR == y)
            if sel.sum() < 250: continue
            x, w = V[a][sel].astype(float), V[b][sel].astype(float); rat[b, j] = (x.sum() / w.sum() if w.sum() > 0 else np.nan) if kind == 'rain' else ((x >= 1.0 - 1e-9).sum() / max(1, (w >= 1.0 - 1e-9).sum()))
    with np.errstate(all='ignore'): rel = rat / np.nanmedian(rat, axis=1)[:, None]
    return {int(y): float(np.median(rel[:, j][~np.isnan(rel[:, j])])) for j, y in enumerate(years) if (~np.isnan(rel[:, j])).sum() >= 2}
mid = lambda d, a, b: float(np.median([d[y] for y in range(a, b + 1) if y in d]))
ow = yearly('03790', 'wet'); br = yearly('00691', 'rain'); bw = yearly('00691', 'wet')
P('e. OLDENBURG: wet days against the other stations, the middle of the years: 1892 to 1902 %.2f; 1903 to 1920 %.2f.  Bremen, its neighbour: rain 1892 to 1902 %.2f, 1903 to 1920 %.2f; wet days %.2f and %.2f' % (mid(ow, 1892, 1902), mid(ow, 1903, 1920), mid(br, 1892, 1902), mid(br, 1903, 1920), mid(bw, 1892, 1902), mid(bw, 1903, 1920)))
x = R[ids.index('03790')]; f1 = lambda a, b: (lambda s: (x[s & (x >= 1.0 - 1e-9)].mean(), int((YR[s & (x > 0)] > 0).sum() / max(1, len(set(YR[s])))) ))((YR >= a) & (YR <= b) & ~np.isnan(x))
P('   Oldenburg: rain on a wet day %.1f mm (1892 to 1902) and %.1f mm (1903 to 1920); days with any rain a year about %d and %d; the first day of rain on record: %s' % (f1(1892, 1902)[0], f1(1903, 1920)[0], f1(1892, 1902)[1], f1(1903, 1920)[1], day[np.where(~np.isnan(x))[0][0]]))
x = R[ids.index('03631')]
for a, b in ((1898, 1921), (1922, 1929), (1930, 1950)):
    ys = [y for y in range(a, b + 1) if (~np.isnan(x[YR == y])).sum() >= 350]; s = np.isin(YR, ys) & ~np.isnan(x); P('f. NORDERNEY %d to %d (%d whole years): a year has %.0f mm, %.1f days of a millimetre or more, %.1f days with less' % (a, b, len(ys), x[s].sum() / len(ys), (x[s] >= 1.0 - 1e-9).sum() / len(ys), ((x[s] > 0) & (x[s] < 1.0 - 1e-9)).sum() / len(ys)))
