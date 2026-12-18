#!/usr/bin/env python3
"""AFTER-LOOK 10: other periods with the stretch allowed for (the look of ~/busch/rest/after/periods14.py made again in short).
The six zenith stars, rows before 15 March 1731, today's aberration at the passage with its size free, a constant for each star, a level
for the stretch (25 Dec 1727 to 31 March 1728 new style), and ONE wave of a given period in place of the yearly term: the fall of the sum of
squares against no wave, in units of the leftover variance, at every 5 days from 250 to 520; the wave's size; the aberration beside it.
usage: periods9.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, SIX = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['SIX']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT and r['T'] in SIX]; N = len(rows); DEC = JD(1727, 12, 25)
ts = sorted({r['T'] for r in rows}); C = np.column_stack([np.array([1.0 if r['T'] == T else 0.0 for r in rows]) for T in ts])
pas = np.array([r['pas'] for r in rows]); box = np.array([1.0 if DEC <= r['jd'] < BREAK else 0.0 for r in rows]); y = np.array([r['base'] for r in rows]); t = np.array([r['jd'] - BREAK for r in rows])


def fit(period):
    cols = [C, pas[:, None], box[:, None]] + ([np.cos(2 * math.pi * t / period)[:, None], np.sin(2 * math.pi * t / period)[:, None]] if period else [])
    X = np.hstack(cols); co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co
    return float(res @ res), (math.hypot(co[-2], co[-1]) if period else 0.0), co[len(ts)], -co[len(ts) + 1], X.shape[1]


ss0, _, k0, b0, n0 = fit(None); s2 = ss0 / (N - n0)
print('AFTER-LOOK 10: %d rows; no wave: aberration %.3f, the stretch +%.3f' % (N, k0, b0))
out = []
for P in list(range(250, 525, 5)) + [365.25, 427.0, 433.0]:
    ss, size, k, b, n = fit(float(P)); out.append(((ss0 - ss) / s2, P, size, k, b))
for f, P, size, k, b in sorted(out, key=lambda v: v[1]):
    if P in (365.25, 427.0, 433.0) or P % 20 == 0: print('   %7.2f d: fall %5.1f  size %.3f  aberration %.3f  the stretch +%.3f' % (P, f, size, k, b))
best = max(out); half = [P for f, P, _, _, _ in out if f >= best[0] / 2 and P == int(P)]
print('the greatest fall %.1f at %.0f days (size %.3f); above half of it from %d to %d days; at a year %.1f; at 427 days %.1f' % (best[0], best[1], best[2], min(half), max(half), [f for f, P, *_ in out if P == 365.25][0], [f for f, P, *_ in out if P == 427.0][0]))
