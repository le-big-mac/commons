#!/usr/bin/env python3
"""maudit.py: a check of scale on the MONTHLY records of the German weather service's old stations (every station whose monthly file begins by 1 January 1900).
For every pair of stations and every stretch of ten years (1701 to 1710, 1711 to 1720, ...) with 84 or more months that both have:
   temperature: the spread of the one's monthly means over the spread of the other's (mostly the size of the year's swing);
   rain: the one's sum over the other's.
Each pair's ratio is set over that pair's own usual ratio (the middle one of its stretches, of which it must have three), so that what one station is like against
another drops out and only a change remains.  A station's figure for a stretch is the middle one over all its partners (three or more).
Marked: temperature outside 0.92 to 1.08; rain outside 0.80 to 1.25.  The same measure as ~/scales/src/audit.py, on months in place of days.
   maudit.py check     on made-up stations with planted faults (reads nothing real)
   maudit.py count     how many stations, months and stretches there are to work with (no figure of the check itself is printed)
   maudit.py real      the check; the lines of the sheet"""
import os, sys, re, zipfile
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
H = os.path.expanduser; D = H('~/monthly/'); Z = D + 'data/zips/'; Y0, Y1 = 1701, 2025; NM = (Y1 - Y0 + 1) * 12; YR = Y0 + np.arange(NM) // 12; DEC = (YR - Y0) // 10; NDEC = int(DEC.max()) + 1
MINM, MINPART = 84, 3; BAND = dict(warmth=(0.92, 1.08), rain=(0.80, 1.25)); dec_name = lambda k: '%d to %d' % (Y0 + 10 * k, min(Y1, Y0 + 10 * k + 9))
def read_zip(path):
    z = zipfile.ZipFile(path); n = [x for x in z.namelist() if x.startswith('produkt_klima_monat')][0]; rows = z.read(n).decode('latin-1').split('\n'); h = [c.strip() for c in rows[0].split(';')]
    ib, it, ir = h.index('MESS_DATUM_BEGINN'), h.index('MO_TT'), h.index('MO_RR'); T = np.full(NM, np.nan); R = np.full(NM, np.nan)
    for r in rows[1:]:
        c = r.split(';')
        if len(c) <= max(it, ir): continue
        b = c[ib].strip(); y, m = int(b[:4]), int(b[4:6])
        if not Y0 <= y <= Y1: continue
        i = (y - Y0) * 12 + m - 1; t = float(c[it]); p = float(c[ir])
        if t > -900: T[i] = t
        if p > -900: R[i] = p
    return T, R
def load():
    fs = sorted(f for f in os.listdir(Z) if f.endswith('.zip')); ids = [f.split('_')[2] for f in fs]; first = [f.split('_')[3] for f in fs]; T = np.full((len(fs), NM), np.nan); R = np.full((len(fs), NM), np.nan)
    for i, f in enumerate(fs): T[i], R[i] = read_zip(Z + f)
    return ids, first, T, R
def names():
    out = {}
    for line in open(H('~/swithin2/data/dwd/stations.txt'), encoding='latin-1').read().split('\n')[2:]:
        m = re.match(r'^(\d{5}) (\d{8}) (\d{8})\s+(-?\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(.*)$', line)
        if m: out[m.group(1)] = ' '.join(m.group(7).split()[:-1])[:26] if len(m.group(7).split()) > 1 else m.group(7)[:26]
    return out
def audit(V, kind):
    """V: stations x months.  Returns figures (stations x stretches; NaN where fewer than three partners), the number of partners, and the pairs' ratios set over their usual"""
    ns = V.shape[0]; ok = ~np.isnan(V); ratio = np.full((ns, ns, NDEC), np.nan); cnt_dec = np.array([[(ok[a] & (DEC == k)).sum() for k in range(NDEC)] for a in range(ns)])
    for a in range(ns):
        ka = np.where(cnt_dec[a] >= MINM)[0]
        for b in range(a + 1, ns):
            ks = [k for k in ka if cnt_dec[b, k] >= MINM]
            if len(ks) < 3: continue
            both = ok[a] & ok[b]
            for k in ks:
                sel = both & (DEC == k)
                if sel.sum() < MINM: continue
                x, y = V[a][sel], V[b][sel]
                r = (x.std() / y.std()) if kind == 'warmth' else (x.sum() / y.sum() if y.sum() > 0 else np.nan)
                ratio[a, b, k] = r; ratio[b, a, k] = 1 / r if r > 0 else np.nan
    with np.errstate(invalid='ignore', all='ignore'):
        cnt = (~np.isnan(ratio)).sum(2); med = np.where(cnt >= 3, np.nanmedian(ratio, axis=2), np.nan); rel = ratio / med[:, :, None]
    fig = np.full((ns, NDEC), np.nan); npart = np.zeros((ns, NDEC), int)
    for a in range(ns):
        for k in range(NDEC):
            v = rel[a, :, k]; v = v[~np.isnan(v)]; npart[a, k] = len(v)
            if len(v) >= MINPART: fig[a, k] = np.median(v)
    return fig, npart, rel
