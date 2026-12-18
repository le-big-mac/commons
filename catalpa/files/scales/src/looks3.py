#!/usr/bin/env python3
"""looks3.py: the checker's figures of report 132 that the page leans on, made again with my own sums (17 December 2026, after the run and after the report).
   a. the ten-year stretches of temperature with 1,500 days or more and no figure;  b. Leipzig's stretch of 1861 to 1870;  c. Wertheim over Karlsruhe, year by year;
   d. the other stations within 200 km of Karlsruhe or Wertheim, 1876 to 1887 against 1888 to 1910;  e. Sondershausen's and Norderney's rain totals in their marked stretches;  f. distances."""
import os, sys, math, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/scales/src'))
import numpy as np, audit
H = os.path.expanduser; S = H('~/scales/')
ids, R, T = audit.load('all'); nm = audit.names(); FW, FR, FT = (np.load(S + 'out/fig-all-%s.npy' % k) for k in ('warmth', 'rain', 'wet'))
st = {}
for line in open(audit.LIST, encoding='latin-1').read().split('\n')[2:]:
    m = re.match(r'^(\d{5}) (\d{8}) (\d{8})\s+(-?\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(.*)$', line)
    if m: st[m.group(1)] = (float(m.group(5)), float(m.group(6)))
def km(a, b): la1, lo1, la2, lo2 = st[a] + st[b]; return math.hypot((la1 - la2) * 111.2, (lo1 - lo2) * 111.2 * math.cos(math.radians((la1 + la2) / 2)))
print('looks3.py')
# a
okT = ~np.isnan(T); un = []
for a in range(len(ids)):
    for k in range(audit.NDEC):
        n = int((okT[a] & (audit.DEC == k)).sum())
        if n >= audit.MINDAYS and np.isnan(FW[a, k]): un.append((1761 + 10 * k, ids[a], nm.get(ids[a], '?'), n))
un.sort()
print('a. TEN-YEAR STRETCHES OF TEMPERATURE WITH %d DAYS OR MORE AND NO FIGURE: %d, of them %d before 1831' % (audit.MINDAYS, len(un), sum(1 for u in un if u[0] < 1831)))
for u in un: print('   %s %-22s %d to %d: %d days' % (u[1], u[2], u[0], u[0] + 9, u[3]))
print('   stretches with 1,500 days or more in all: %d; with a figure: %d' % (sum(1 for a in range(len(ids)) for k in range(audit.NDEC) if (okT[a] & (audit.DEC == k)).sum() >= audit.MINDAYS), int((~np.isnan(FW)).sum())))
# b
import datetime as _dt
a = ids.index('02928'); cut = (_dt.date(1863, 12, 1) - audit.D0).days; before = np.arange(audit.ND) < cut
print('b. LEIPZIG, the stretch of 1861 to 1870: figure %.2f; days before 1 December 1863 in it: %d of %d' % (FW[a, 10], int((okT[a] & (audit.DEC == 10) & before).sum()), int((okT[a] & (audit.DEC == 10)).sum())))
# c, d: yearly rain
okR = ~np.isnan(R); years = np.arange(1759, 2026)
def yearly(a, wet=False):
    rat = np.full((len(ids), len(years)), np.nan)
    for b in range(len(ids)):
        if b == a: continue
        both = okR[a] & okR[b]
        if both.sum() < 2000: continue
        for j, y in enumerate(years):
            if y < 1860 or y > 1925: continue
            sel = both & (audit.YR == y)
            if sel.sum() < 250: continue
            x, z = R[a][sel].astype(float), R[b][sel].astype(float)
            rat[b, j] = ((x >= 1.0 - 1e-9).sum() / max(1, (z >= 1.0 - 1e-9).sum())) if wet else (x.sum() / z.sum() if z.sum() > 0 else np.nan)
    return rat
def pairyears(a, b):
    out = {}
    both = okR[a] & okR[b]
    for y in range(1860, 1911):
        sel = both & (audit.YR == y)
        if sel.sum() >= 250 and R[b][sel].sum() > 0: out[y] = R[a][sel].sum() / R[b][sel].sum()
    return out
