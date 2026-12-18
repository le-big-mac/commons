#!/usr/bin/env python3
"""wlooks.py (after the run of waudit.py real; 17 December 2026).
   a. the reader: three rows of the archive as raw lines beside what my reader made of them;
   b. Leipzig in the archive (two records) beside the German weather service's daily file (station 02928): month by month, by blocks of years: is the archive's
      figure the service's, or 1.25 times it?  And the archive's source flag for those months;
   c. Leipzig's figures in the check, stretch by stretch;
   d. Granada, 1871 to 1880;
   e. the marks between (outside the band, not beyond 0.86 or 1.16): which stations have two or more;
   f. the check's reach: a four fifths planted in sound real station-stretches, whole and in part: how many are marked;
   g. old stations without three later stretches; pairs of old stations that are one record twice."""
import os, sys, tarfile, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True; H = os.path.expanduser; sys.path.insert(0, H('~/world/src')); sys.path.insert(0, H('~/scales/src'))
import numpy as np, waudit as W
ids, pos, names, T, nrow, nany, nflag = W.load(); use = W.swing(T) >= W.MINSWING; fig = np.load(W.D + 'out/fig.npy'); npart = np.load(W.D + 'out/npart.npy'); n = len(ids); kk = lambda y: (y - W.Y0) // 10; mi = lambda y, m: (y - W.Y0) * 12 + m - 1
X = T.reshape(n, W.NS, 120).astype(np.float64); ok = ~np.isnan(X); KM = W.kmat(pos)
print('wlooks.py')
# a
want = {('GMXLT015642', 1759), ('GMXLT015642', 1861), ('GMM00010471', 1864)}; t = tarfile.open(W.TAR); dat = [m for m in t.getmembers() if m.name.endswith('.dat')][0]; flags = {}
for raw in t.extractfile(dat):
    line = raw.decode('latin-1'); i = line[0:11]
    if i in ('GMXLT015642', 'GMM00010471'):
        y = int(line[11:15]); flags[(i, y)] = [line[26 + 8 * m] for m in range(12)]
        if (i, y) in want:
            a = ids.index(i); print('a. THE RAW LINE: %s' % line.rstrip()); print('   MY READER:    %s %d: %s' % (i, y, ' '.join('%6.2f' % v if not np.isnan(v) else '   ...' for v in T[a, mi(y, 1):mi(y, 12) + 1])))
# b
import audit as A
dids, R, DT = A.load('all'); L = dids.index('02928'); days = [A.D0 + dt.timedelta(int(i)) for i in range(A.ND)]; ym = np.array([d.year * 100 + d.month for d in days]); dwd = {}
for y in range(1759, 1901):
    for m in range(1, 13):
        s = (ym == y * 100 + m) & ~np.isnan(DT[L])
        if s.sum() >= 25: dwd[(y, m)] = float(DT[L][s].mean())