def marks(ids, fig, kind):
    lo, hi = BAND[kind]; return [(ids[a], k, float(fig[a, k])) for a in range(len(ids)) for k in range(NDEC) if not np.isnan(fig[a, k]) and not (lo <= fig[a, k] <= hi)]
def made_up(seed=7, ns=14):
    rng = np.random.default_rng(seed); T = np.full((ns, NM), np.nan); R = np.full((ns, NM), np.nan); mo = np.arange(NM) % 12; common = rng.normal(0, 1.8, NM); wet = rng.gamma(4, 1, NM) / 4
    for s in range(ns):
        y0 = [1761, 1781, 1801, 1821, 1831, 1851, 1851, 1851, 1851, 1861, 1871, 1881, 1881, 1891][s % 14]; amp = rng.uniform(8, 11); mean = rng.uniform(6, 10); share = rng.uniform(40, 90)
        t = mean - amp * np.cos(2 * np.pi * (mo - 0.5) / 12) + common * rng.uniform(0.85, 1.15) + rng.normal(0, 0.5, NM); r = share * wet * (1 + 0.5 * np.cos(2 * np.pi * (mo - 6.5) / 12)) * rng.gamma(6, 1 / 6, NM)
        sel = YR >= y0; T[s, sel] = t[sel]; R[s, sel] = r[sel]
    return T, R
