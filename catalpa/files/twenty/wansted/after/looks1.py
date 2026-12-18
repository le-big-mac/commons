#!/usr/bin/env python3
"""After-looks (nothing here was forecast): the constant of aberration by stretches of the dates; the twice-yearly nodding with K held at
today's value and with a free yearly term; both stars in one fit.   usage: looks1.py > after/out/looks1.out"""
import os, sys, math
sys.path.insert(0, os.path.expanduser('~/wansted/src'))
import wansted as W
D = W.load(); rms = W.rms; lsq = W.lsq
print('AFTER-LOOKS (not forecasts), the day from noon throughout')
T2 = {}
for T in 'GB':
    rows = D[T]; tb = W.Table(T, rows, 'noon'); y = [W.NORTH[T] * r['reduced'] for r in rows]
    used = [i for i, r in enumerate(rows) if r['flag'] in W.USE]; T2[T] = (tb, y, used)
    yy = lambda i: y[i] - tb.rest[i] - tb.mean[i]
    print('STAR %s' % T)
    # 1. K by stretches: twelve months from each August, with the nodding put in whole at today's size and a constant and a line fitted
    for y0 in range(1727, 1732):
        idx = [i for i in used if (rows[i]['y'], rows[i]['m']) >= (y0, 8) and (rows[i]['y'], rows[i]['m']) < (y0 + 1, 8)]
        if len(idx) < 12: print('  August %d to July %d: %d lines, too few' % (y0, y0 + 1, len(idx))); continue
        co, res, inv = lsq([[1.0, tb.t[i], tb.u[i]] for i in idx], [yy(i) - tb.node[i] - tb.sun[i] for i in idx]); s2 = sum(v * v for v in res) / (len(idx) - 3)
        c2, r2, i2 = lsq([[1.0, tb.t[i], tb.u[i], tb.sun[i]] for i in idx], [yy(i) - tb.node[i] for i in idx]); s22 = sum(v * v for v in r2) / (len(idx) - 4)
        print('  August %d to July %d: %3d lines; K %.3f +- %.3f (leftovers %.3f); with f free: K %.3f, f %+.2f +- %.2f' % (y0, y0 + 1, len(idx), co[2], math.sqrt(s2 * inv[2][2]), rms(res), c2[2], c2[3], math.sqrt(s22 * i2[3][3])))
    # 2. f with K held at today's value; with a free yearly term at the other phase (the Sun's longitude a quarter of a year on)
    co, res, inv = lsq([[1.0, tb.t[i], tb.node[i], tb.sun[i]] for i in used], [yy(i) - W.KMOD * tb.u[i] for i in used]); s2 = sum(v * v for v in res) / (len(used) - 4)
    print('  K held at today\'s 20.4955: v %.4f, f %+.3f +- %.3f, leftovers %.3f' % (co[2], co[3], math.sqrt(s2 * inv[3][3]), rms(res)))
    q = [W.parts(tb.st, j + 365.25 / 4)[0] for j in tb.jd]                      # the unit aberration a quarter of a year later: the yearly term in quadrature
    co, res, inv = lsq([[1.0, tb.t[i], tb.u[i], q[i], tb.node[i], tb.sun[i]] for i in used], [yy(i) for i in used]); s2 = sum(v * v for v in res) / (len(used) - 6)
    print('  with a free yearly term in quadrature: K %.3f, the quadrature term %+.3f +- %.3f seconds, v %.4f, f %+.3f +- %.3f, leftovers %.3f' % (co[2], co[3], math.sqrt(s2 * inv[3][3]), co[4], co[5], math.sqrt(s2 * inv[5][5]), rms(res)))
    # 3. a free twice-yearly term in quadrature (the nodding's pattern a quarter of its period on): is the phase the nodding's?
    q2 = [W.parts(tb.st, j + 365.25 / 8)[2]['sun'] for j in tb.jd]
    co, res, inv = lsq([[1.0, tb.t[i], tb.u[i], tb.node[i], tb.sun[i], q2[i]] for i in used], [yy(i) for i in used]); s2 = sum(v * v for v in res) / (len(used) - 6)
    print('  with a free twice-yearly term a quarter of its period on: f %+.3f +- %.3f, the other phase %+.3f +- %.3f (in units of today\'s size), leftovers %.3f' % (co[4], math.sqrt(s2 * inv[4][4]), co[5], math.sqrt(s2 * inv[5][5]), rms(res)))
    # 4. the leftovers by month of the year (all years), with f put at nought: where does the twice-yearly term show?
    co, res, inv = lsq([[1.0, tb.t[i], tb.u[i], tb.node[i]] for i in used], [yy(i) for i in used])
    bym = {}
    for i, v in zip(used, res): bym.setdefault(rows[i]['m'], []).append((v, tb.sun[i]))
    print('  month: lines, mean leftover with the twice-yearly nodding left out, mean of the modern twice-yearly nodding on those lines')
    for m in sorted(bym): print('    %2d: %3d  %+.2f  %+.2f' % (m, len(bym[m]), sum(a for a, b in bym[m]) / len(bym[m]), sum(b for a, b in bym[m]) / len(bym[m])))
# 5. both stars in one fit: one K, one v, one f; each star its own constant and line
X = []; Y = []
for T in 'GB':
    tb, y, used = T2[T]
    for i in used:
        g = 1.0 if T == 'G' else 0.0
        X.append([g, g * tb.t[i], 1 - g, (1 - g) * tb.t[i], tb.u[i], tb.node[i], tb.sun[i]]); Y.append(y[i] - tb.rest[i] - tb.mean[i])
co, res, inv = lsq(X, Y); s2 = sum(v * v for v in res) / (len(Y) - 7)
print('BOTH STARS IN ONE FIT (%d lines): K %.3f +- %.3f, v %.4f +- %.4f, f %+.3f +- %.3f, leftovers %.3f' % (len(Y), co[4], math.sqrt(s2 * inv[4][4]), co[5], math.sqrt(s2 * inv[5][5]), co[6], math.sqrt(s2 * inv[6][6]), rms(res)))
X = [r[:4] + [r[4] if r[0] else 0.0, r[4] if r[2] else 0.0] + r[5:] for r in X]
co, res, inv = lsq(X, Y); s2 = sum(v * v for v in res) / (len(Y) - 8)
print('   with a K for each star: %.3f and %.3f (difference %+.3f +- %.3f), v %.4f, f %+.3f +- %.3f' % (co[4], co[5], co[5] - co[4], math.sqrt(s2 * (inv[4][4] + inv[5][5] - 2 * inv[4][5])), co[6], co[7], math.sqrt(s2 * inv[7][7])))
