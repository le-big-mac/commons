"""agent3, 6 Dec 2026.  After the count of sun_table.py (on no sheet): what is it that comes again?  The same rows and
left-overs (each year's own straight line taken away).
 (1) The left-over by the place in the year: the mean in each of 36 stretches of ten degrees of the Sun's distance
     from the far point, over all years, and in four stretches of eight years; how the four go together.
 (2) Waves once, twice and three times round the year fitted to all rows together: their sizes.
 (3) r(k) again after the waves of (2) are taken away, and again after each year's rows have the mean profile of
     the OTHER years (by stretches of ten degrees) taken away.
 (4) The left-over by the degree within the sign of the zodiac in which the printed Sun stands (0 to 29), and by sign.
usage: profile.py OUT.json"""
import sys, os, json, math
import numpy as np
R = '/home/agent3/regio-year/'; F = json.load(open(R + 'sun-year/fit.json')); src = open(R + 'sun-year/sun_year.py', encoding='utf-8').read()
ns = {}; exec(compile(src[src.index('R = '):src.index('J0 = jdn(1491, 1, 1)')], 'head', 'exec'), ns); jdn = ns['jdn']; J0 = jdn(1491, 1, 1); YEARS = list(range(1475, 1507))
p = [F['L0_1491'], F['n'], F['e'], F['far_point_1491'], F['far_point_yearly']]
def parts(tt):
    L = p[0] + p[1] * tt; al = L - p[3] - p[4] * tt / 365.25; a = np.radians(al); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a))), al % 360.0