print('b. LEIPZIG IN THE ARCHIVE BESIDE THE GERMAN SERVICE\'S DAILY FILE (monthly means of its daily values; months with 25 days or more)')
for i in ('GMXLT015642', 'GMM00010471'):
    a = ids.index(i); first = int(np.where(~np.isnan(T[a]))[0].min()); last = int(np.where(~np.isnan(T[a]))[0].max())
    print('   %s %s (%.2f N, %.2f E): months %d-%02d to %d-%02d, %d in all' % (i, names[a], pos[a][0], pos[a][1], W.Y0 + first // 12, first % 12 + 1, W.Y0 + last // 12, last % 12 + 1, int((~np.isnan(T[a])).sum())))
    for lab, lo, hi in (('1759 to 1773', (1759, 1), (1773, 12)), ('1809 to 1839', (1809, 1), (1839, 12)), ('1840 to 1859', (1840, 1), (1859, 12)), ('1860 to November 1863', (1860, 1), (1863, 11)), ('December 1863 to 1881', (1863, 12), (1881, 12)), ('1882 to 1900', (1882, 1), (1900, 12))):
        g, d, fl = [], [], {}
        for (y, m), v in sorted(dwd.items()):
            if lo <= (y, m) <= hi and not np.isnan(T[a, mi(y, m)]): g.append(float(T[a, mi(y, m)])); d.append(v); f_ = flags.get((i, y), [' '] * 12)[m - 1]; fl[f_] = fl.get(f_, 0) + 1
        if len(g) < 12: print('      %-24s %4d months both have' % (lab, len(g))); continue
        g, d = np.array(g), np.array(d); same = int((np.abs(g - d) <= 0.05).sum()); conv = int((np.abs(g - 1.25 * d) <= 0.10).sum())
        print('      %-24s %4d months both have: the archive on the service\'s: scale %.3f; the archive less the service\'s %+.2f on average; the same figure (within 0.05) in %d months; 1.25 times it (within 0.10) in %d; source flags: %s' % (lab, len(g), np.polyfit(d, g, 1)[0], float((g - d).mean()), same, conv, ', '.join('"%s" %d' % (c, q) for c, q in sorted(fl.items()))))
# c
for i in ('GMXLT015642', 'GMM00010471'):
    a = ids.index(i); print('c. %s %s in the check: %s' % (i, names[a], '; '.join('%s %.2f (%d)' % (W.sname(k), fig[a, k], npart[a, k]) for k in range(kk(1751), kk(1901)) if not np.isnan(fig[a, k]))))
# d
a = ids.index('SPE00120098'); print('d. GRANADA (%s): first month %d; figures: %s' % (ids[a], W.Y0 + int(np.where(~np.isnan(T[a]))[0].min()) // 12, '; '.join('%s %.2f (%d)' % (W.sname(k), fig[a, k], npart[a, k]) for k in range(W.NS) if not np.isnan(fig[a, k]))))
for y in range(1866, 1890):
    v = T[a, mi(y, 1):mi(y, 12) + 1]
    if (~np.isnan(v)).sum(): print('      %d: %s' % (y, ' '.join('%5.1f' % x if not np.isnan(x) else '  ...' for x in v)))
norm = np.nanmean(T[a].reshape(-1, 12)[kk(1901) * 10:], axis=0); print('      its twelve monthly means from 1901 on: ' + ' '.join('%5.1f' % x for x in norm))
# e
lo, hi = W.BAND; mid = [(a, k, fig[a, k]) for a in range(n) for k in range(W.OLD + 1) if not np.isnan(fig[a, k]) and ((0.86 < fig[a, k] < lo) or (hi < fig[a, k] < 1.16))]
cnt = {}
for a, k, f in mid: cnt.setdefault(a, []).append((k, f))
print('e. THE MARKS BETWEEN: %d station-stretches at %d stations; below the band %d, above it %d; stations with two or more:' % (len(mid), len(cnt), sum(1 for a, k, f in mid if f < lo), sum(1 for a, k, f in mid if f > hi)))
def own(a, k):
    """the station's yearly swing (warmest month less coldest, whole years) in stretch k over the same in its whole years from 1901 on; and its mean of the year less the same"""
    def sw(y0, y1):
        v = [(T[a, mi(y, 1):mi(y, 12) + 1].max() - T[a, mi(y, 1):mi(y, 12) + 1].min(), T[a, mi(y, 1):mi(y, 12) + 1].mean()) for y in range(y0, y1 + 1) if not np.isnan(T[a, mi(y, 1):mi(y, 12) + 1]).any()]
        return (np.mean([x[0] for x in v]), np.mean([x[1] for x in v]), len(v)) if v else (np.nan, np.nan, 0)
    s1, m1, n1 = sw(W.Y0 + 10 * k, W.Y0 + 10 * k + 9); s2, m2, n2 = sw(1901, 2020); return (s1 / s2, m1 - m2, n1, n2)
for a, L_ in sorted(cnt.items(), key=lambda x: ids[x[0]]):
    if len(L_) >= 2: print('      %s %-28s %s' % (ids[a], names[a], '; '.join('%s %.2f (%d partners; own swing %.2f, year %+.1f)' % ((W.sname(k), f, npart[a, k]) + own(a, k)[:2]) for k, f in L_)))
print('   the single ones: ' + '; '.join('%s %s %s %.2f' % (ids[a], names[a][:14], W.sname(L_[0][0]), L_[0][1]) for a, L_ in sorted(cnt.items(), key=lambda x: x[1][0][0]) if len(L_) == 1))
# f: the check's reach
def station_fig(a, Xa):
    """the figures of station a (all stretches) with its own months replaced by Xa (NS x 120), against its partners as they stand"""
    oka = ~np.isnan(Xa); xa0 = np.where(oka, Xa, 0.0); out = {}
    for b in np.where((KM[a] <= W.RKM) & use)[0]:
        if b == a: continue
        m = oka & ok[b]; c = m.sum(1); good = c >= W.MINM
        if good.sum() < 3: continue
        g = np.where(good)[0]; mm = m[g]; cc = c[g].astype(float); xa = xa0[g] * mm; xb = np.where(ok[b], X[b], 0.0)[g] * mm
        va = (xa * xa).sum(1) / cc - (xa.sum(1) / cc) ** 2; vb = (xb * xb).sum(1) / cc - (xb.sum(1) / cc) ** 2
        if (va <= 0).any() or (vb <= 0).any(): continue
        r = np.sqrt(va / vb); r = r / np.median(r)
        for j, k in enumerate(g): out.setdefault(int(k), []).append(r[j])
    return {k: float(np.median(v)) for k, v in out.items() if len(v) >= W.MINPART}
rng = np.random.default_rng(1863); sound = [(a, k) for a in range(n) for k in range(W.OLD + 1) if not np.isnan(fig[a, k]) and 0.97 <= fig[a, k] <= 1.03 and npart[a, k] >= 3]
pick = [sound[i] for i in rng.choice(len(sound), 120, replace=False)]; res = {10: [], 6: [], 4: []}
for a, k in pick:
    base = station_fig(a, X[a])
    assert abs(base[k] - fig[a, k]) < 1e-9, (base[k], fig[a, k])
    for yrs in (10, 6, 4):
        Xa = X[a].copy(); Xa[k, :12 * yrs] *= 0.8; res[yrs].append(station_fig(a, Xa).get(k, np.nan))
for yrs in (10, 6, 4):
    v = np.array(res[yrs]); print('f. A FOUR FIFTHS PLANTED in %d sound station-stretches drawn by lot (figure 0.97 to 1.03 as they stand), for the first %d years of the ten: the figure then lies between %.2f and %.2f, the middle one %.2f; at 0.86 or less: %d; outside the band: %d' % (len(v), yrs, np.nanmin(v), np.nanmax(v), np.nanmedian(v), int((v <= 0.86).sum()), int(((v < lo) | (v > hi)).sum())))
print('   of the %d sound station-stretches the lot was drawn from, by stretch: %s' % (len(sound), '; '.join('%s %d' % (W.sname(k), sum(1 for a, q in sound if q == k)) for k in range(W.OLD + 1) if any(q == k for a, q in sound))))
# g
cntm = ok.sum(2); later = [(a, int((cntm[a, W.OLD + 1:] >= W.MINM).sum())) for a in range(n) if use[a] and not np.isnan(fig[a, :W.OLD + 1]).all()]
print('g. OLD STATIONS WITH A FIGURE before 1881: %d; with three or more stretches of 84 months from 1881 on: %d; with none: %d (%s)' % (len(later), sum(1 for a, c in later if c >= 3), sum(1 for a, c in later if c == 0), '; '.join('%s %s' % (ids[a], names[a][:16]) for a, c in later if c == 0)[:600]))
nofig = sum(1 for a in range(n) for k in range(W.OLD + 1) if use[a] and cntm[a, k] >= W.MINM and np.isnan(fig[a, k])); print('   station-stretches beginning 1871 or earlier with 84 months or more and NO figure (fewer than three partners): %d; by stretch: %s' % (nofig, '; '.join('%s %d' % (W.sname(k), sum(1 for a in range(n) if use[a] and cntm[a, k] >= W.MINM and np.isnan(fig[a, k]))) for k in range(W.OLD + 1) if any(use[a] and cntm[a, k] >= W.MINM and np.isnan(fig[a, k]) for a in range(n)))))
twins = []
for a in range(n):
    for b in np.where((KM[a] <= 30) & (np.arange(n) > a))[0]:
        m = ~np.isnan(T[a]) & ~np.isnan(T[b]) & (np.arange(W.NM) < mi(1881, 1))
        if m.sum() >= 60 and np.abs(T[a][m] - T[b][m]).mean() <= 0.05: twins.append((ids[a], ids[b], int(m.sum())))
print('   pairs of old stations within 30 km whose months before 1881 are the same to 0.05 on average (one record twice): %d: %s' % (len(twins), '; '.join('%s = %s (%d months)' % t_ for t_ in twins[:12])))
# h: Leipzig, the archive less 1.25 times the service's, by finer blocks (the older record of the two, GMXLT015642)
a = ids.index('GMXLT015642'); print('h. LEIPZIG (GMXLT015642): the archive\'s month less 1.25 times the German service\'s, by blocks; and the archive\'s whole years')
for lab, lo_, hi_ in (('1759 to 1773', (1759, 1), (1773, 12)), ('1809 to 1811', (1809, 1), (1811, 12)), ('1825 to 1826', (1825, 1), (1826, 12)), ('1830 to 1839', (1830, 1), (1839, 12)), ('1840 to 1849', (1840, 1), (1849, 12)), ('1850 to 1859', (1850, 1), (1859, 12)), ('1860 to November 1863', (1860, 1), (1863, 11))):
    d = np.array([float(T[a, mi(y, m)]) - 1.25 * v for (y, m), v in sorted(dwd.items()) if lo_ <= (y, m) <= hi_ and not np.isnan(T[a, mi(y, m)])])
    if len(d): print('      %-22s %3d months: the middle difference %+.2f; within 0.10: %3d; within 0.25: %3d; within 0.50: %3d; the largest either way %.2f' % (lab, len(d), np.median(d), int((np.abs(d) <= 0.10).sum()), int((np.abs(d) <= 0.25).sum()), int((np.abs(d) <= 0.50).sum()), np.abs(d).max()))
def ymeans(v, y0, y1): return [float(v[mi(y, 1):mi(y, 12) + 1].mean()) for y in range(y0, y1 + 1) if not np.isnan(v[mi(y, 1):mi(y, 12) + 1]).any()]
for lab, y0, y1 in (('1760 to 1772', 1760, 1772), ('1831 to 1862', 1831, 1862), ('1864 to 1900', 1864, 1900)):
    v = ymeans(T[a], y0, y1); dv = [np.mean([dwd[(y, m)] for m in range(1, 13)]) for y in range(y0, y1 + 1) if all((y, m) in dwd for m in range(1, 13))]
    print('      whole years %s: the archive %.2f (%d years); the German service\'s file %.2f (%d years)' % (lab, np.mean(v) if v else float('nan'), len(v), np.mean(dv) if dv else float('nan'), len(dv)))
# i: the marks below the band, year by year: the slope of the station's twelve monthly means on each partner's in that year, over the same slope in the pair's years from 1901 on;
#    and the level (the station's year less the partner's, less the same from 1901 on); the middle one over the partners with the year
def yearly(a, y):
    va = T[a, mi(y, 1):mi(y, 12) + 1]
    if np.isnan(va).any(): return None
    sl, lv = [], []
    for b in np.where((KM[a] <= W.RKM) & use)[0]:
        if b == a: continue
        vb = T[b, mi(y, 1):mi(y, 12) + 1]
        if np.isnan(vb).any(): continue
        ref = [yy for yy in range(1901, 2021) if not np.isnan(T[a, mi(yy, 1):mi(yy, 12) + 1]).any() and not np.isnan(T[b, mi(yy, 1):mi(yy, 12) + 1]).any()]
        if len(ref) < 20: continue
        ra = np.concatenate([T[a, mi(yy, 1):mi(yy, 12) + 1] for yy in ref]); rb = np.concatenate([T[b, mi(yy, 1):mi(yy, 12) + 1] for yy in ref])
        s0 = np.polyfit(rb, ra, 1)[0]; sl.append(np.polyfit(vb, va, 1)[0] / s0); lv.append((va.mean() - vb.mean()) - (ra.mean() - rb.mean()))
    return (float(np.median(sl)), float(np.median(lv)), len(sl)) if len(sl) >= 3 else None
below = sorted([(a_, k, f) for a_, k, f in mid if f < lo], key=lambda x: (ids[x[0]], x[1])); print('i. THE %d MARKS BELOW THE BAND, YEAR BY YEAR (slope over the pair\'s slope from 1901 on; level in degrees; three partners or more): years with a slope of 0.86 or less AND a level a degree or more low' % len(below))
tot = 0; hits = []
for a_, k, f in below:
    ys = []
    for y in range(W.Y0 + 10 * k, W.Y0 + 10 * k + 10):
        r = yearly(a_, y)
        if r is None: continue
        tot += 1
        if r[0] <= 0.86 and r[1] <= -1.0: ys.append('%d (%.2f, %+.1f)' % (y, r[0], r[1]))
    if ys: hits.append('%s %s %s: %s' % (ids[a_], names[a_][:18], W.sname(k), ', '.join(ys)))
print('   station-years looked at: %d; with both: %d station-stretches: %s' % (tot, len(hits), '; '.join(hits) if hits else 'none'))
print('   the same for a known case, made by hand: the German file\'s Leipzig put in the archive\'s place for 1851 to 1863: ', end='')
Tsave = T[ids.index('GMM00010471')].copy(); a_ = ids.index('GMM00010471')
for (y, m), v in dwd.items():
    if 1851 <= y <= 1863: T[a_, mi(y, m)] = v
out = [yearly(a_, y) for y in range(1851, 1864)]; print('; '.join('%d %.2f %+.1f' % (y, r[0], r[1]) for y, r in zip(range(1851, 1864), out) if r)); T[a_] = Tsave
# j: the old stations with no stretch of 84 months from 1881 on (a whole-life fault would leave no mark): each against its partners plainly
print('j. THE OLD STATIONS WITH NO LATER STRETCH: the spread of their monthly means over each partner\'s on the months both have (not over a usual ratio), and their mean less the partner\'s; the middle ones, and how the partners within 300 km stand')
for a_, c in later:
    if c != 0: continue
    rs, ds, near = [], [], []
    for b in np.where((KM[a_] <= W.RKM) & use)[0]:
        if b == a_: continue
        m = ~np.isnan(T[a_]) & ~np.isnan(T[b])
        if m.sum() < 84: continue
        r = float(T[a_][m].std() / T[b][m].std()); d = float((T[a_][m] - T[b][m]).mean()) + 0.0065 * float(pos[a_][2] - pos[b][2]) if pos[a_][2] > -900 and pos[b][2] > -900 else float('nan'); rs.append(r); ds.append(d)
        if KM[a_][b] <= 300: near.append((r, d))
    if len(rs) >= 3: print('   %s %-18s %6.1f N %6.1f E: spread over partners\' %.2f (%d partners); within 300 km: %s' % (ids[a_], names[a_][:18], pos[a_][0], pos[a_][1], np.median(rs), len(rs), ('spread %.2f, mean (set to one height) %+.1f, %d partners' % (np.median([x[0] for x in near]), np.nanmedian([x[1] for x in near]), len(near))) if near else 'none'))
# k: Leipzig 1809 to 1811 and 1825 to 1826, where the archive is NOT 1.25 times the German file: is it the German file's own figure there?
a = ids.index('GMXLT015642'); print('k. LEIPZIG (GMXLT015642), the months where the archive is not 1.25 times the German file')
for lab, lo_, hi_ in (('1809 to 1811', (1809, 1), (1811, 12)), ('1825 to 1826', (1825, 1), (1826, 12)), ('1830 to 1839', (1830, 1), (1839, 12))):
    g = np.array([float(T[a, mi(y, m)]) for (y, m), v in sorted(dwd.items()) if lo_ <= (y, m) <= hi_ and not np.isnan(T[a, mi(y, m)])]); d = np.array([v for (y, m), v in sorted(dwd.items()) if lo_ <= (y, m) <= hi_ and not np.isnan(T[a, mi(y, m)])])
    print('   %s: %d months; the archive on the German file: scale %.3f, tie %.3f; the archive less the German file: the middle %+.2f; within 0.10 of the German file itself: %d; within 0.10 of 1.25 times it: %d' % (lab, len(g), np.polyfit(d, g, 1)[0], float(np.corrcoef(d, g)[0, 1]), float(np.median(g - d)), int((np.abs(g - d) <= 0.10).sum()), int((np.abs(g - 1.25 * d) <= 0.10).sum())))
for y in (1809, 1810, 1811, 1825, 1826):
    print('      %d  the archive:     %s' % (y, ' '.join('%6.2f' % T[a, mi(y, m)] if not np.isnan(T[a, mi(y, m)]) else '   ...' for m in range(1, 13)))); print('            the German file: %s' % ' '.join('%6.2f' % dwd[(y, m)] if (y, m) in dwd else '   ...' for m in range(1, 13)))
print('   the archive\'s months of this record by year, 1759 to 1863 (how many of twelve): ' + ' '.join('%d:%d' % (y, int((~np.isnan(T[a, mi(y, 1):mi(y, 12) + 1])).sum())) for y in range(1759, 1864) if (~np.isnan(T[a, mi(y, 1):mi(y, 12) + 1])).sum() < 12))
# l: small counts for the reading, and the months of Leipzig in both files for the page's picture
bs = sorted(set(a_ for a_, k, f in below)); print('l. the marks below the band: %d station-stretches at %d stations, between %.2f and %.2f; above it: %d at %d stations, between %.2f and %.2f' % (len(below), len(bs), min(f for a_, k, f in below), max(f for a_, k, f in below), sum(1 for a_, k, f in mid if f > hi), len(set(a_ for a_, k, f in mid if f > hi)), min(f for a_, k, f in mid if f > hi), max(f for a_, k, f in mid if f > hi)))
early = [(a_, k) for a_ in range(n) for k in range(kk(1751) + 1) if use[a_] and cntm[a_, k] >= W.MINM]; print('   station-stretches before 1761 with 84 months or more: %d; with a figure: %d' % (len(early), sum(1 for a_, k in early if not np.isnan(fig[a_, k]))))
a = ids.index('GMXLT015642'); rows = [(y, m, float(T[a, mi(y, m)]), v) for (y, m), v in sorted(dwd.items()) if (y, m) <= (1881, 12) and not np.isnan(T[a, mi(y, m)])]
np.savez(W.D + 'out/leipzig-months.npz', year=np.array([r[0] for r in rows]), month=np.array([r[1] for r in rows]), archive=np.array([r[2] for r in rows]), german=np.array([r[3] for r in rows])); print('   Leipzig\'s months to 1881 in both files: %d; before December 1863: %d' % (len(rows), sum(1 for r in rows if (r[0], r[1]) < (1863, 12))))
allf = fig[:, :W.OLD + 1]; np.save(W.D + 'out/oldfigs.npy', allf[~np.isnan(allf)])
# ---- after the checker's report 135: its chief figures made again ----
# m: Leipzig year by year: the middle of the archive's month less 1.25 times the German file's; the years beyond half a degree
a = ids.index('GMXLT015642'); yy = {}
for (y, m), v in dwd.items():
    if (y, m) < (1863, 12) and not np.isnan(T[a, mi(y, m)]): yy.setdefault(y, []).append(float(T[a, mi(y, m)]) - 1.25 * v)
far_ = [(y, float(np.median(d)), len(d)) for y, d in sorted(yy.items()) if abs(np.median(d)) > 0.5]; print('m. LEIPZIG YEAR BY YEAR, the middle of the archive less 1.25 times the German file: %d years with months in both before December 1863; beyond half a degree: %s; months in those years: %d; the others lie between %+.2f and %+.2f' % (len(yy), '; '.join('%d %+.2f (%d months)' % f for f in far_), sum(f[2] for f in far_), min(np.median(d) for y, d in yy.items() if abs(np.median(d)) <= 0.5), max(np.median(d) for y, d in yy.items() if abs(np.median(d)) <= 0.5)))
oddy = set(f[0] for f in far_); g = np.array([float(T[a, mi(y, m)]) for (y, m), v in sorted(dwd.items()) if (y, m) < (1863, 12) and y not in oddy and not np.isnan(T[a, mi(y, m)])]); d = np.array([v for (y, m), v in sorted(dwd.items()) if (y, m) < (1863, 12) and y not in oddy and not np.isnan(T[a, mi(y, m)])])
print('   outside those years: %d months; within 0.10 of 1.25 times the German: %d; more than 0.25 off: %d; June 1856: the German file %.2f (times 1.25: %.2f), the archive %.1f' % (len(g), int((np.abs(g - 1.25 * d) <= 0.10).sum()), int((np.abs(g - 1.25 * d) > 0.25).sum()), dwd[(1856, 6)], 1.25 * dwd[(1856, 6)], T[a, mi(1856, 6)]))
only = [(y, m) for y in range(1759, 1864) for m in range(1, 13) if not np.isnan(T[a, mi(y, m)]) and (y, m) not in dwd]; print('   months before 1864 that the archive has and the German daily file has not (25 days): %d (%s)' % (len(only), ' '.join('%d-%02d' % x for x in only)))
for lab, y0, y1 in (('1760 to 1772', 1760, 1772), ('1831 to 1862', 1831, 1862), ('1864 to 1900', 1864, 1900)):
    ys = [y for y in range(y0, y1 + 1) if not np.isnan(T[a, mi(y, 1):mi(y, 12) + 1]).any() and all((y, m) in dwd for m in range(1, 13))]
    print('   whole years that BOTH have, %s (%d years): the archive %.2f, the German file %.2f' % (lab, len(ys), np.mean([T[a, mi(y, 1):mi(y, 12) + 1].mean() for y in ys]), np.mean([np.mean([dwd[(y, m)] for m in range(1, 13)]) for y in ys])))
# n: a look that needs no partner (the checker's): the twelve calendar means of a stretch set on the same station's twelve from 1901 on; Boston
def cal(a_, y0, y1):
    v = T[a_, mi(y0, 1):mi(y1, 12) + 1].reshape(-1, 12)
    with np.errstate(all='ignore'): return np.nanmean(v, axis=0), int((~np.isnan(v)).sum())
bo_ = [i for i in range(n) if names[i].upper().startswith('BOSTON')]; print('n. BOSTON in the archive: ' + '; '.join('%s %s, first month %d' % (ids[i], names[i], W.Y0 + int(np.where(~np.isnan(T[i]))[0].min()) // 12) for i in bo_))
for i in bo_:
    ref, nr = cal(i, 1901, 2020)
    for y0, y1 in ((1743, 1750), (1751, 1760), (1761, 1780), (1781, 1800)):
        c, nc = cal(i, y0, y1)
        if nc < 40 or np.isnan(c).any(): print('   %s %d to %d: %d months' % (ids[i], y0, y1, nc)); continue
        s_, b_ = np.polyfit(ref, c, 1); print('   %s %d to %d (%d months): its twelve calendar means on its own of 1901 on: slope %.2f, at nought %+.1f; the year %+.1f against later; July %.1f (later %.1f), January %+.1f (later %+.1f)' % (ids[i], y0, y1, nc, s_, b_, c.mean() - ref.mean(), c[6], ref[6], c[0], ref[0]))
# the same look for every old stretch with 84 months at stations of real swing: how Boston's stands among them
allc = []
for a_ in range(n):
    if not use[a_]: continue
    ref, nr = cal(a_, 1901, 2020)
    if nr < 240 or np.isnan(ref).any(): continue
    for k in range(W.OLD + 1):
        if cntm[a_, k] < W.MINM: continue
        c, nc = cal(a_, W.Y0 + 10 * k, W.Y0 + 10 * k + 9)
        if np.isnan(c).any(): continue
        allc.append((float(np.polyfit(ref, c, 1)[0]), a_, k))
sl = np.array([x[0] for x in allc]); low5 = sorted(allc)[:6]; print('   the same slope for every old stretch that has it: %d stretches; within 0.92 to 1.08: %d; the lowest: %s' % (len(allc), int(((sl >= 0.92) & (sl <= 1.08)).sum()), '; '.join('%s %s %s %.2f%s' % (ids[a_], names[a_][:12], W.sname(k), s_, '' if not np.isnan(fig[a_, k]) else ' (no figure in the check)') for s_, a_, k in low5)))
# o: Sacramento year by year (the yearly look of part i), 1851 to 1885
a_ = [i for i in range(n) if names[i].upper().startswith('SACRAMENTO')][0]; rs = [(y, yearly(a_, y)) for y in range(1851, 1886)]; print('o. SACRAMENTO (%s) year by year (slope, level, partners): %s' % (ids[a_], '; '.join('%d %.2f %+.1f (%d)' % ((y,) + r) for y, r in rs if r)))
# p: Granada by ten years, and the station whose months it shares from 1951
a_ = ids.index('SPE00120098'); print('p. GRANADA by ten years (January, July): ' + '; '.join('%d: %.1f, %.1f' % (y0, np.nanmean(T[a_, mi(y0, 1):mi(y0 + 9, 12) + 1].reshape(-1, 12)[:, 0]), np.nanmean(T[a_, mi(y0, 1):mi(y0 + 9, 12) + 1].reshape(-1, 12)[:, 6])) for y0 in range(1861, 2021, 10) if (~np.isnan(T[a_, mi(y0, 1):mi(y0 + 9, 12) + 1])).sum() >= 24))
want_g = {y: T[a_, mi(y, 1):mi(y, 12) + 1].copy() for y in range(1961, 1971)}; t2 = tarfile.open(W.TAR); dat2 = [m for m in t2.getmembers() if m.name.endswith('.dat')][0]; inv2 = [m for m in t2.getmembers() if m.name.endswith('.inv')][0]; nm2 = {l[0:11]: l[38:68].strip() for l in t2.extractfile(inv2).read().decode('latin-1').split('\n') if len(l) > 38}; same = {}
for raw in t2.extractfile(dat2):
    line = raw.decode('latin-1'); y = int(line[11:15])
    if y in want_g and line[0:11] != 'SPE00120098':
        vals = np.array([int(line[19 + 8 * m:24 + 8 * m]) / 100.0 if line[19 + 8 * m:24 + 8 * m] != '-9999' else np.nan for m in range(12)]); eq = int((np.abs(vals - want_g[y]) <= 0.05).sum())
        if eq >= 10: same.setdefault(line[0:11], []).append(y)
print('   stations whose months of a year 1961 to 1970 are, ten or more of twelve, those under Granada\'s code: ' + '; '.join('%s %s (%d of the ten years)' % (i, nm2.get(i, '?'), len(v)) for i, v in sorted(same.items(), key=lambda x: -len(x[1]))[:4]))
# q: the planted four fifths in EVERY stretch of the band (the whole ten years)
band_all = [(a_, k) for a_ in range(n) for k in range(W.OLD + 1) if not np.isnan(fig[a_, k]) and lo <= fig[a_, k] <= hi]; res = []
for a_, k in band_all:
    Xa = X[a_].copy(); Xa[k] *= 0.8; res.append(station_fig(a_, Xa).get(k, np.nan))
res = np.array(res); print('q. A FOUR FIFTHS PLANTED, for the whole ten years, in every one of the %d stretches of the band: the figure then lies between %.2f and %.2f; at 0.86 or less: %d; between 0.86 and 0.92: %d; left in the band: %d' % (len(res), np.nanmin(res), np.nanmax(res), int((res <= 0.86).sum()), int(((res > 0.86) & (res < lo)).sum()), int((res >= lo).sum())))
# r: the check with NOTHING left out (values that carry a quality flag of the archive counted too): what the flags had taken out of the run
def read_all():
    t3 = tarfile.open(W.TAR); d3 = [m for m in t3.getmembers() if m.name.endswith('.dat')][0]; i3 = [m for m in t3.getmembers() if m.name.endswith('.inv')][0]; meta = {}
    for line in t3.extractfile(i3).read().decode('latin-1').split('\n'):
        if len(line) >= 38: meta[line[0:11]] = (float(line[12:20]), float(line[21:30]), float(line[31:37]), line[38:68].strip())
    rows = {}; 
    for raw in t3.extractfile(d3):
        line = raw.decode('latin-1'); y = int(line[11:15])
        if len(line) < 115 or line[15:19] != 'TAVG' or not W.Y0 <= y <= W.Y1: continue
        rows.setdefault(line[0:11], []).append((y, [int(line[19 + 8 * m:24 + 8 * m]) for m in range(12)], [line[25 + 8 * m] for m in range(12)]))
    old = []
    for i, L_ in rows.items():
        c = np.zeros(W.OLD + 1, int)
        for y, v, q in L_:
            if y <= 1880: c[(y - W.Y0) // 10] += sum(1 for x in v if x != -9999)
        if (c >= W.MINM).any() and i in meta: old.append(i)
    old.sort(); TA = np.full((len(old), W.NM), np.nan, np.float32); FL_ = np.zeros((len(old), W.NM), bool)
    for a_, i in enumerate(old):
        for y, v, q in rows[i]:
            for m in range(12):
                if v[m] != -9999: TA[a_, (y - W.Y0) * 12 + m] = v[m] / 100.0; FL_[a_, (y - W.Y0) * 12 + m] = q[m] != ' '
    return old, np.array([meta[i][:3] for i in old]), [meta[i][3] for i in old], TA, FL_
ids2, pos2, names2, T2, FL2 = read_all(); use2 = W.swing(T2) >= W.MINSWING; fig2, npart2, _ = W.audit(T2, pos2, use=use2); c2 = (~np.isnan(T2)).reshape(len(ids2), W.NS, 120).sum(2); cu = ((~np.isnan(T2)) & ~FL2).reshape(len(ids2), W.NS, 120).sum(2)
lost = [(a_, k) for a_ in range(len(ids2)) for k in range(W.OLD + 1) if c2[a_, k] >= W.MINM and cu[a_, k] < W.MINM]; f2 = [(a_, k, float(fig2[a_, k])) for a_ in range(len(ids2)) for k in range(W.OLD + 1) if not np.isnan(fig2[a_, k])]; v2 = np.array([x[2] for x in f2])
print('r. WITH NOTHING LEFT OUT: %d old stations, %d looked at; old stretches with 84 values or more of which fewer than 84 are without a flag (taken out of the run by the flags): %d, at %d stations; station-stretches before 1881 with a figure: %d; within the band %.1f in 100' % (len(ids2), int(use2.sum()), len(lost), len(set(a_ for a_, k in lost)), len(v2), 100 * ((v2 >= lo) & (v2 <= hi)).mean()))
print('   at 0.86 or less: ' + '; '.join('%s %s %s %.3f (%d partners)' % (ids2[a_], names2[a_][:16], W.sname(k), f, npart2[a_, k]) for a_, k, f in f2 if f <= 0.86) + ' | at 1.16 or more: ' + '; '.join('%s %s %s %.2f (%d partners)' % (ids2[a_], names2[a_][:16], W.sname(k), f, npart2[a_, k]) for a_, k, f in f2 if f >= 1.16))
lz2 = [a_ for a_ in range(len(ids2)) if ids2[a_] in ('GMXLT015642', 'GMM00010471')]; print('   Leipzig\'s two records, 1871 to 1880: values %s, of them without a flag %s' % (', '.join(str(int(c2[a_, kk(1871)])) for a_ in lz2), ', '.join(str(int(cu[a_, kk(1871)])) for a_ in lz2)))
uc = ids.index('BE000006447'); print('   the lowest figure of the run itself: %s %s %s: %.3f' % (ids[uc], names[uc], W.sname(kk(1801)), fig[uc, kk(1801)]))
# s: Granada's twin, with the flagged values counted
g2 = ids2.index('SPE00120098'); want_g = {y: T2[g2, mi(y, 1):mi(y, 12) + 1].copy() for y in range(1961, 1971)}; same = {}; t4 = tarfile.open(W.TAR); d4 = [m for m in t4.getmembers() if m.name.endswith('.dat')][0]
for raw in t4.extractfile(d4):
    line = raw.decode('latin-1'); y = int(line[11:15])
    if y in want_g and line[0:11] != 'SPE00120098':
        vals = np.array([int(line[19 + 8 * m:24 + 8 * m]) / 100.0 if line[19 + 8 * m:24 + 8 * m] != '-9999' else np.nan for m in range(12)]); eq = int((np.abs(vals - want_g[y]) <= 0.05).sum())
        if eq >= 10: same.setdefault(line[0:11], []).append(y)
print('s. GRANADA\'S TWIN (flagged values counted): stations whose months of a year 1961 to 1970 are, ten or more of twelve, those under Granada\'s code: ' + '; '.join('%s %s (%d of the ten years)' % (i, nm2.get(i, '?'), len(v)) for i, v in sorted(same.items(), key=lambda x: -len(x[1]))[:3]))
print('   Granada\'s January by year, the last before and the first after the change: ' + '; '.join('%d %.1f' % (y, T2[g2, mi(y, 1)]) for y in range(1940, 1960) if not np.isnan(T2[g2, mi(y, 1)])))
