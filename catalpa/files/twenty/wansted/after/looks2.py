#!/usr/bin/env python3
"""AFTER-LOOKS 2 of the first Wanstead sheet (made after the checker's report 99, to have its figures by my own program; the sealed files are
not touched): the zero free year by year; one step at the start of 1731; K held at today's value; the two stars on the days common to both;
the two readings of the day; the first year alone.          usage: looks2.py > out/looks2.out"""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/wansted/src')); import wansted as W
D = W.load(); rms = W.rms
def setup(T, reading='noon'):
    rows = D[T]; tb = W.Table(T, rows, reading); y = [W.NORTH[T] * r['reduced'] if r.get('reduced') is not None else None for r in rows]
    used = [i for i, r in enumerate(rows) if r['flag'] in W.USE and y[i] is not None]
    return rows, tb, y, used
def fitx(tb, y, idx, extra=(), fixK=None):
    """constant, line, K (unless held), node, sun, then the extra columns; returns coefficients by name, standard errors, leftovers' rms"""
    names = ['c', 'line'] + ([] if fixK is not None else ['K']) + ['v', 'f'] + [n for n, _ in extra]
    X = [[1.0, tb.t[i]] + ([] if fixK is not None else [tb.u[i]]) + [tb.node[i], tb.sun[i]] + [col[i] for _, col in extra] for i in idx]
    yy = [y[i] - tb.rest[i] - tb.mean[i] - (fixK * tb.u[i] if fixK is not None else 0.0) for i in idx]
    co, res, inv = W.lsq(X, yy); s2 = sum(v * v for v in res) / (len(idx) - len(names))
    return dict(zip(names, co)), dict(zip(names, [math.sqrt(s2 * inv[k][k]) for k in range(len(names))])), rms(res)
for T in 'GB':
    rows, tb, y, used = setup(T); n = len(rows)
    co, se, r0 = fitx(tb, y, used); print('%s  the chief fit: K %.3f +- %.3f, v %.4f, f %+.3f +- %.3f, leftovers %.3f (%d lines)' % (T, co['K'], se['K'], co['v'], co['f'], se['f'], r0, len(used)))
    years = sorted({tb.year[i] for i in used})
    ex = [('y%d' % yy, [1.0 if tb.year[i] == yy else 0.0 for i in range(n)]) for yy in years[1:]]
    co, se, r1 = fitx(tb, y, used, ex); zc = [0.0] + [co['y%d' % yy] for yy in years[1:]]; mz = sum(zc) / len(zc)
    print('%s  a constant for every calendar year (%d years): K %.3f +- %.3f, f %+.3f +- %.3f, leftovers %.3f; the yearly constants scatter by %.2f' % (T, len(years), co['K'], se['K'], co['f'], se['f'], r1, math.sqrt(sum((z - mz) ** 2 for z in zc) / len(zc))))
    if T == 'G': zg = dict(zip(years, zc))
    else:
        zb = dict(zip(years, zc)); cy = [yy for yy in zg if yy in zb]; ma = sum(zg[yy] for yy in cy) / len(cy); mb = sum(zb[yy] for yy in cy) / len(cy)
        r = sum((zg[yy] - ma) * (zb[yy] - mb) for yy in cy) / math.sqrt(sum((zg[yy] - ma) ** 2 for yy in cy) * sum((zb[yy] - mb) ** 2 for yy in cy))
        print('   the two stars\' yearly constants go together by %+.2f over %d years' % (r, len(cy)))
    co, se, r2 = fitx(tb, y, used, [('step', [1.0 if tb.year[i] >= 1731 else 0.0 for i in range(n)])])
    print('%s  one step at the start of 1731: step %+.2f +- %.2f, K %.3f, v %.4f +- %.4f, f %+.3f, leftovers %.3f' % (T, co['step'], se['step'], co['K'], co['v'], se['v'], co['f'], r2))
    co, se, r3 = fitx(tb, y, used, fixK=W.KMOD); print('%s  K held at today\'s %.4f: f %+.3f +- %.3f, leftovers %.3f' % (T, W.KMOD, co['f'], se['f'], r3))
    first = [i for i in used if (rows[i]['y'], rows[i]['m']) >= (1727, 8) and (rows[i]['y'], rows[i]['m']) <= (1728, 7)]
    X = [[1.0, tb.u[i]] for i in first]; yy = [y[i] - tb.rest[i] - tb.mean[i] - tb.node[i] - tb.sun[i] for i in first]; c1, res, inv = W.lsq(X, yy); s2 = sum(v * v for v in res) / (len(first) - 2)
    print('%s  August 1727 to July 1728 alone (%d lines; a constant and K, today\'s nodding taken out): K %.3f +- %.3f' % (T, len(first), c1[1], math.sqrt(s2 * inv[1][1])))
    rows_c, tb_c, y_c, used_c = setup(T, 'civil'); co_c, se_c, rc = fitx(tb_c, y_c, used_c); print('%s  by the civil day: K %.3f, leftovers %.3f (by the day from noon %.3f)' % (T, co_c['K'], rc, r0))
