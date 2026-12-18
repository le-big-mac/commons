#!/usr/bin/env python3
"""looks3.py: a look made after the checker's report 131, which found that the old Leipzig temperature series differs from its neighbour's by a SCALE and not by a
step (0.81 of Jena's degrees before December 1863, 1.03 after).  Made again here with my own sums, and asked a little further: is the scale the same in every
season, and against a second neighbour; does it change on one day?  Not named in any sheet; a look at a record's soundness, not at the weather."""
import os, sys, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/swithin3/src')); sys.path.insert(0, os.path.expanduser('~/swithin2/src'))
import numpy as np, sw3, sw2
era = sw3.EARLY; ids, R, T = sw3.load_dwd(era); names = {s: v[0].split('(')[0].strip() for s, v in sw2.stations().items()}
ix = {names[s].split('-')[0]: k for k, s in enumerate(ids)}; lz, jn, hp = T[ix['Leipzig']], T[ix['Jena']], T[ix['Hohenpeißenberg']]
day = np.array([dt.date.fromordinal(era.D0 + i) for i in range(era.ND)]); yr = np.array([d.year for d in day]); mo = np.array([d.month for d in day]); cut = (dt.date(1863, 12, 1) - dt.date(era.Y0, 1, 1)).days
def scale(a, b, sel):
    k = sel & ~np.isnan(a) & ~np.isnan(b); x, y = b[k], a[k]
    if k.sum() < 200: return None
    r = np.corrcoef(x, y)[0, 1]; s_tls = y.std() / x.std(); c = y.mean() - s_tls * x.mean(); return k.sum(), s_tls, c, r, float(np.sum(x * y) / np.sum(x * x))
P = print
P('looks3.py: the old Leipzig temperatures against two neighbours (daily means; "scale" = Leipzig\'s spread over the neighbour\'s; "at nought" = Leipzig\'s reading when the neighbour has 0.0 by the line through the two means; "through nought" = the slope of a line forced through 0)')
before = np.arange(era.ND) < cut
for nb, arr in (('Jena', jn), ('Hohenpeißenberg', hp)):
    for lab, sel in (('1840 to November 1863', before & (yr >= 1840)), ('December 1863 to 1881', ~before)):
        r = scale(lz, arr, sel)
        if r: P('   against %-16s %-22s %6d days: scale %.3f, at nought %+.2f, tie %.3f, through nought %.3f' % (nb + ',', lab + ':', *r))
rj = scale(lz, jn, before & (yr >= 1840))[1] / scale(lz, jn, ~before)[1]; rh = scale(lz, hp, before & (yr >= 1840))[1] / scale(lz, hp, ~before)[1]
P('   THE SCALE BEFORE OVER THE SCALE AFTER: %.3f against Jena, %.3f against Hohenpeißenberg (a degree of the old Reaumur scale is 1.25 Celsius degrees, so readings in Reaumur degrees taken for Celsius would give 0.800)' % (rj, rh))
P('   season by season against Jena (scale; through nought):')
for lab, sel0 in (('1840 to November 1863', before & (yr >= 1840)), ('December 1863 to 1881', ~before)):
    P('     %-22s ' % (lab + ':') + '; '.join('%s %.2f, %.2f' % (nm, *[scale(lz, jn, sel0 & np.isin(mo, ms))[i] for i in (1, 4)]) for nm, ms in (('winter', (12, 1, 2)), ('spring', (3, 4, 5)), ('summer', (6, 7, 8)), ('autumn', (9, 10, 11)))))
P('   month by month about the change: Leipzig less Jena (mean of the days both have), and Leipzig less 0.8 of Jena:')
for y, m in [(1863, k) for k in range(6, 13)] + [(1864, k) for k in range(1, 7)]:
    k = (yr == y) & (mo == m) & ~np.isnan(lz) & ~np.isnan(jn)
    if k.sum() >= 20: P('     %d-%02d: %+.2f   %+.2f   (Jena %+.1f, %d days)' % (y, m, (lz[k] - jn[k]).mean(), (lz[k] - 0.8 * jn[k]).mean(), jn[k].mean(), k.sum()))
