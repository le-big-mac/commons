#!/usr/bin/env python3
"""AFTER-LOOK 9: figures of the checker's report 115 made again by me (they go on a page), with the same rows and reductions.
 1. the same months a year apart (looks3.py's G1): the two chief pairs with the NIGHTS drawn again (1000 draws), and with Chandler's
    fourteen-month term of 1901 allowed for (phi - phi0 = -0.300 cos((t - 2352164) 0.84 deg); a row's polar distance grows with the latitude)
 2. the six zenith stars (rows before 15 March 1731; today's aberration at the passage, its size free; a yearly term): with the stretch
    given a level, each star left out in turn; the stretch's rows left out altogether; all rows before the break left out
usage: leave.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, SIX = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['SIX']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT]; ts = sorted({r['T'] for r in rows}); DEC = JD(1727, 12, 25)
for r in rows: r['pd'] = -r['M']; r['pd14'] = -r['M'] - (-0.300 * math.cos(math.radians(0.84 * (r['jd'] - 2352164.0))))          # polar distance; and with his term's part taken off


def span(y, months): return [(JD(y, m, 1), JD(y + (m == 12), m % 12 + 1, 1)) for m in months]


def pair(rr, key, y0, y1, months):
    out = []
    for T in ts:
        a = [r[key] for r in rr if r['T'] == T and any(lo <= r['jd'] < hi for lo, hi in span(y0, months))]; b = [r[key] for r in rr if r['T'] == T and any(lo <= r['jd'] < hi for lo, hi in span(y1, months))]
        if a and b: out.append((sum(a) / len(a) - sum(b) / len(b), len(a) * len(b) / (len(a) + len(b))))
    W = sum(w for _, w in out); return sum(d * w for d, w in out) / W if out else float('nan')


p = print
p('AFTER-LOOK 9: the checker\'s figures of report 115 made again')
idx = {}
for i, r in enumerate(rows): idx.setdefault(r['jd'], []).append(i)
nights = sorted(idx); rng = random.Random(115)
draws = []
for _ in range(1000):
    pick = [rng.choice(nights) for _ in nights]; rr = [rows[i] for jd in pick for i in idx[jd]]
    draws.append((pair(rr, 'pd', 1728, 1729, (1, 2, 3)), pair(rr, 'pd', 1727, 1728, (9, 10, 11))))
draws = np.array(draws)
for k, (lab, y0, y1, months) in enumerate((('January to March 1728 less 1729', 1728, 1729, (1, 2, 3)), ('September to November 1727 less 1728', 1727, 1728, (9, 10, 11)))):
    v = pair(rows, 'pd', y0, y1, months); v14 = pair(rows, 'pd14', y0, y1, months); d = draws[:, k][~np.isnan(draws[:, k])]
    p('1. %-40s %+.3f; with the nights drawn again (%d draws) the half-width that holds 68 in 100 is %.3f; with his fourteen-month term taken off %+.3f (the term makes %+.3f); his model (0.90 and that term) asks %+.3f' % (
        lab, v, len(d), (np.percentile(d, 84) - np.percentile(d, 16)) / 2, v14, v - v14, 0.90 + (v - v14)))
six = [r for r in rows if r['T'] in SIX]


def fit(rr, stretch=True):
    tt = sorted({r['T'] for r in rr}); cols = [[1.0 if r['T'] == T else 0.0 for r in rr] for T in tt] + [[math.cos(r['L']) for r in rr], [math.sin(r['L']) for r in rr], [r['pas'] for r in rr]]
    if stretch and any(DEC <= r['jd'] < BREAK for r in rr): cols.append([1.0 if DEC <= r['jd'] < BREAK else 0.0 for r in rr])
    X = np.array(cols).T; y = np.array([r['base'] for r in rr]); co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; s2 = float(res @ res) / (len(y) - X.shape[1]); se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * s2)
    k = len(tt); return math.hypot(co[k], co[k + 1]), co[k + 2], se[k + 2], len(rr)


sz, K, sK, n = fit(six); p('2. the six with the stretch given a level: yearly term %.3f, aberration %.3f +- %.3f (plain), %d rows' % (sz, K, sK, n))
out = []
for T in SIX:
    a = fit([r for r in six if r['T'] != T]); out.append((a[0], T)); p('   without %-4s yearly term %.3f, aberration %.3f +- %.3f' % (T, a[0], a[1], a[2]))
p('   each star left out in turn: the yearly term from %.3f (%s out) to %.3f (%s out)' % (min(out)[0], min(out)[1], max(out)[0], max(out)[1]))
a = fit([r for r in six if not DEC <= r['jd'] < BREAK], stretch=False); p('   the stretch\'s rows left out altogether: yearly term %.3f, aberration %.3f +- %.3f, %d rows' % a)
a = fit([r for r in six if r['jd'] >= BREAK], stretch=False); p('   all rows before the break left out: yearly term %.3f, aberration %.3f +- %.3f, %d rows' % a)
a = fit(six, stretch=False); p('   no level for the stretch: yearly term %.3f, aberration %.3f +- %.3f, %d rows' % a)