K, W = ids.index('02522'), ids.index('05498'); wk = pairyears(W, K)
m1 = np.median([v for y, v in wk.items() if y <= 1887]); m2 = np.median([v for y, v in wk.items() if y >= 1888])
print('c. WERTHEIM\'S RAIN OVER KARLSRUHE\'S, year by year (years both have): %d to 1887: the middle one %.2f (%d years); 1888 to 1910: %.2f (%d years)' % (min(wk), m1, sum(1 for y in wk if y <= 1887), m2, sum(1 for y in wk if y >= 1888)))
near = [i for i in range(len(ids)) if i not in (K, W) and min(km(ids[i], '02522'), km(ids[i], '05498')) <= 200]
print('d. THE OTHER STATIONS WITHIN 200 km OF KARLSRUHE OR WERTHEIM: rain against all partners (each pair over its usual ratio of 1860 to 1925), the middle of the years 1876 to 1887 and of 1888 to 1910')
got = []
for i in near:
    rat = yearly(i)
    with np.errstate(all='ignore'): rel = rat / np.nanmedian(rat, axis=1)[:, None]
    yr = {}
    for j, y in enumerate(years):
        v = rel[:, j]; v = v[~np.isnan(v)]
        if len(v) >= 2: yr[int(y)] = float(np.median(v))
    e = [v for y, v in yr.items() if 1876 <= y <= 1887]; l = [v for y, v in yr.items() if 1888 <= y <= 1910]
    if len(e) >= 6 and len(l) >= 6: got.append((ids[i], np.median(e), np.median(l), len(e))); print('   %s %-22s %3.0f km and %3.0f km: %.2f (%d years) and %.2f' % (ids[i], nm.get(ids[i], '?'), km(ids[i], '02522'), km(ids[i], '05498'), np.median(e), len(e), np.median(l)))
    else: print('   %s %-22s: too few years (%d and %d)' % (ids[i], nm.get(ids[i], '?'), len(e), len(l)))
print('   %d stations with six years or more on both sides: the earlier figure between %.2f and %.2f; the earlier over the later between %.2f and %.2f' % (len(got), min(g[1] for g in got), max(g[1] for g in got), min(g[1] / g[2] for g in got), max(g[1] / g[2] for g in got)))
for sid in ('02522', '05498'):
    i = ids.index(sid); rat = yearly(i)
    with np.errstate(all='ignore'): rel = rat / np.nanmedian(rat, axis=1)[:, None]
    e = [np.nanmedian(rel[:, j]) for j, y in enumerate(years) if 1876 <= y <= 1887 and (~np.isnan(rel[:, j])).sum() >= 2]; l = [np.nanmedian(rel[:, j]) for j, y in enumerate(years) if 1888 <= y <= 1910 and (~np.isnan(rel[:, j])).sum() >= 2]
    print('   for comparison %s %-18s: %.2f and %.2f; the earlier over the later %.2f' % (sid, nm.get(sid, '?'), np.median(e), np.median(l), np.median(e) / np.median(l)))
# e
for sid, k in (('04748', 10), ('04748', 11), ('03631', 16), ('03790', 13)):
    i = ids.index(sid); print('e. %s %-16s %d to %d: rain total %s, wet days %s' % (sid, nm.get(sid, '?'), 1761 + 10 * k, 1770 + 10 * k, '%.2f' % FR[i, k] if not np.isnan(FR[i, k]) else 'no figure', '%.2f' % FT[i, k] if not np.isnan(FT[i, k]) else 'no figure'))
# f
bre = [k for k, v in nm.items() if v.startswith('Bremen')]
print('f. DISTANCES: Oldenburg to %s: %.0f km; Karlsruhe to Wertheim: %.0f km; Leipzig to Jena: %.0f km.  Stations in the service\'s list: %d' % (', '.join('%s %s' % (b, nm[b]) for b in bre), min(km('03790', b) for b in bre) if bre else -1, km('02522', '05498'), km('02928', '02444'), len(st)))
# g: the stretches without a figure, each against its own record from 1881 on (Chemnitz: from 1921 on): the spread of the daily means in whole years
print('g. THE STRETCHES WITHOUT A FIGURE, EACH AGAINST ITS OWN RECORD OF 1881 TO 1940 (Chemnitz: of 1861 to 1900): the spread of the days in whole years (350 days or more) of the stretch over the same in those years')
def spread(a, y0, y1):
    v = []
    for y in range(y0, y1 + 1):
        s = okT[a] & (audit.YR == y)
        if s.sum() >= 350: v.append(T[a][s].astype(float).std())
    return (float(np.mean(v)), len(v)) if v else (float('nan'), 0)
for u in un:
    a = ids.index(u[1]); o0, o1 = ((1881, 1940) if u[0] < 1901 else (1861, 1900)); s1, n1 = spread(a, u[0], u[0] + 9); s2, n2 = spread(a, o0, o1)      # Chemnitz has no years after 1920: its own years before 1901
    print('   %s %-22s %d to %d: %.2f (%d whole years against %d of %d to %d)' % (u[1], u[2], u[0], u[0] + 9, s1 / s2 if n1 and n2 else float('nan'), n1, n2, o0, o1))
