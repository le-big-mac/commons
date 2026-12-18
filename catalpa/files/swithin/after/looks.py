#!/usr/bin/env python3
"""looks.py (after the sealed run and the checker's report 125; not sealed; every figure here is a LOOK made knowing the run): the
checker's new figures made again with my own program.
 1. To the letter, both ways: the years with the most and the fewest rain days in the forty after a rainy 15 July, and after a dry one;
    the longest dry run of the record.
 2. Day by day: over summer's start days, how much likelier a rain day is on the k-th day after a rain day than after a dry one (within
    the stretches), k = 1 to 40, with the years drawn again (400 draws); first tried on a made-up record whose days are tied by 0.3
    (the truth there is 0.3 to the power k).
 3. Summer's mean of D: the share of the forty days' figure that lies in days 1 to 10; days 11 to 40 in each stretch alone; the lower
    mark with 20,000 draws; the same figure as a spread of the summers' own chance of a rain day.
 4. How finely the gauge was read: the least amount above nought, by spans of years.
Writes after/out/looks.out."""
import os, sys, math, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, os.path.expanduser('~/swithin/src')); import sw
out = []; P = out.append
def rainflag(R, thr=0.2): return np.where(np.isnan(R['rain']), np.nan, (R['rain'] >= thr - 1e-9).astype(float))
def profile(flag, months=(6, 7, 8), draws=400, seed=11):
    """for each lag k: the mean over the start days of the months of [chance of a rain day k days after a rain day less after a dry one], within the stretches"""
    ys = np.arange(sw.Y0, sw.Y1 + 1); S = sw.stretch(ys); ks = [b for b, (m, d) in enumerate(sw.DAYS) if m in months]
    X = np.full((len(ys), 365), np.nan); F = np.full((len(ys), 365, sw.L), np.nan)
    for a, y in enumerate(ys):
        for b in ks:
            m, d = sw.DAYS[b]; i = sw.idx(int(y), m, d)
            if i + sw.L >= sw.ND: continue
            w = flag[i:i + sw.L + 1]
            if np.any(np.isnan(w)): continue
            X[a, b] = w[0]; F[a, b, :] = w[1:]
    def prof(wy):
        return np.array([np.nanmean(sw.D_days(X, F[:, :, k], S, wy)[ks]) for k in range(sw.L)])
    base = prof(None); rng = np.random.default_rng(seed); dr = np.array([prof(sw.draw_years(rng, S)) for _ in range(draws)])
    return base, dr
R = sw.load(); flag = rainflag(R)
# ---- 1. to the letter, both ways
ys, X, B = sw.table(flag, 7, 15); N = B.sum(1)
P('1. TO THE LETTER, both ways (15 July; rain days among the forty that follow):')
for nm, sel in (('after a RAINY 15 July', X), ('after a DRY 15 July', ~X)):
    o = np.argsort(N[sel]); yy = ys[sel][o]; nn = N[sel][o]
    P('   %s (%d years): the fewest %s; the most %s' % (nm, int(sel.sum()), ', '.join('%d (%d)' % (nn[i], yy[i]) for i in range(3)), ', '.join('%d (%d)' % (nn[-1 - i], yy[-1 - i]) for i in range(3))))
i76 = sw.idx(1976, 7, 15); P('   1976: 15 July %.1f mm; rain days in the forty after: %d (%s)' % (R['rain'][i76], int(np.nansum(flag[i76 + 1:i76 + 41])), ', '.join('%s %.1f mm' % ((dt.date(1976, 7, 15) + dt.timedelta(days=k)).strftime('%-d %B'), R['rain'][i76 + k]) for k in range(1, 41) if flag[i76 + k] > 0.5)))
best = (0, None); k = 0; start = None
for i in range(sw.ND):
    if flag[i] == 0:
        if k == 0: start = i
        k += 1
        if k > best[0]: best = (k, start)
    else: k = 0
