#!/usr/bin/env python3
"""mlooks.py (after the run of maudit.py real; 17 December 2026): the marks looked at pair by pair and year by year, and what the check could not judge.
   a. the early temperature marks (stretches with three or four partners): every pair's ratio over its usual, and each station's own swing against its years 1881 to 1940;
   b. Leipzig 1851 to 1860 pair by pair, and the LEVEL: a station's mean less its partners' means, against the same in its later years (a Réaumur fault lowers the level too);
   c. the level of every station-stretch before 1881: which stand a degree or more from their later selves against the same partners;
   d. the rain marks year by year (the station's yearly sum over each partner's, each pair over its usual; the middle one);
   e. how near the band the unmarked come before 1881; and how many stretches with enough months have no figure."""
import os, sys, zipfile
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True; H = os.path.expanduser; sys.path.insert(0, H('~/monthly/src'))
import numpy as np, maudit as M
ids, first, T, R = M.load(); nm = M.names(); okT, okR = ~np.isnan(T), ~np.isnan(R); kk = lambda y: (y - M.Y0) // 10; name = lambda s: nm.get(s, '?').split(' (')[0][:22]
fT, nT, relT = M.audit(T, 'warmth'); fR, nR, relR = M.audit(R, 'rain')
print('mlooks.py')
def own_swing(a, y0, y1):
    v = []
    for y in range(y0, y1 + 1):
        s = okT[a] & (M.YR == y)
        if s.sum() == 12: v.append(T[a][s].max() - T[a][s].min())
    return (float(np.mean(v)), len(v)) if v else (float('nan'), 0)
print('a. THE EARLY TEMPERATURE MARKS, pair by pair (the pair\'s ratio over its usual), and each station\'s yearly swing (warmest month less coldest) in the stretch over the same in its years 1881 to 1940')
for y in (1791, 1811, 1821, 1831, 1841):
    k = kk(y); st = [a for a in range(len(ids)) if (~np.isnan(relT[a, :, k])).any()]
    print('   %s: %d stations with a pair' % (M.dec_name(k), len(st)))
    for a in st:
        prs = ['%s %.2f' % (name(ids[b]), relT[a, b, k]) for b in st if b != a and not np.isnan(relT[a, b, k])]; s1, n1 = own_swing(a, y, y + 9); s2, n2 = own_swing(a, 1881, 1940)
        print('      %s %-22s figure %s; own swing %s; pairs: %s' % (ids[a], name(ids[a]), '%.2f' % fT[a, k] if not np.isnan(fT[a, k]) else ' ...', '%.2f (%d and %d years)' % (s1 / s2, n1, n2) if n1 and n2 else '...', '; '.join(prs)))
# b, c: the level
def level(a, k):
    """the station's mean less each partner's on the months both have in stretch k, less the same over the years 1881 to 1940; the middle one over the partners"""
    out = []
    for b in range(len(ids)):
        if b == a: continue
        s1 = okT[a] & okT[b] & (M.DEC == k); s2 = okT[a] & okT[b] & (M.YR >= 1881) & (M.YR <= 1940)
        if s1.sum() >= M.MINM and s2.sum() >= 240: out.append(float((T[a][s1] - T[b][s1]).mean() - (T[a][s2] - T[b][s2]).mean()))
    return (float(np.median(out)), len(out)) if len(out) >= 3 else (float('nan'), len(out))
L = ids.index('02928'); k = kk(1851); v = relT[L, :, k]; v = v[~np.isnan(v)]; lv, n = level(L, k)
print('b. LEIPZIG 1851 TO 1860: the pairs\' ratios over their usual: %d partners, between %.2f and %.2f, the middle one %.2f; its level against its partners, less the same in 1881 to 1940: %+.2f degrees (%d partners)' % (len(v), v.min(), v.max(), np.median(v), lv, n))
k = kk(1861); v = relT[L, :, k]; v = v[~np.isnan(v)]; lv, n = level(L, k); print('   Leipzig 1861 to 1870 (35 months of the fault in it): figure %.2f; level %+.2f (%d partners)' % (fT[L, k], lv, n))
print('c. THE LEVEL OF EVERY STATION-STRETCH BEGINNING 1871 OR EARLIER (mean against partners, less the same in 1881 to 1940; three partners or more): those a degree or more off')
allv = []
for a in range(len(ids)):
    for k in range(kk(1701), kk(1871) + 1):
        if (okT[a] & (M.DEC == k)).sum() < M.MINM: continue
        lv, n = level(a, k)
        if np.isnan(lv): continue
        allv.append(lv)
        if abs(lv) >= 1.0: print('   %s %-22s %s: %+.2f (%d partners); figure by the swing %s' % (ids[a], name(ids[a]), M.dec_name(k), lv, n, '%.2f' % fT[a, k] if not np.isnan(fT[a, k]) else '...'))
