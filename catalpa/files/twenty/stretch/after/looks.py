#!/usr/bin/env python3
"""AFTER-LOOKS (made after the sealed run of 19:30 UTC, 16 Dec 2026, was read; none of them was forecast).  The sealed program is loaded
and not changed.  All 23 stars of Busch's Table V, rows before 15 March 1731; leftovers northward; today's aberration at the passage.
 A. the means by calendar month (new style) of what is left after each star's constant and the aberration (size free), with no yearly term and
    no jump; rows, nights, and the range from the nights' own scatter
 B. the nights: how much of the rows' scatter is common to a night
 C. one lasting jump tried at every fifth day from Nov 1727 to Dec 1730 (fit c with the yearly term): the fall in the sum of squares
 D. ranges by drawing the nights again (400 draws): the jump of fit c, the yearly term with it, the aberration
 E. a fourteen-month term (428.6 days, Chandler's) let in beside the yearly one: the jump free, none, and held at his 0.90
usage: looks.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, random
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, greg, stars = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['greg'], ns['stars']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT]; ts = sorted({r['T'] for r in rows}); N = len(rows)
P14 = 428.6


def design(rr, yearly=True, jump=None, f14=False, hold=None):
    cols = []; n = len(rr)
    for T in ts: cols.append(np.array([1.0 if r['T'] == T else 0.0 for r in rr]))
    cols.append(np.array([r['pas'] for r in rr])); names = list(ts) + ['K']
    if yearly: cols += [np.array([math.cos(r['L']) for r in rr]), np.array([math.sin(r['L']) for r in rr])]; names += ['c', 's']
    if f14: cols += [np.array([math.cos(2 * math.pi * (r['jd'] - BREAK) / P14) for r in rr]), np.array([math.sin(2 * math.pi * (r['jd'] - BREAK) / P14) for r in rr])]; names += ['c14', 's14']
    if jump is not None: cols.append(np.array([1.0 if r['jd'] < jump else 0.0 for r in rr])); names.append('J')
    X = np.column_stack(cols); keep = [i for i in range(X.shape[1]) if X[:, i].any()]
    return X[:, keep], [names[i] for i in keep]


def solve(rr, hold=None, **kw):
    X, names = design(rr, **kw); y = np.array([r['base'] for r in rr])
    if hold is not None and 'J' in names:
        j = names.index('J'); y = y - hold * X[:, j]; X = np.delete(X, j, 1); names = [n for n in names if n != 'J']
    co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; ss = float(res @ res)
    return dict(zip(names, co)), res, ss, X.shape[1]


p = print
p('AFTER-LOOKS on the jump of 20 March 1728 (old style); %d rows of %d stars before 15 March 1731' % (N, len(ts)))
co, res, ss0, k0 = solve(rows, yearly=False)
p('A. THE MEANS BY MONTH (new style) of what is left after the stars\' constants and the aberration (%.3f), no yearly term, no jump; northward; rows, nights, the range from the nights' % co['K'])
bym = {}
for r, e in zip(rows, res):
    y, m, d = greg(r['jd']); bym.setdefault((y, m), {}).setdefault(r['jd'], []).append(e)
for (y, m) in sorted(bym):
    nights = bym[(y, m)]; nm = [sum(v) / len(v) for v in nights.values()]; allv = [x for v in nights.values() for x in v]
    rng = (np.std(nm, ddof=1) / math.sqrt(len(nm))) if len(nm) > 1 else float('nan')
    p('     %4d-%02d  %+.2f  rows %3d  nights %2d  range %.2f  %s' % (y, m, sum(allv) / len(allv), len(allv), len(nm), rng, '#' * int(round(abs(sum(allv) / len(allv)) * 10)) + (' north' if sum(allv) > 0 else ' south')))
pre = [e for r, e in zip(rows, res) if r['jd'] < BREAK]; post = [e for r, e in zip(rows, res) if r['jd'] >= BREAK]
p('   before the break %+.3f (%d rows); after %+.3f (%d rows)' % (sum(pre) / len(pre), len(pre), sum(post) / len(post), len(post)))
half = {}
for r, e in zip(rows, res):
    y, m, d = greg(r['jd']); k = '%d %s' % (y, 'Jan-Jun' if m <= 6 else 'Jul-Dec'); half.setdefault(k, []).append(e)
p('   by half-year: ' + '; '.join('%s %+.2f (%d)' % (k, sum(v) / len(v), len(v)) for k, v in sorted(half.items(), key=lambda kv: (kv[0][:4], kv[0][5:] != 'Jan-Jun'))))
p('B. THE NIGHTS (leftovers of fit c with the yearly term and the jump)')
co1, res1, ss1, k1 = solve(rows, yearly=True, jump=BREAK)
bn = {}
for r, e in zip(rows, res1): bn.setdefault(r['jd'], []).append(e)
multi = {jd: v for jd, v in bn.items() if len(v) >= 2}
within = sum(sum((x - sum(v) / len(v)) ** 2 for x in v) for v in multi.values()) / sum(len(v) - 1 for v in multi.values())
tot = float(res1 @ res1) / (N - k1); n0 = (sum(len(v) for v in multi.values()) - sum(len(v) ** 2 for v in multi.values()) / sum(len(v) for v in multi.values())) / (len(multi) - 1)
gm = sum(sum(v) for v in multi.values()) / sum(len(v) for v in multi.values()); msb = sum(len(v) * (sum(v) / len(v) - gm) ** 2 for v in multi.values()) / (len(multi) - 1)
between = max(0.0, (msb - within) / n0)
p('   nights %d (with two rows or more: %d); a row\'s scatter %.3f; within a night %.3f; common to a night %.3f' % (len(bn), len(multi), math.sqrt(tot), math.sqrt(within), math.sqrt(between)))
p('C. ONE LASTING JUMP AT EVERY FIFTH DAY (fit c with the yearly term): the fall in the sum of squares against no jump, in units of a row\'s variance; his D at that date')
co0, res0, ssn, kn = solve(rows, yearly=True); s2 = ssn / (N - kn); scan = []
jd = JD(1727, 11, 1)
while jd <= JD(1730, 12, 1):
    nb = sum(1 for r in rows if r['jd'] < jd)
    if 40 <= nb <= N - 40:
        c, _, ssj, _ = solve(rows, yearly=True, jump=jd); scan.append(((ssn - ssj) / s2, jd, -c['J']))
    jd += 5
cb, _, ssb, _ = solve(rows, yearly=True, jump=BREAK)
p('   at the break (1 April 1728 n.s.): fall %.1f, his D %+.3f' % ((ssn - ssb) / s2, -cb['J']))
for f, jd, d in sorted(scan, reverse=True)[:8]:
    y, m, dd = greg(jd); p('     %4d-%02d-%02d  fall %5.1f  D %+.3f' % (y, m, dd, f, d))
best = max(scan); p('   dates tried %d; the best date\'s fall %.1f; dates with a fall of 20 or more: %d' % (len(scan), best[0], sum(1 for f, _, _ in scan if f >= 20)))
p('D. RANGES BY DRAWING THE NIGHTS AGAIN (400 draws; fit c with the yearly term and the jump)')
nights = sorted(bn); idx = {}
for i, r in enumerate(rows): idx.setdefault(r['jd'], []).append(i)
rng = random.Random(1728); dr = []
for b in range(400):
    pick = [rng.choice(nights) for _ in nights]; rr = [rows[i] for jd in pick for i in idx[jd]]
    try:
        c, _, _, _ = solve(rr, yearly=True, jump=BREAK); dr.append((-c['J'], c['c'], c['s'], c['K']))
    except Exception: pass
dr = np.array(dr); q = lambda v: (np.percentile(v, 16), np.percentile(v, 84), np.percentile(v, 2.5), np.percentile(v, 97.5))
p('   draws that solved: %d' % len(dr))
for i, (nm, val) in enumerate((('his D', -co1['J']), ('yearly cosine', co1['c']), ('yearly sine', co1['s']), ('aberration', co1['K']))):
    a, b, lo, hi = q(dr[:, i]); p('   %-14s %+.3f   68 in 100 of the draws from %+.3f to %+.3f (half-width %.3f); 95 in 100 from %+.3f to %+.3f' % (nm, val, a, b, (b - a) / 2, lo, hi))
sz = np.hypot(dr[:, 1], dr[:, 2]); p('   the yearly term\'s size %.3f; 68 in 100 of the draws from %.3f to %.3f' % (math.hypot(co1['c'], co1['s']), np.percentile(sz, 16), np.percentile(sz, 84)))
p('   draws with D of 0.90 or more: %d of %d; with D of 0.30 or less: %d' % (int((dr[:, 0] >= 0.90).sum()), len(dr), int((dr[:, 0] <= 0.30).sum())))
p('E. A FOURTEEN-MONTH TERM (428.6 days) BESIDE THE YEARLY ONE (all 23 stars; sizes are half-ranges)')
for lab, kw in (('no jump, yearly only', dict(yearly=True)), ('no jump, both terms', dict(yearly=True, f14=True)), ('jump free, yearly only', dict(yearly=True, jump=BREAK)), ('jump free, both terms', dict(yearly=True, f14=True, jump=BREAK)),
                ('jump held at his 0.90, yearly only', dict(yearly=True, jump=BREAK, hold=-0.90)), ('jump held at his 0.90, both terms', dict(yearly=True, f14=True, jump=BREAK, hold=-0.90))):
    c, _, ssq, k = solve(rows, **kw)
    p('   %-36s sum of squares %.1f (%d unknowns)  aberration %.3f  yearly %.3f%s%s' % (lab, ssq, k, c['K'], math.hypot(c['c'], c['s']), ('  fourteen-month %.3f' % math.hypot(c['c14'], c['s14'])) if 'c14' in c else '', ('  his D %+.3f' % -c['J']) if 'J' in c else ''))
p('   a row\'s variance without a jump %.3f: the falls above are to be read in that unit' % s2)
