#!/usr/bin/env python3
"""AFTER-LOOK 2 (after looks.out was read: the months before the break are not all low; January to March 1728 are).  Bradley's wire broke
twice in that winter: 13 Dec 1727 and 20 March 1728 (old style) = 24 Dec 1727 and 31 March 1728 new style.  Tried here, on all 23 stars before
15 March 1731 (fit c with the yearly term; leftovers northward; D = polar distance, the stretch less the rest):
 F1. a lasting jump at the March break; a stretch between the two breaks only ("box"); three levels (before December, between, after)
 F2. with the level after the March break as the base: the date at which the low stretch BEGINS, tried at every fifth day from Sept 1727
     to mid-March 1728 (rows before that date at the base level, rows from it to the March break at their own)
 F3. the box's size with the nights drawn again (400 draws); the same with a fourteen-month term beside
 F4. each star's own difference: its rows between the breaks less its other rows, after the common fit without any jump
usage: looks2.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, greg = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['greg']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT]; ts = sorted({r['T'] for r in rows}); N = len(rows)
DEC = JD(1727, 12, 25)                       # the first day after the break of 13 Dec 1727 old style (24 Dec new style)
P14 = 428.6


def solve(rr, extra=(), f14=False, yearly=True):
    cols = [np.array([1.0 if r['T'] == T else 0.0 for r in rr]) for T in ts] + [np.array([r['pas'] for r in rr])]; names = list(ts) + ['K']
    if yearly: cols += [np.array([math.cos(r['L']) for r in rr]), np.array([math.sin(r['L']) for r in rr])]; names += ['c', 's']
    if f14: cols += [np.array([math.cos(2 * math.pi * (r['jd'] - BREAK) / P14) for r in rr]), np.array([math.sin(2 * math.pi * (r['jd'] - BREAK) / P14) for r in rr])]; names += ['c14', 's14']
    for nm, fn in extra: cols.append(np.array([1.0 if fn(r) else 0.0 for r in rr])); names.append(nm)
    X = np.column_stack(cols); keep = [i for i in range(X.shape[1]) if X[:, i].any()]; X = X[:, keep]; names = [names[i] for i in keep]
    y = np.array([r['base'] for r in rr]); co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co
    return dict(zip(names, co)), res, float(res @ res), X.shape[1]


step = ('step', lambda r: r['jd'] < BREAK); box = ('box', lambda r: DEC <= r['jd'] < BREAK); early = ('early', lambda r: r['jd'] < DEC)
p = print
c0, r0, ss0, k0 = solve(rows); s2 = ss0 / (N - k0)
nbx = sum(1 for r in rows if DEC <= r['jd'] < BREAK); nea = sum(1 for r in rows if r['jd'] < DEC)
p('AFTER-LOOK 2: %d rows; before 25 Dec 1727 n.s. %d; between the two breaks %d (nights %d); a row\'s variance without any jump %.3f' % (N, nea, nbx, len({r['jd'] for r in rows if DEC <= r['jd'] < BREAK}), s2))
p('F1. (falls in the sum of squares against no jump, in units of a row\'s variance; D in polar distance, the stretch less the level after the March break)')
c, _, ss, k = solve(rows, [step]); p('   a lasting jump at the March break:        fall %5.1f   D %+.3f   yearly %.3f   aberration %.3f' % ((ss0 - ss) / s2, -c['step'], math.hypot(c['c'], c['s']), c['K']))
c, _, ssb, k = solve(rows, [box]); p('   between the two breaks only:              fall %5.1f   D %+.3f   yearly %.3f   aberration %.3f' % ((ss0 - ssb) / s2, -c['box'], math.hypot(c['c'], c['s']), c['K']))
c, _, ss3, k = solve(rows, [early, box]); p('   three levels:                             fall %5.1f   before December D %+.3f, between the breaks D %+.3f   yearly %.3f   aberration %.3f' % ((ss0 - ss3) / s2, -c['early'], -c['box'], math.hypot(c['c'], c['s']), c['K']))
c, _, ss, k = solve(rows, [early]); p('   before the December break only:           fall %5.1f   D %+.3f' % ((ss0 - ss) / s2, -c['early']))
p('F2. the date at which the low stretch begins (rows from it to the March break at their own level; all others at one):')
scan = []; jd = JD(1727, 9, 1)
while jd <= JD(1728, 3, 16):
    n = sum(1 for r in rows if jd <= r['jd'] < BREAK)
    if n >= 15:
        c, _, ss, k = solve(rows, [('b', lambda r, jd=jd: jd <= r['jd'] < BREAK)]); scan.append(((ss0 - ss) / s2, jd, -c['b'], n))
    jd += 5
for f, jd, d, n in scan:
    y, m, dd = greg(jd); p('     from %4d-%02d-%02d  fall %5.1f  D %+.3f  rows %3d%s' % (y, m, dd, f, d, n, '   <- the best' if f == max(scan)[0] else ''))
p('   (the December break is 1727-12-25 new style: fall %.1f)' % ((ss0 - ssb) / s2))
p('F3. the box with the nights drawn again (400 draws)')
idx = {}
for i, r in enumerate(rows): idx.setdefault(r['jd'], []).append(i)
nights = sorted(idx); rng = random.Random(17271213); dr = []
for b in range(400):
    pick = [rng.choice(nights) for _ in nights]; rr = [rows[i] for jd in pick for i in idx[jd]]
    c, _, _, _ = solve(rr, [box]); c3, _, _, _ = solve(rr, [early, box]); c14, _, _, _ = solve(rr, [box], f14=True)
    dr.append((-c['box'], math.hypot(c['c'], c['s']), c['K'], -c3['early'], -c3['box'], -c14['box'], math.hypot(c14['c14'], c14['s14'])))
dr = np.array(dr); c, _, _, _ = solve(rows, [box]); c3, _, _, _ = solve(rows, [early, box]); c14, _, ss14, _ = solve(rows, [box], f14=True)
for i, (nm, val) in enumerate((('the box\'s D', -c['box']), ('the yearly term\'s size with it', math.hypot(c['c'], c['s'])), ('the aberration with it', c['K']), ('three levels: before December', -c3['early']), ('three levels: between', -c3['box']),
                               ('the box\'s D with a fourteen-month term beside', -c14['box']), ('that fourteen-month term\'s size', math.hypot(c14['c14'], c14['s14'])))):
    a, b = np.percentile(dr[:, i], 16), np.percentile(dr[:, i], 84); lo, hi = np.percentile(dr[:, i], 2.5), np.percentile(dr[:, i], 97.5)
    p('   %-46s %+.3f   68 in 100 from %+.3f to %+.3f (half-width %.3f); 95 in 100 from %+.3f to %+.3f' % (nm, val, a, b, (b - a) / 2, lo, hi))
p('   the yearly term with the box: %+.3f on the cosine, %+.3f on the sine' % (c['c'], c['s']))
p('F4. star by star: the rows between the breaks less the star\'s other rows (leftovers of the common fit without a jump; polar distance); rows between, other')
for T in ts:
    a = [-e for r, e in zip(rows, r0) if r['T'] == T and DEC <= r['jd'] < BREAK]; b = [-e for r, e in zip(rows, r0) if r['T'] == T and not DEC <= r['jd'] < BREAK]
    if a and b: p('     %-4s %+.2f   %2d, %3d' % (T, sum(a) / len(a) - sum(b) / len(b), len(a), len(b)))
pos = sum(1 for T in ts if [1 for r in rows if r['T'] == T and DEC <= r['jd'] < BREAK] and (lambda a, b: sum(a) / len(a) - sum(b) / len(b))([-e for r, e in zip(rows, r0) if r['T'] == T and DEC <= r['jd'] < BREAK], [-e for r, e in zip(rows, r0) if r['T'] == T and not DEC <= r['jd'] < BREAK]) > 0)
p('   stars with rows between the breaks whose difference is positive: %d' % pos)