allv = np.array(allv); print('   %d station-stretches with a level; within half a degree %d; within a degree %d; the largest either way %+.2f and %+.2f' % (len(allv), int((np.abs(allv) <= 0.5).sum()), int((np.abs(allv) < 1.0).sum()), allv.min(), allv.max()))
# d: rain year by year
def yearly_rain(a, y0, y1):
    out = []
    for y in range(y0, y1 + 1):
        v = []
        for b in range(len(ids)):
            if b == a: continue
            s = okR[a] & okR[b] & (M.YR == y)
            if s.sum() < 12: continue
            ks = [q for q in range(M.NDEC) if not np.isnan(relR[a, b, q])]
            if len(ks) < 3: continue
            # the pair's usual ratio: the middle one of its stretches' ratios (made again here from the sums)
            us = []
            for q in ks:
                sq = okR[a] & okR[b] & (M.DEC == q); us.append(R[a][sq].sum() / R[b][sq].sum())
            if R[b][s].sum() > 0: v.append((R[a][s].sum() / R[b][s].sum()) / np.median(us))
        if len(v) >= 3: out.append('%d %.2f' % (y, np.median(v)))
        else: out.append('%d ...' % y)
    return out
print('d. THE RAIN MARKS YEAR BY YEAR (the station\'s yearly sum over each partner\'s, each pair over its usual; the middle one over the partners)')
for sid, y0, y1 in (('01490', 1866, 1900), ('02522', 1866, 1895), ('05498', 1866, 1895), ('00619', 1925, 1945), ('05467', 1895, 1965)):
    a = ids.index(sid); yr = yearly_rain(a, y0, y1); print('   %s %s: ' % (sid, name(sid)) + '; '.join(yr))
# e
near = [(ids[a], k, fT[a, k]) for a in range(len(ids)) for k in range(kk(1871) + 1) if not np.isnan(fT[a, k]) and (0.86 < fT[a, k] < 0.95 or 1.05 < fT[a, k] < 1.16) and ids[a] != '02928']
early = [fT[a, k] for a in range(len(ids)) for k in range(kk(1871) + 1) if not np.isnan(fT[a, k]) and ids[a] != '02928']
print('e. BEFORE 1881, by temperature, Leipzig apart: %d station-stretches with a figure, between %.2f and %.2f; within 0.95 to 1.05: %d; the others: %s' % (len(early), min(early), max(early), sum(1 for v in early if 0.95 <= v <= 1.05), '; '.join('%s %s %.2f' % (name(s), M.dec_name(k), v) for s, k, v in sorted(near, key=lambda x: x[1]))))
nof = [(ids[a], k) for a in range(len(ids)) for k in range(kk(1871) + 1) if (okT[a] & (M.DEC == k)).sum() >= M.MINM and np.isnan(fT[a, k])]
print('   stretches beginning 1871 or earlier with 84 months or more of temperature and NO figure: %d: %s' % (len(nof), '; '.join('%s %s' % (name(s), M.dec_name(k)) for s, k in sorted(nof, key=lambda x: (x[1], x[0])))))
z = zipfile.ZipFile(M.Z + [f for f in os.listdir(M.Z) if '_01490_' in f][0]); print('f. WHAT A MONTHLY ZIP HOLDS (Friedrichshafen\'s): ' + ', '.join(n for n in z.namelist()))
# g: the stretches with enough months and no figure: each station's own yearly swing over the same in its years 1881 to 1940
print('g. THE STRETCHES WITHOUT A FIGURE: the yearly swing (warmest month less coldest) in the stretch over the same in the station\'s years 1881 to 1940; and the mean of the year less the same')
for s, k in sorted(nof, key=lambda x: (x[1], x[0])):
    a = ids.index(s); s1, n1 = own_swing(a, M.Y0 + 10 * k, M.Y0 + 10 * k + 9); s2, n2 = own_swing(a, 1881, 1940)
    def ymean(y0, y1):
        v = [T[a][okT[a] & (M.YR == y)].mean() for y in range(y0, y1 + 1) if (okT[a] & (M.YR == y)).sum() == 12]; return float(np.mean(v)) if v else float('nan')
    print('   %s %-22s %s: swing %.2f (%d and %d whole years); mean of the year %+.2f against its 1881 to 1940' % (s, name(s), M.dec_name(k), s1 / s2 if n1 and n2 else float('nan'), n1, n2, ymean(M.Y0 + 10 * k, M.Y0 + 10 * k + 9) - ymean(1881, 1940)))
