#!/usr/bin/env python3
"""After-looks, fifth part: the checker's figures of report 96 made again by my own program before I use them.
usage: looks5.py > after/out/looks5.out"""
import os, sys, math, io, contextlib
sys.path.insert(0, os.path.expanduser('~/bradley/src')); sys.path.insert(0, os.path.expanduser('~/bradley/after'))
import bradley as B
with contextlib.redirect_stdout(io.StringIO()): import looks2 as L2
stars = B.stars; D = B.load(); rms = B.rms; H = os.path.expanduser('~/bradley/')
print('AFTER-LOOKS, fifth part (not forecasts)')
# 1. Busch's table of p. 24: my typing against the checker's, his formula, the weighted mean, the scatter, near and far from the zenith
mine = [l.rstrip('\n').split('\t') for l in open(H + 'after/busch24.tsv') if not l.startswith('#')]
theirs = [l.rstrip('\n').split('\t') for l in open(os.path.expanduser('~/night/check/s249/work/busch24.tsv')) if not l.startswith('#')]
same = len(mine) == len(theirs) and all(abs(float(a[2]) - float(b[1])) < 1e-9 and abs(float(a[3]) - float(b[2])) < 1e-9 and abs(float(a[4]) - float(b[3])) < 1e-9 for a, b in zip(mine, theirs))
print('1. BUSCH, p. 24: %d stars; my typing and the checker\'s agree in every figure: %s' % (len(mine), same))
rows = []
for name, con, kap, K, me in mine:
    K = float(K); me = float(me); kap = float(kap)
    st = [x for x in B.S if x['hr'] == 2123][0] if (name, con) == ('35', 'Cam') else None
    if st is None:
        f = stars.find(B.S, name, con)
        if len(f) > 1: f = [min(f, key=lambda x: x['v'])]          # a double star's two lines, or a letter shared by two stars: the brighter
        assert len(f) == 1, (name, con, [(x['hr'], x['v']) for x in f]); st = f[0]
    zd = stars.apparent(st, stars.jd_of(1737, 7, 1), parts=True)['mean_dec'] / B.AS / 3600.0 - B.LAT
    rows.append((name, con, kap, K, me, zd, 20.255 * (1 + kap)))
bad = [(r[0], r[1], r[3], round(r[6], 4)) for r in rows if abs(r[6] - r[3]) > 0.0006]
print('   his own formula (20.255 times one plus kappa) against the printed constant: rows that differ by more than 0.0005: %s' % bad)
def wmean(rs):
    w = [1 / r[4] ** 2 for r in rs]; m = sum(wi * r[3] for wi, r in zip(w, rs)) / sum(w); chi = sum(wi * (r[3] - m) ** 2 for wi, r in zip(w, rs))
    return m, 1 / math.sqrt(sum(w)), chi
m, se, chi = wmean(rows); print('   weighted mean of the twenty %.3f +- %.3f by his mean errors; chi-square %.1f on %d: the mean errors are too small by a factor %.2f, which makes the range %.3f' % (m, se, chi, len(rows) - 1, math.sqrt(chi / (len(rows) - 1)), se * math.sqrt(chi / (len(rows) - 1))))
near = [r for r in rows if abs(r[5]) < 1.5]; far = [r for r in rows if abs(r[5]) >= 1.5]
pm = lambda rs: (sum(r[3] for r in rs) / len(rs), math.sqrt(sum((r[3] - sum(q[3] for q in rs) / len(rs)) ** 2 for r in rs) / (len(rs) - 1) / len(rs)))
print('   within a degree and a half of the zenith (%d: %s): weighted %.2f +- %.2f, plain mean %.2f +- %.2f' % ((len(near), ', '.join(r[0] + ' ' + r[1] for r in near)) + wmean(near)[:2] + pm(near)))
print('   farther off (%d): weighted %.2f +- %.2f, plain mean %.2f +- %.2f' % ((len(far),) + wmean(far)[:2] + pm(far)))
for r in sorted(rows, key=lambda r: abs(r[5])): print('      %-8s %s  zenith distance %+5.2f  constant %.2f +- %.2f' % (r[0], r[1], r[5], r[3], r[4]))
g = [r for r in rows if (r[0], r[1]) == ('gamma', 'Dra')][0]; b = [r for r in rows if (r[0], r[1]) == ('beta', 'Dra')][0]
print('   gamma and beta Draconis: %.2f +- %.2f and %.2f +- %.2f: apart by %.2f, %.1f of their joint error; today\'s 20.4955 is %.1f of gamma\'s mean errors above it'
      % (g[3], g[4], b[3], b[4], b[3] - g[3], (b[3] - g[3]) / math.hypot(g[4], b[4]), (20.4955 - g[3]) / g[4]))