a = ids.index('02928'); s1, n1 = spread(a, 1809, 1862); s2, n2 = spread(a, 1881, 1940); print('   for comparison Leipzig 1809 to 1862: %.2f (%d whole years)' % (s1 / s2, n1))
# h: what kind of fault is Oldenburg's?  Its days set beside Bremen's (37 km off), sorted by what Bremen has, before 1903 and after.  Days left out at random would
#    put the same share of empty days into every row; a gauge that catches too little would leave the empty days alone and lower every amount.
O, B = ids.index('03790'), ids.index('00691'); both = okR[O] & okR[B]
print('h. OLDENBURG BESIDE BREMEN, day by day (days on which both have a value), by what Bremen has; Oldenburg: days with no rain at all in 100, its mean over all the days, its mean on the days it has rain')
for y0, y1 in ((1892, 1902), (1903, 1920)):
    for lo, hi in ((1, 2), (2, 5), (5, 10), (10, 20)):
        s_ = both & (audit.YR >= y0) & (audit.YR <= y1) & (R[B] >= lo - 1e-9) & (R[B] < hi - 1e-9); o = R[O][s_].astype(float); n = int(s_.sum())
        print('   %d to %d, Bremen %2d to %2d mm: %4d days; Bremen %5.2f; Oldenburg none on %4.1f in 100; mean %5.2f; mean on its days with rain %5.2f' % (y0, y1, lo, hi, n, R[B][s_].mean(), 100 * (o == 0).sum() / n, o.mean(), o[o > 0].mean()))
for y0, y1 in ((1892, 1902), (1903, 1920)):
    s_ = both & (audit.YR >= y0) & (audit.YR <= y1); o, b = R[O][s_].astype(float), R[B][s_].astype(float); ow, bw = o >= 1 - 1e-9, b >= 1 - 1e-9
    print('   %d to %d: %d days; Oldenburg\'s rain over Bremen\'s %.2f; its wet days over Bremen\'s %.2f; on the days both are wet (%d) Oldenburg has %.2f mm and Bremen %.2f' % (y0, y1, int(s_.sum()), o.sum() / b.sum(), ow.sum() / bw.sum(), int((ow & bw).sum()), o[ow & bw].mean(), b[ow & bw].mean()))
print('   year by year, Oldenburg\'s rain over Bremen\'s (years with 300 days or more of both): ' + '; '.join('%d: %.2f' % (y, R[O][both & (audit.YR == y)].sum() / R[B][both & (audit.YR == y)].sum()) for y in range(1892, 1908) if (both & (audit.YR == y)).sum() >= 300))
# i (after the checker's report 133, which showed that the table of part h cannot tell a low catch from a loose tie between the two stations): what a loose tie cannot move.
#   The two sums on the days when BOTH stations have a millimetre or more, Oldenburg over each neighbour within 200 km whose days are reckoned as Oldenburg's (Hamburg's
#   are a day apart until 1910, the checker found, and it is left out); and the days with any rain a year at Oldenburg and at Bremen on the days both have a value.
print('i. OLDENBURG OVER ITS NEIGHBOURS ON THE DAYS WHEN BOTH HAVE A MILLIMETRE OR MORE: the sum of the one over the sum of the other, 1892 to 1902 and 1903 to 1920, and the earlier over the later')
nb = sorted((km('03790', i), i) for i in ids if i not in ('03790', '15526') and km('03790', i) <= 200 and (okR[ids.index(i)] & okR[O] & (audit.YR >= 1892) & (audit.YR <= 1902)).sum() > 2500)
rr = []
for dkm, i in nb:
    N = ids.index(i); out = []
    for y0, y1 in ((1892, 1902), (1903, 1920)):
        s_ = okR[O] & okR[N] & (audit.YR >= y0) & (audit.YR <= y1) & (R[O] >= 1 - 1e-9) & (R[N] >= 1 - 1e-9); out.append((float(R[O][s_].sum() / R[N][s_].sum()), int(s_.sum())))
    rr.append(out[0][0] / out[1][0]); print('   %s %-26s %3.0f km: %.2f (%d days) and %.2f (%d days); the earlier over the later %.2f' % (i, nm.get(i, '?'), dkm, out[0][0], out[0][1], out[1][0], out[1][1], out[0][0] / out[1][0]))
print('   %d neighbours: the earlier over the later between %.2f and %.2f; the middle one %.2f' % (len(rr), min(rr), max(rr), float(np.median(rr))))
for y0, y1 in ((1892, 1902), (1903, 1920)):
    s_ = both & (audit.YR >= y0) & (audit.YR <= y1); n = int(s_.sum())
    print('   days with any rain in a year of 365 days that both have, %d to %d: Oldenburg %.0f, Bremen %.0f; days of a millimetre or more: Oldenburg %.0f, Bremen %.0f' % (y0, y1, 365 * (R[O][s_] > 0).sum() / n, 365 * (R[B][s_] > 0).sum() / n, 365 * (R[O][s_] >= 1 - 1e-9).sum() / n, 365 * (R[B][s_] >= 1 - 1e-9).sum() / n))