# h: the new rain marks against their nearest neighbours one by one, by blocks of years
import math, re
st = {}
for line in open(H('~/swithin2/data/dwd/stations.txt'), encoding='latin-1').read().split('\n')[2:]:
    m = re.match(r'^(\d{5}) (\d{8}) (\d{8})\s+(-?\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(.*)$', line)
    if m: st[m.group(1)] = (float(m.group(5)), float(m.group(6)))
km = lambda a, b: math.hypot((st[a][0] - st[b][0]) * 111.2, (st[a][1] - st[b][1]) * 111.2 * math.cos(math.radians((st[a][0] + st[b][0]) / 2)))
print('h. THE NEW RAIN MARKS AGAINST THEIR NEAREST NEIGHBOURS ONE BY ONE: the station\'s sum over the neighbour\'s on the months both have, by blocks of years (%d of the %d stations have a place in the list)' % (sum(1 for i in ids if i in st), len(ids)))
for sid, blocks in (('01490', ((1866, 1875), (1876, 1887), (1888, 1892), (1893, 1910))), ('00619', ((1915, 1929), (1930, 1936), (1937, 1939), (1946, 1960))), ('05467', ((1895, 1909), (1928, 1942), (1948, 1960), (1965, 1990)))):
    a = ids.index(sid); nb = sorted((km(sid, i), i) for i in ids if i != sid and i in st and i not in ('02522', '05498') and (okR[ids.index(i)] & okR[a] & (M.YR >= blocks[0][0]) & (M.YR <= blocks[1][1])).sum() >= 150)[:6]
    print('   %s %s, blocks %s' % (sid, name(sid), '; '.join('%d to %d' % b for b in blocks)))
    for dkm, i in nb:
        b = ids.index(i); row = []
        for y0, y1 in blocks:
            s = okR[a] & okR[b] & (M.YR >= y0) & (M.YR <= y1); row.append('%.2f (%d)' % (R[a][s].sum() / R[b][s].sum(), s.sum()) if s.sum() >= 36 else '...')
        last = [float(x.split()[0]) for x in row if x != '...'][-1]; print('      %s %-24s %3.0f km: %s; each over the last block: %s' % (i, name(i), dkm, '; '.join(row), '; '.join('%.2f' % (float(x.split()[0]) / last) if x != '...' else '...' for x in row[:-1])))
# i: Berlin's earliest years, which no partner reaches: July and January by blocks
a = ids.index('00403'); print('i. BERLIN\'S EARLIEST YEARS (no partner): whole years, the mean of July, of January and of the year, by blocks')
for y0, y1 in ((1719, 1730), (1731, 1740), (1741, 1750), (1756, 1770), (1771, 1800), (1801, 1850), (1881, 1940)):
    ys = [y for y in range(y0, y1 + 1) if (okT[a] & (M.YR == y)).sum() == 12]
    if not ys: print('   %d to %d: no whole year' % (y0, y1)); continue
    jul = np.mean([T[a][(M.YR == y)][6] for y in ys]); jan = np.mean([T[a][(M.YR == y)][0] for y in ys]); yr = np.mean([T[a][(M.YR == y)].mean() for y in ys])
    print('   %d to %d (%d whole years): July %.1f, January %+.1f, July less January %.1f, the year %.2f' % (y0, y1, len(ys), jul, jan, jul - jan, yr))