print('   his final figure 20.2116 +- 0.0383: today\'s constant is %.1f of his mean errors above it' % ((20.4955 - 20.2116) / 0.0383))
# 2. the multiplier of the bend with each date left out (the sealed civil reading, and the day from noon)
print('2. THE MULTIPLIER f WITH EACH DATE LEFT OUT')
tot = {}
for T in 'GE':
    st = B.star(*B.STAR[T]); dates = [r[0] for r in D[T]]; y = [B.SIGN[T] * r[1] for r in D[T]]
    civil = [B.passage(st, *d) for d in dates]; astro = [stars.transit_jd(st, d[0], d[1], d[2] + B.OS, reckoning='astronomical') for d in dates]
    for name, jds in (('civil', civil), ('noon', astro)):
        tb = L2.table_at(T, jds); f0, s0, _, _ = tb.factor(y); out = []
        for i in range(len(y)):
            X = [[1.0, tb.u[j], tb.slow['A'][j]] for j in range(len(y)) if j != i]; yy = [y[j] for j in range(len(y)) if j != i]
            co, res, inv = B.lsq(X, yy); out.append((co[2], math.sqrt(sum(v * v for v in res) / (len(yy) - 3) * inv[2][2]), dates[i]))
        lo = min(out); hi = max(out)
        print('   %s, %s day: f %+.2f +- %.2f; with one date left out from %+.2f +- %.2f (without %d-%02d-%02d) to %+.2f +- %.2f (without %d-%02d-%02d)' % ((T, name, f0, s0, lo[0], lo[1]) + lo[2] + (hi[0], hi[1]) + hi[2]))
        K = tb.fit(y, 'A')[0]; sk = tb.se(y, 'A'); tot.setdefault(name, []).append((K, sk, f0, s0))
for name, v in tot.items():
    wk = [1 / x[1] ** 2 for x in v]; wf = [1 / x[3] ** 2 for x in v]; Km = sum(w * x[0] for w, x in zip(wk, v)) / sum(wk); fm = sum(w * x[2] for w, x in zip(wf, v)) / sum(wf)
    print('   both tables, %s day, if independent: K %.3f +- %.3f (%.2f under today\'s); f %+.2f +- %.2f (%.1f from nought, %.1f from one)' % (name, Km, 1 / math.sqrt(sum(wk)), (20.4955 - Km) * math.sqrt(sum(wk)), fm, 1 / math.sqrt(sum(wf)), fm * math.sqrt(sum(wf)), (1 - fm) * math.sqrt(sum(wf))))
# 3. one maximum fitted to his list
print('3. ONE MAXIMUM FITTED TO HIS GREATEST CHANGES (each figure = maximum times the star\'s modern share; whole swings only)')
L = [(n, c, o, B.amplitude(B.star(n, c), B.passage(B.star(n, c), 1728, 1, 1))) for n, c, o, w, h in B.LIST if n != 'tau'] + [('gamma', 'Dra', 39.0, B.amplitude(B.star('gamma', 'Dra'), B.passage(B.star('gamma', 'Dra'), 1728, 1, 1)))]
def onemax(rs):
    M = sum(o * a for n, c, o, a in rs) / sum(a * a for n, c, o, a in rs); res = [o - M * a for n, c, o, a in rs]
    return M, math.sqrt(sum(v * v for v in res) / (len(rs) - 1) / sum(a * a for n, c, o, a in rs)), rms(res)
for name, rs in (('the seven whole swings (six of the list and gamma Draconis)', L), ('the five that are not the tables\' own stars', [r for r in L if (r[0], r[1]) not in (('eta', 'UMa'), ('gamma', 'Dra'))])):
    M, se, r = onemax(rs); print('   %s: maximum %.2f +- %.2f (constant %.3f +- %.3f), leftovers %.2f; today\'s 40.991 is %.1f of that range above' % (name, M, se, M / 2, se / 2, r, (2 * B.KMOD - M) / se))