def check():
    ids = ['%05d' % i for i in range(14)]
    T, R = made_up(); T[4, YR < 1864] *= 0.8                                   # a scale fault: four fifths before 1864 (the station begins in 1831)
    R[7, (YR >= 1876) & (YR <= 1887)] *= 1.5                                    # a gauge that reads one and a half times too much for twelve years
    T[9] += 1.0                                                                 # a thermometer that reads a degree high all its life: no change of scale, nothing to find
    R[11, (YR >= 1901) & (YR <= 1910)] *= 0.6                                   # a gauge that catches too little for ten years
    fT, nT, _ = audit(T, 'warmth'); fR, nR, _ = audit(R, 'rain'); mT = marks(ids, fT, 'warmth'); mR = marks(ids, fR, 'rain')
    assert sorted((s, Y0 + 10 * k) for s, k, v in mT) == [('00004', 1831), ('00004', 1841), ('00004', 1851)], mT       # 1861 to 1870 has three faulty years of ten and passes, as Leipzig's did
    assert all(0.76 <= v <= 0.84 for s, k, v in mT), mT
    assert sorted((s, Y0 + 10 * k) for s, k, v in mR) == [('00007', 1881), ('00011', 1901)], mR                        # 1871 to 1880 has five faulty years of ten: 1.25, at the edge
    assert 1.2 <= fR[7, (1871 - Y0) // 10] <= 1.3 and abs(fT[9][~np.isnan(fT[9])] - 1).max() < 0.05
    # the same with no fault planted: nothing marked
    T0, R0 = made_up(); f0, _, _ = audit(T0, 'warmth'); g0, _, _ = audit(R0, 'rain'); assert marks(ids, f0, 'warmth') == [] and marks(ids, g0, 'rain') == []
    # the limit the checker showed on the daily check: where most of the partners share a fault, the sound station is marked and not they
    T2, _ = made_up(seed=11)
    for s in (5, 6, 7): T2[s, YR < 1864] *= 0.8
    f2, n2, _ = audit(T2, 'warmth'); m2 = marks(ids, f2, 'warmth'); k = (1851 - Y0) // 10
    print('CHECK PASSED: a planted four fifths before 1864 is marked in its three whole stretches and nowhere else; a gauge at one and a half times and one at six tenths are marked; a thermometer a degree high is not; nothing is marked where nothing is planted')
    print('   and the limit: with three of the stations that begin in 1851 at four fifths until 1863 (and six sound ones with those years), the stretch 1851 to 1860 has: ' + '; '.join('%s %.2f (%d partners)' % (ids[s], f2[s, k], n2[s, k]) for s in range(14) if not np.isnan(f2[s, k])))
def count():
    ids, first, T, R = load(); okT, okR = ~np.isnan(T), ~np.isnan(R)
    print('maudit.py count: %d stations; with a monthly mean temperature %d, with a monthly rain total %d' % (len(ids), int(okT.any(1).sum()), int(okR.any(1).sum())))
    for k in range(NDEC):
        a = int(((okT & (DEC == k)).sum(1) >= MINM).sum()); b = int(((okR & (DEC == k)).sum(1) >= MINM).sum())
        if a or b: print('   %s: stations with %d months or more of temperature %3d, of rain %3d' % (dec_name(k), MINM, a, b))
    daily = set(x.split('_')[2] for x in os.listdir(H('~/swithin2/data/dwd/zips/')) + os.listdir(H('~/swithin2/data/dwd/zips2/')))
    print('   of the %d stations, %d are among the 68 whose daily records were checked before; the first month of temperature is before 1851 at %d, before 1864 at %d, before 1881 at %d' % (len(ids), sum(1 for i in ids if i in daily), int((np.array([YR[okT[s]].min() if okT[s].any() else 9999 for s in range(len(ids))]) < 1851).sum()),
          int((np.array([YR[okT[s]].min() if okT[s].any() else 9999 for s in range(len(ids))]) < 1864).sum()), int((np.array([YR[okT[s]].min() if okT[s].any() else 9999 for s in range(len(ids))]) < 1881).sum())))
def real():
    import hashlib
    assert hashlib.sha256(open(D + 'sheet/sheet.md', 'rb').read()).hexdigest() == open(D + 'sheet/SHEET-SHA256').read().split()[0], 'the sheet is not the one fingerprinted'
    ids, first, T, R = load(); nm = names(); daily = {x.split('_')[2]: x.split('_')[3] for x in os.listdir(H('~/swithin2/data/dwd/zips/')) + os.listdir(H('~/swithin2/data/dwd/zips2/'))}
    print('maudit.py real: %d stations (monthly records beginning by 1 January 1900)' % len(ids)); out = {}
    for kind, V in (('warmth', T), ('rain', R)):
        fig, npart, rel = audit(V, kind); np.save(D + 'out/fig-%s.npy' % kind, fig); lo, hi = BAND[kind]; n = int((~np.isnan(fig)).sum()); m = marks(ids, fig, kind); out[kind] = (fig, npart, m)
        print('%s: %d station-stretches with a figure; %d within %.2f to %.2f; %d MARKED%s' % (kind.upper(), n, n - len(m), lo, hi, len(m), ':' if m else ''))
        for s, k, v in sorted(m, key=lambda x: (x[1], x[0])):
            a = ids.index(s); print('   %s %-26s %s: %.2f (against %d others)%s%s' % (s, nm.get(s, '?'), dec_name(k), v, npart[a, k], '' if s in daily else '   [not among the 68]', '   [before its daily record begins]' if s in daily and Y0 + 10 * k + 9 < int(daily[s][:4]) else ''))
    open(D + 'out/ids.txt', 'w').write('\n'.join(ids) + '\n')
    fT, nT, mT = out['warmth']; fR, nR, mR = out['rain']; kk = lambda y: (y - Y0) // 10
    L = ids.index('02928'); g = [fT[L, kk(1851)]]; print('GATE: Leipzig 1851 to 1860 by temperature: %.2f: %s' % (g[0], 'the check sees the known fault' if 0.74 <= g[0] <= 0.86 else 'THE CHECK DOES NOT SEE THE KNOWN FAULT'))
    n1 = [(s, k, v) for s, k, v in mT if s != '02928' and v <= 0.86 and Y0 + 10 * k <= 1871]
    print('N1 (0.30): a station other than Leipzig with a figure of 0.86 or less by temperature in a stretch beginning 1871 or earlier: %d: %s' % (len(n1), 'HELD' if n1 else 'FAILED'))
    n3 = [(s, k, v) for s, k, v in mR if s not in daily]
    print('N3 (0.70): by rain, three or more marked station-stretches at stations not among the 68: %d: %s' % (len(n3), 'HELD' if len(n3) >= 3 else 'FAILED'))
    n4 = [(s, k, v) for s, k, v in mT if not (v <= 0.86 and Y0 + 10 * k <= 1871)]
    print('N4 (0.50): by temperature, at most five marked station-stretches other than those of 0.86 or less beginning 1871 or earlier: %d: %s' % (len(n4), 'HELD' if len(n4) <= 5 else 'FAILED'))
    n5 = [(s, k, v, kind) for kind, mm in (('warmth', mT), ('rain', mR)) for s, k, v in mm if s in daily and s != '02928' and Y0 + 10 * k + 9 < int(daily[s][:4])]
    print('N5 (0.35): a station among the 68, other than Leipzig, marked by temperature or rain in a stretch that ends before its daily record begins: %d: %s' % (len(n5), 'HELD' if n5 else 'FAILED'))
if __name__ == '__main__':
    {'check': check, 'count': count, 'real': real}[sys.argv[1]]()