print('   the first month with a value: %d; whole years before 1756: %d' % (int(M.YR[okT[a]].min()), sum(1 for y in range(1701, 1756) if (okT[a] & (M.YR == y)).sum() == 12)))
# j: Oldenburg's monthly rain, which begins before its daily record
a = ids.index('03790'); print('j. OLDENBURG\'S MONTHLY RAIN: the first month %d-%02d; figures by stretch: %s' % (int(M.YR[okR[a]].min()), int(np.where(okR[a])[0].min() % 12 + 1), '; '.join('%s %.2f' % (M.dec_name(k), fR[a, k]) for k in range(kk(1871), kk(1921)) if not np.isnan(fR[a, k]))))
print('   year by year: ' + '; '.join(yearly_rain(a, 1873, 1906)))
# k: Friedrichshafen year by year against its three nearest neighbours with the years (the sums of the year, the one over the other, each over the same in 1893 to 1910)
a = ids.index('01490'); print('k. FRIEDRICHSHAFEN YEAR BY YEAR against three neighbours (the year\'s sum over the neighbour\'s, over the same ratio in 1893 to 1910)')
for i in ('02949', '04927', '02095'):
    b = ids.index(i); s0 = okR[a] & okR[b] & (M.YR >= 1893) & (M.YR <= 1910); base = R[a][s0].sum() / R[b][s0].sum(); row = []
    for y in range(1866, 1896):
        s = okR[a] & okR[b] & (M.YR == y); row.append('%d %.2f' % (y, (R[a][s].sum() / R[b][s].sum()) / base) if s.sum() == 12 else '%d ...' % y)
    print('   over %s: %s' % (name(i), '; '.join(row)))
# l (after the checker's report 134): Oldenburg's months of 1892 to 1895 in the monthly file, and its rain against its partners by blocks of months (not whole years:
#   the yearly look above wants twelve months and so showed nothing for 1892 to 1894, of which I wrongly made "no months")
a = ids.index('03790'); print('l. OLDENBURG, months with rain in the monthly file: ' + '; '.join('%d: %d' % (y, int((okR[a] & (M.YR == y)).sum())) for y in range(1890, 1898)))
mi = lambda y, m: (y - M.Y0) * 12 + m - 1
def block(a, i0, i1, near=None):
    v = []; sel = np.zeros(M.NM, bool); sel[i0:i1 + 1] = True
    for b in range(len(ids)):
        if b == a: continue
        if near is not None and (ids[a] not in st or ids[b] not in st or km(ids[a], ids[b]) > near): continue
        s = okR[a] & okR[b] & sel
        if s.sum() < max(6, int(0.8 * (okR[a] & sel).sum())): continue
        ks = [q for q in range(M.NDEC) if not np.isnan(relR[a, b, q])]
        if len(ks) < 3: continue
        us = [R[a][okR[a] & okR[b] & (M.DEC == q)].sum() / R[b][okR[a] & okR[b] & (M.DEC == q)].sum() for q in ks]
        if R[b][s].sum() > 0: v.append((R[a][s].sum() / R[b][s].sum()) / np.median(us))
    return (float(np.median(v)), len(v), int((okR[a] & sel).sum()))
print('   its rain against its partners by blocks (the sum over each partner\'s on the months both have, each pair over its usual; the middle one):')
for lab, i0, i1 in (('1873 to 1889', mi(1873, 1), mi(1889, 12)), ('1890 to 1891', mi(1890, 1), mi(1891, 12)), ('January 1892 to March 1894', mi(1892, 1), mi(1894, 3)), ('April 1894 to October 1895', mi(1894, 4), mi(1895, 10)),
                    ('November 1895 to December 1896', mi(1895, 11), mi(1896, 12)), ('1897 to 1899', mi(1897, 1), mi(1899, 12)), ('1900 to 1902', mi(1900, 1), mi(1902, 12)), ('1903 to 1906', mi(1903, 1), mi(1906, 12))):
    f, n, mths = block(a, i0, i1); print('      %-32s %3d months: %.2f (%d partners)' % (lab, mths, f, n))