P('   the last days of November and the first of December 1863 (Leipzig, Jena, Leipzig over Jena):')
for i in range(cut - 6, cut + 6):
    if not np.isnan(lz[i]) and not np.isnan(jn[i]): P('     %s  %+5.1f  %+5.1f  %s' % (day[i], lz[i], jn[i], ('%.2f' % (lz[i] / jn[i])) if abs(jn[i]) >= 2 else '  -'))
yrs = [y for y in range(1830, 1882) if (~np.isnan(lz[yr == y])).sum() > 350]
P('   Leipzig\'s own yearly means (years with 350 days or more): 1840 to 1862: %.2f; 1864 to 1881: %.2f; their ratio %.3f' % (np.mean([np.nanmean(lz[yr == y]) for y in yrs if 1840 <= y <= 1862]), np.mean([np.nanmean(lz[yr == y]) for y in yrs if 1864 <= y]), np.mean([np.nanmean(lz[yr == y]) for y in yrs if 1840 <= y <= 1862]) / np.mean([np.nanmean(lz[yr == y]) for y in yrs if 1864 <= y])))

# ---- b. what the study's figures become if the old Leipzig readings are taken for Reaumur degrees and turned into Celsius (divided by 0.8) ----
P('b. THE EARLY GERMAN YEARS BY WARMTH WITH THE OLD LEIPZIG READINGS DIVIDED BY 0.8 (before 1 December 1863)')
T2 = T.copy(); k = ix['Leipzig']; T2[k, :cut] = T2[k, :cut] / 0.8
f = lambda r, i: '%.1f (the coins: %.1f to %.1f%s)' % (100 * r['v'][i], 100 * r['lo'][i], 100 * r['hi'][i], '; clear' if r['clear'][i] else '')
for gap, word in ((sw3.GAP, 'ten days left out (G1\'s figure)'), (0, 'the 49 days'), (20, 'twenty days left out')):
    (_, _), (wE, wA) = sw3.tables(era, R, T2, gap); r = sw3.judge(era, wE, wA, 5000 + gap, draws=2); (_, _), (oE, oA) = sw3.tables(era, R, T, gap); o = sw3.judge(era, oE, oA, 5000 + gap, draws=2)
    P('   %-32s J %s; U %.1f; J less U %+.1f   | as the file has it: J %s; U %.1f' % (word + ':', f(r, 0), 100 * r['v'][1], 100 * r['v'][2], f(o, 0), 100 * o['v'][1]))
    if gap in (0, sw3.GAP):
        for lab, cE, cA in (('turned into Celsius', wE, wA), ('as the file has it', oE, oA)):
            e, a = cE[:, k, :-1], cA[:, k, 1:]; v = (e != 0) & (a != 0); P('       Leipzig against the wrong year (the next year\'s days after), %s: %.1f in 100' % (lab, 100 * ((e == a) & v).sum() / v.sum()))

# ---- c. over which years does the scale hold? (stretches cut at the station's moves, by the service's own notes on it) ----
P('c. THE SCALE STRETCH BY STRETCH (Leipzig\'s spread over the neighbour\'s; the cuts are the dates of the station\'s moves in the service\'s notes, and 1 December 1863)')
for a, b in ((dt.date(1809, 1, 1), dt.date(1824, 12, 31)), (dt.date(1825, 1, 1), dt.date(1839, 12, 31)), (dt.date(1840, 1, 1), dt.date(1849, 12, 31)), (dt.date(1850, 1, 1), dt.date(1860, 4, 30)), (dt.date(1860, 5, 1), dt.date(1861, 8, 31)), (dt.date(1861, 9, 1), dt.date(1863, 11, 30)), (dt.date(1863, 12, 1), dt.date(1881, 12, 31))):
    sel = (day >= a) & (day <= b); o = []
    for nm, arr in (('Jena', jn), ('Hohenpeißenberg', hp)):
        kk = sel & ~np.isnan(lz) & ~np.isnan(arr); o.append('%s %s' % (nm, ('%.3f (%d days)' % (lz[kk].std() / arr[kk].std(), kk.sum())) if kk.sum() > 300 else 'too few days'))
    P('   %s to %s: %s' % (a, b, '; '.join(o)))