P('   the longest run of days without a rain day in the whole record: %d days from %s' % (best[0], dt.date.fromordinal(sw.D0 + best[1]).strftime('%-d %B %Y')))
# ---- 2. day by day (first on a made-up record)
mu = sw.made_up(np.random.default_rng(5), tie=0.3); b0, d0 = profile(rainflag(mu), draws=40)
P('2. DAY BY DAY. First on a made-up record with days tied by 0.3 (the truth: 0.300, 0.090, 0.027, 0.008, then nought): ' + ' '.join('%+.3f' % v for v in b0[:6]) + ' ... days 11 to 40 together %+.3f' % b0[10:].sum())
base, dr = profile(flag); q = np.percentile(dr, [2.5, 97.5], axis=0); half = (np.percentile(dr, 84, axis=0) - np.percentile(dr, 16, axis=0)) / 2
P('   the record, summer\'s start days: how much likelier a rain day is k days after a rain day than after a dry one (give or take about %.3f each):' % half[:15].mean())
P('   days 1 to 15: ' + ' '.join('%+.3f' % v for v in base[:15]))
P('   the first day whose lower mark (the draws\' 2.5 in 100) is not above nought: day %d' % (1 + int(np.argmax(q[0] <= 0))))
P('   sums: days 1 to 5 %+.3f; days 6 to 10 %+.3f; days 11 to 15 %+.3f; days 16 to 20 %+.3f; days 21 to 30 %+.3f; days 31 to 40 %+.3f; days above nought among the forty: %d' % (base[:5].sum(), base[5:10].sum(), base[10:15].sum(), base[15:20].sum(), base[20:30].sum(), base[30:].sum(), int(np.sum(base > 0))))
# ---- 3. summer's mean of D
ysa, Xa, Na, N2a = sw.all_days(flag); S = sw.stretch(ysa); ks = [b for b, (m, d) in enumerate(sw.DAYS) if m in (6, 7, 8)]
whole = np.nanmean(sw.D_days(Xa, Na, S)[ks]); late = np.nanmean(sw.D_days(Xa, N2a, S)[ks])
P('3. SUMMER\'S MEAN OF D: the forty days %+.3f; days 11 to 40 %+.3f; so days 1 to 10 hold %+.3f, %.2f of the whole' % (whole, late, whole - late, (whole - late) / whole))
per = []
for s in range(sw.NS):
    k = S == s; Ss = np.zeros(int(k.sum()), int); num = []
    # one stretch alone: D within it
    ok = ~np.isnan(Xa[k]); x = np.where(ok, Xa[k], 0.0); n = np.where(ok, N2a[k], 0.0); s1 = (ok * x).sum(0); s0 = (ok * (1 - x)).sum(0)
    with np.errstate(invalid='ignore', divide='ignore'): d = (ok * x * n).sum(0) / s1 - (ok * (1 - x) * n).sum(0) / s0
    per.append(np.nanmean(d[ks]))
P('   days 11 to 40 in each stretch alone (1853, 1882, 1911, 1940, 1969, 1998): ' + ' '.join('%+.2f' % v for v in per))
rng = np.random.default_rng(2026); dl = np.array([np.nanmean(sw.D_days(Xa, N2a, S, sw.draw_years(rng, S))[ks]) for _ in range(20000)]); ql = np.percentile(dl, [2.5, 97.5])
P('   with 20,000 draws of the years: the middle 95 in 100 from %+.3f to %+.3f; the spread of the draws %.3f, so the figure stands %.2f of them from nought; the share of the draws at or below nought %.4f' % (ql[0], ql[1], dl.std(), late / dl.std(), float(np.mean(dl <= 0))))
p = float(np.nanmean(flag[[i for i in range(sw.ND) if dt.date.fromordinal(sw.D0 + i).month in (6, 7, 8)]]))
sp = lambda D: math.sqrt(max(D, 0) * p * (1 - p) / 30.0)
P('   as a lean of whole summers: the chance of a rain day on a summer day is %.3f; a figure of %+.3f is what summers whose own chance differs by a spread of %.3f would give (%.1f rain days in July and August together); the upper mark %+.3f: a spread of %.3f (%.1f days)' % (p, late, sp(late), 62 * sp(late), ql[1], sp(ql[1]), 62 * sp(ql[1])))
# ---- 4. the gauge's reading
P('4. THE LEAST AMOUNT ABOVE NOUGHT, and the share of days at 0.1 mm, by spans:')
for a, b in ((1853, 1861), (1862, 1880), (1881, 1930), (1931, 1970), (1971, 2025)):
    seg = R['rain'][sw.idx(a, 1, 1):sw.idx(b, 12, 31) + 1]; pos = seg[seg > 0]
    P('   %d to %d: the least %.1f mm; days at 0.1 mm: %.3f of all days; rain days (0.2 mm or more): %.3f' % (a, b, pos.min(), float(np.mean(np.abs(seg - 0.1) < 1e-9)), float(np.mean(seg >= 0.2 - 1e-9))))
os.makedirs(sw.HH + 'after/out', exist_ok=True); open(sw.HH + 'after/out/looks.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