a = ids.index('00619'); print('   Borkum the same way: ' + '; '.join('%s %.2f' % (lab, block(a, i0, i1)[0]) for lab, i0, i1 in (('1915 to 1920', mi(1915, 1), mi(1920, 12)), ('1921 to 1922', mi(1921, 1), mi(1922, 12)), ('1923 to 1924', mi(1923, 1), mi(1924, 12)), ('1925 to July 1929', mi(1925, 1), mi(1929, 7)), ('1930 to 1932', mi(1930, 1), mi(1932, 12)), ('1933 to 1936', mi(1933, 1), mi(1936, 12)), ('1937 to July 1939', mi(1937, 1), mi(1939, 7)))))
a = ids.index('01490'); print('   Friedrichshafen the same way: ' + '; '.join('%s %.2f' % (lab, block(a, i0, i1)[0]) for lab, i0, i1 in (('1866 to August 1873', mi(1866, 1), mi(1873, 8)), ('September 1873 to 1875', mi(1873, 9), mi(1875, 12)), ('1876', mi(1876, 1), mi(1876, 12)), ('1877 to 1879', mi(1877, 1), mi(1879, 12)), ('1880 to 1887', mi(1880, 1), mi(1887, 12)), ('1888 to 1892', mi(1888, 1), mi(1892, 12)), ('1893 to 1900', mi(1893, 1), mi(1900, 12)))))
ed = sorted((abs(fR[s, kk(1881)] - 1.25), ids[s], fR[s, kk(1881)]) for s in range(len(ids)) if not np.isnan(fR[s, kk(1881)]) and 1.15 <= fR[s, kk(1881)] <= 1.30)
print('   rain figures of 1881 to 1890 between 1.15 and 1.30: ' + '; '.join('%s %.3f' % (name(i), v) for d, i, v in sorted(ed, key=lambda x: -x[2])))
# the same blocks against the partners within 200 km only: over a block of a year or two the far partners' own weather tells, and the near ones are the better yardstick
a = ids.index('03790'); print('   OLDENBURG, the same blocks against the partners within 200 km only:')
for lab, i0, i1 in (('1873 to 1889', mi(1873, 1), mi(1889, 12)), ('1890 to 1891', mi(1890, 1), mi(1891, 12)), ('January 1892 to March 1894', mi(1892, 1), mi(1894, 3)), ('April 1894 to October 1895', mi(1894, 4), mi(1895, 10)),
                    ('November 1895 to December 1896', mi(1895, 11), mi(1896, 12)), ('1897 to 1899', mi(1897, 1), mi(1899, 12)), ('1900 to 1902', mi(1900, 1), mi(1902, 12)), ('1903 to 1906', mi(1903, 1), mi(1906, 12))):
    f, n, mths = block(a, i0, i1, near=200); print('      %-32s %3d months: %.2f (%d partners)' % (lab, mths, f, n))
a = ids.index('00619'); print('   Borkum against the partners within 200 km: ' + '; '.join('%s %.2f (%d)' % ((lab,) + block(a, i0, i1, near=200)[:2]) for lab, i0, i1 in (('1915 to 1920', mi(1915, 1), mi(1920, 12)), ('1921 to 1922', mi(1921, 1), mi(1922, 12)), ('1923 to 1924', mi(1923, 1), mi(1924, 12)), ('1925 to July 1929', mi(1925, 1), mi(1929, 7)), ('1930 to 1932', mi(1930, 1), mi(1932, 12)), ('1933 to 1936', mi(1933, 1), mi(1936, 12)), ('1937 to July 1939', mi(1937, 1), mi(1939, 7)))))
a = ids.index('01490'); print('   Friedrichshafen against the partners within 300 km: ' + '; '.join('%s %.2f (%d)' % ((lab,) + block(a, i0, i1, near=300)[:2]) for lab, i0, i1 in (('1866 to August 1873', mi(1866, 1), mi(1873, 8)), ('September 1873 to 1875', mi(1873, 9), mi(1875, 12)), ('1876', mi(1876, 1), mi(1876, 12)), ('1877 to 1879', mi(1877, 1), mi(1879, 12)), ('1880 to 1887', mi(1880, 1), mi(1887, 12)), ('1888 to 1892', mi(1888, 1), mi(1892, 12)), ('1893 to 1900', mi(1893, 1), mi(1900, 12)))))
# the Wendelstein: 1928 to 1942 over 1895 to 1909, neighbour by neighbour (the two first blocks of part h, the one over the other)
a = ids.index('05467'); nbw = sorted((km('05467', i), i) for i in ids if i != '05467' and i in st and (okR[ids.index(i)] & okR[a] & (M.YR >= 1895) & (M.YR <= 1942)).sum() >= 150)[:6]; ww = []
for dkm, i in nbw:
    b = ids.index(i); s1 = okR[a] & okR[b] & (M.YR >= 1895) & (M.YR <= 1909); s2 = okR[a] & okR[b] & (M.YR >= 1928) & (M.YR <= 1942); ww.append((R[a][s2].sum() / R[b][s2].sum()) / (R[a][s1].sum() / R[b][s1].sum()))
print('   the Wendelstein, 1928 to 1942 over 1895 to 1909, against its six nearest neighbours one by one: ' + '; '.join('%.2f' % v for v in ww) + '; between %.2f and %.2f, the middle %.2f' % (min(ww), max(ww), float(np.median(ww))))