# the days common to both
rg, tg, yg, ug = setup('G'); rb, tb_, yb, ub = setup('B')
kg = {(rg[i]['y'], rg[i]['m'], rg[i]['d']): i for i in ug}; kb = {(rb[i]['y'], rb[i]['m'], rb[i]['d']): i for i in ub}; common = sorted(set(kg) & set(kb))
cg, sg, _ = fitx(tg, yg, [kg[k] for k in common]); cb, sb, _ = fitx(tb_, yb, [kb[k] for k in common])
# the difference fitted at once: beta less gamma on each common day
X = [[1.0, tg.t[kg[k]], tb_.u[kb[k]], -tg.u[kg[k]], tb_.node[kb[k]] - tg.node[kg[k]], tb_.sun[kb[k]] - tg.sun[kg[k]]] for k in common]
yy = [(yb[kb[k]] - tb_.rest[kb[k]] - tb_.mean[kb[k]]) - (yg[kg[k]] - tg.rest[kg[k]] - tg.mean[kg[k]]) for k in common]
print('BOTH STARS on the %d days common to both: K beta %.3f +- %.3f, K gamma %.3f +- %.3f, beta less gamma %+.3f (each fitted on those days alone)' % (len(common), cb['K'], sb['K'], cg['K'], sg['K'], cb['K'] - cg['K']))
# the difference with one K for the pair plus a difference: y_b - y_g = c + line + K (u_b - u_g) + dK u_b + v (dnode) + f (dsun)
X = [[1.0, tg.t[kg[k]], tb_.u[kb[k]] - tg.u[kg[k]], tb_.u[kb[k]], tb_.node[kb[k]] - tg.node[kg[k]], tb_.sun[kb[k]] - tg.sun[kg[k]]] for k in common]
co, res, inv = W.lsq(X, yy); s2 = sum(v * v for v in res) / (len(common) - 6)
print('   the difference of the two stars fitted day by day: beta\'s K less gamma\'s %+.3f +- %.3f; leftovers of a difference %.3f' % (co[3], math.sqrt(s2 * inv[3][3]), rms(res)))
# the zero free year by year, done so that it means something: a constant for each calendar year IN PLACE OF the constant and the line, and the
# node's nodding taken out at today's size (with twenty constants a line and an eighteen-year term cannot be told from them: the first form above
# lets them trade, and its "scatter" of the yearly constants is that trade)
print()
Z = {}
for T in 'GB':
    rows, tb, y, used = setup(T); years = sorted({tb.year[i] for i in used})
    X = [[1.0 if tb.year[i] == yy else 0.0 for yy in years] + [tb.u[i], tb.sun[i]] for i in used]; yy_ = [y[i] - tb.rest[i] - tb.mean[i] - tb.node[i] for i in used]
    co, res, inv = W.lsq(X, yy_); s2 = sum(v * v for v in res) / (len(used) - len(years) - 2); ny = len(years)
    cnt = {yy: sum(1 for i in used if tb.year[i] == yy) for yy in years}; zc = {yy: co[k] for k, yy in enumerate(years)}; Z[T] = (zc, cnt)
    # the scatter of the yearly constants about a straight line through them (weights: the lines of each year)
    xs = [yy for yy in years]; w = [cnt[yy] for yy in years]; sw = sum(w); mx = sum(a * b for a, b in zip(w, xs)) / sw; my = sum(wi * zc[yy] for wi, yy in zip(w, years)) / sw
    sl = sum(wi * (xx - mx) * (zc[yy] - my) for wi, xx, yy in zip(w, xs, years)) / sum(wi * (xx - mx) ** 2 for wi, xx in zip(w, xs)); dev = {yy: zc[yy] - my - sl * (yy - mx) for yy in years}
    print('%s  a constant for each of %d calendar years in place of the constant and the line, the node\'s nodding at today\'s size: K %.3f +- %.3f, f %+.3f +- %.3f, leftovers %.3f; the yearly constants about their own straight line scatter by %.2f (weighted by lines)' % (T, ny, co[ny], math.sqrt(s2 * inv[ny][ny]), co[ny + 1], math.sqrt(s2 * inv[ny + 1][ny + 1]), rms(res), math.sqrt(sum(cnt[yy] * dev[yy] ** 2 for yy in years) / sw)))
    Z[T] = (dev, cnt)
cy = [yy for yy in Z['G'][0] if yy in Z['B'][0] and Z['G'][1][yy] >= 3 and Z['B'][1][yy] >= 3]; a = [Z['G'][0][yy] for yy in cy]; b = [Z['B'][0][yy] for yy in cy]; ma = sum(a) / len(a); mb = sum(b) / len(b)
print('   the two stars\' yearly constants (years with three lines or more of each: %d) go together by %+.2f' % (len(cy), sum((p - ma) * (q - mb) for p, q in zip(a, b)) / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))))
# the four periods as Busch's SUMS use them (1727-30, 1731-34, 1735-39, 1740-47 by the new-style year: ~/busch), in place of the years his
# text prints, which the sealed run took (1727-31, 1732-35, 1736-40, 1741-47)
print()
def year_ns(jd):
    z = int(jd + 0.5); a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001); m = e - 1 if e < 14 else e - 13
    return c - 4716 if m > 2 else c - 4715
for T in 'GB':
    rows, tb, y, used = setup(T); n = len(rows); yn = [year_ns(j) for j in tb.jd]
    for nm, P in (('as his text prints them', ((1727, 1731), (1732, 1735), (1736, 1740), (1741, 1747))), ('as his sums use them', ((1727, 1730), (1731, 1734), (1735, 1739), (1740, 1747)))):
        ex = [('p%d' % k, [1.0 if a <= yn[i] <= b else 0.0 for i in range(n)]) for k, (a, b) in enumerate(P) if k > 0]
        co, se, r = fitx(tb, y, used, ex)
        print('%s  a constant for each of four periods, %-24s: K %.3f +- %.3f, v %.4f +- %.4f, f %+.3f +- %.3f, leftovers %.3f; the later periods\' constants %+.2f, %+.2f, %+.2f' % (T, nm, co['K'], se['K'], co['v'], se['v'], co['f'], se['f'], r, co['p1'], co['p2'], co['p3']))