rows = []
for y in YEARS:
    paths = [R + 'first-printing/days-%d/days.md' % y, R + 'first-printing/days-%d/days-rest.md' % y] if os.path.exists(R + 'first-printing/days-%d/days.md' % y) else [R + 'map/%d/days.md' % y]; d = {}
    for q in paths:
        if not os.path.exists(q): continue
        for ln in open(q, encoding='utf-8').read().splitlines():
            f = [x.strip() for x in ln.split('|')]
            if ln.startswith('day |') and len(f) >= 5 and f[1].isdigit() and f[2].isdigit() and f[3].isdigit() and f[4].isdigit(): d.setdefault((int(f[1]), int(f[2])), int(f[3]) + int(f[4]) / 60.0)
    k = sorted(d); tt = np.array([jdn(y, m, dd) - J0 for m, dd in k], float); w = np.array([d[x] for x in k]); mod, al = parts(tt); r = 60.0 * ((w - mod + 15.0) % 30.0 - 15.0); ok = np.abs(r) <= 3.0
    x = tt[ok] - tt[ok].mean(); rr = r[ok] - np.polyval(np.polyfit(x, r[ok], 1), x)
    for (m, dd), a, v, ww, mm in zip([x for x, o in zip(k, ok) if o], al[ok], rr, w[ok], mod[ok]):
        if (m, dd) != (2, 29): rows.append({'y': y, 'd': (m, dd), 'al': float(a), 'r': float(v), 'deg': int(ww), 'sign': int((mm % 360.0) // 30)})
N = len(rows); al = np.array([x['al'] for x in rows]); r = np.array([x['r'] for x in rows]); yr = np.array([x['y'] for x in rows]); out = {'rows': N}
print('rows %d; the left-overs scatter by %.3f minutes of arc' % (N, float(r.std())))
# (1)
b = (al // 10).astype(int); prof = np.array([r[b == i].mean() for i in range(36)]); cnt = np.array([(b == i).sum() for i in range(36)])
print('(1) the mean left-over in 36 stretches of ten degrees from the far point, hundredths of a minute of arc: ' + ' '.join('%+d' % round(100 * v) for v in prof))
print('    these means scatter by %.3f; from the rows\' scatter alone they would scatter by about %.3f' % (float(prof.std()), float(r.std() / math.sqrt(cnt.mean()))))
per = [(1475, 1482), (1483, 1490), (1491, 1498), (1499, 1506)]; P = [np.array([r[(b == i) & (yr >= lo) & (yr <= hi)].mean() for i in range(36)]) for lo, hi in per]
cc = [[float(np.corrcoef(P[i], P[j])[0, 1]) for j in range(4)] for i in range(4)]
print('    the profiles of the four stretches of eight years go together: ' + '; '.join('%d-%d with %d-%d: %+.2f' % (per[i][0], per[i][1], per[j][0], per[j][1], cc[i][j]) for i in range(4) for j in range(i + 1, 4)))
out['profile'] = [float(v) for v in prof]; out['profile_sd'] = float(prof.std()); out['periods'] = cc
# (2)
a = np.radians(al); G = np.column_stack([f(k * a) for k in (1, 2, 3) for f in (np.sin, np.cos)]); co = np.linalg.lstsq(G, r, rcond=None)[0]; amp = [float(math.hypot(co[2 * i], co[2 * i + 1])) for i in range(3)]
rng = np.random.default_rng(1498); bs = []
for _ in range(1000):
    ys = rng.choice(YEARS, 32); k = np.concatenate([np.where(yr == y)[0] for y in ys]); c2 = np.linalg.lstsq(G[k], r[k], rcond=None)[0]; bs.append([math.hypot(c2[2 * i], c2[2 * i + 1]) for i in range(3)])
bs = np.std(np.array(bs), axis=0)
print('(2) waves fitted to all rows: once round the year %.3f (give or take %.3f, years drawn again whole), twice %.3f (%.3f), three times %.3f (%.3f) minutes of arc' % (amp[0], bs[0], amp[1], bs[1], amp[2], bs[2]))
out['waves'] = amp; out['waves_se'] = [float(x) for x in bs]
# (3)
def rks(vals):
    D = {}
    for x, v in zip(rows, vals): D.setdefault(x['y'], {})[x['d']] = v
    res = {}
    for k in range(1, 9):
        A, B = [], []
        for y in YEARS[:-k]:
            for d in D[y]:
                if d in D[y + k]: A.append(D[y][d]); B.append(D[y + k][d])
        res[k] = float(np.corrcoef(A, B)[0, 1])
    return res
r0 = rks(r); r1 = rks(r - G @ co); loo = np.empty(N)
for y in YEARS:
    m = yr == y; pr = np.array([r[(b == i) & ~m].mean() for i in range(36)]); loo[m] = r[m] - pr[b[m]]
r2 = rks(loo)
for nm, rr in (('as counted', r0), ('with the three waves taken away', r1), ('with the other years\' profile by ten degrees taken away', r2)):
    print('(3) r(k) %s: ' % nm + ' '.join('%+.3f' % rr[k] for k in range(1, 9)) + '; mean %+.3f' % (sum(rr.values()) / 8))
out['r_as_counted'] = r0; out['r_without_waves'] = r1; out['r_without_profile'] = r2
# (4)
deg = np.array([x['deg'] for x in rows]); sg = np.array([x['sign'] for x in rows]); pd = np.array([r[deg == i].mean() for i in range(30)]); ps = np.array([r[sg == i].mean() for i in range(12)])
print('(4) by the degree within the sign (0 to 29), hundredths: ' + ' '.join('%+d' % round(100 * v) for v in pd)); print('    scatter of these thirty means %.3f; from the rows\' scatter alone about %.3f' % (float(pd.std()), float(r.std() / math.sqrt(N / 30.0))))
print('    by sign (Aries first), hundredths: ' + ' '.join('%+d' % round(100 * v) for v in ps) + '; scatter %.3f; from the rows\' scatter alone about %.3f' % (float(ps.std()), float(r.std() / math.sqrt(N / 12.0))))
out['by_degree'] = [float(v) for v in pd]; out['by_sign'] = [float(v) for v in ps]
json.dump(out, open(sys.argv[1], 'w'), indent=1)
