#!/usr/bin/env python3
"""AFTER-LOOK 7: is the yearly term that is left with the stretch allowed for anything?  The six zenith stars of Chandler's paper of 1891,
rows before 15 March 1731 (516 rows), today's aberration at the passage with its size free, a constant for each star, a yearly term, a level
for the stretch (25 Dec 1727 to 31 March 1728 new style).
 1. the real fit; how its leftovers scatter within a calendar month and from month to month (the stretch taken out, so it does not count
    as wander)
 2. the three reckonings of the page's table with the stretch allowed for: Busch's column at Chandler's size (his reduction); today's
    aberration at the passage at his size (20.4451); the same with the size free
 3. made-up tables on the real dates: a short aberration (20.2), the stretch planted at 0.8, NO yearly term, rows scattering as in 1, the
    zero wandering by months by nothing, by what 1 finds, by twice that (300 tables each): how often the fitted yearly term is as large as
    the real one; the middle size that comes out
usage: worlds.py"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
import sys, math, datetime
import numpy as np
HH = os.path.expanduser('~/step1728/')
src = open(HH + 'src/step.py').read(); ns = {'__name__': 'step'}
exec(compile(src[:src.rindex('\nmain()')], 'step.py', 'exec'), ns)
gather, reductions, BREAK, CUT, JD, greg, SIX, stars = ns['gather'], ns['reductions'], ns['BREAK'], ns['CUT'], ns['JD'], ns['greg'], ns['SIX'], ns['stars']
rows, odd = gather(); reductions(rows); rows = [r for r in rows if r['jd'] < CUT and r['T'] in SIX]; N = len(rows); DEC = JD(1727, 12, 25); STRUVE = 20.4451
ts = sorted({r['T'] for r in rows}); box = np.array([1.0 if DEC <= r['jd'] < BREAK else 0.0 for r in rows])
C = np.column_stack([np.array([1.0 if r['T'] == T else 0.0 for r in rows]) for T in ts]); cL = np.array([math.cos(r['L']) for r in rows]); sL = np.array([math.sin(r['L']) for r in rows])
pas = np.array([r['pas'] for r in rows]); base = np.array([r['base'] for r in rows]); chand = np.array([r['C'] for r in rows])
ym = [greg(r['jd'])[:2] for r in rows]; YM = sorted(set(ym)); MI = np.array([YM.index(v) for v in ym])


def when(c, s):
    L = math.degrees(math.atan2(s, c)) % 360.0; return (datetime.date(1729, 3, 21) + datetime.timedelta(days=L / 360.0 * 365.25)).strftime('%d %b')


def fit(y, free_k, with_box):
    cols = [C, cL[:, None], sL[:, None]] + ([pas[:, None]] if free_k else []) + ([box[:, None]] if with_box else []); X = np.hstack(cols)
    co = np.linalg.lstsq(X, y, rcond=None)[0]; res = y - X @ co; k = len(ts)
    return dict(c=co[k], s=co[k + 1], size=math.hypot(co[k], co[k + 1]), K=co[k + 2] if free_k else None, box=-co[-1] if with_box else None, res=res, ss=float(res @ res), n=X.shape[1])


p = print
f = fit(base, True, True)
p('AFTER-LOOK 7: %d rows of the six stars; %d of them in the stretch; calendar months with rows %d' % (N, int(box.sum()), len(YM)))
p('1. the real fit with the stretch: yearly %+.3f, %+.3f (size %.3f, greatest northward %s); aberration %.3f; the stretch +%.3f' % (f['c'], f['s'], f['size'], when(f['c'], f['s']), f['K'], f['box']))
res = f['res']; groups = [res[MI == i] for i in range(len(YM))]; groups = [g for g in groups if len(g) >= 2]
within = sum(float(((g - g.mean()) ** 2).sum()) for g in groups) / sum(len(g) - 1 for g in groups); ntot = sum(len(g) for g in groups); n0 = (ntot - sum(len(g) ** 2 for g in groups) / ntot) / (len(groups) - 1)
gm = sum(float(g.sum()) for g in groups) / ntot; msb = sum(len(g) * (g.mean() - gm) ** 2 for g in groups) / (len(groups) - 1); between = max(0.0, (msb - within) / n0)
sw, sb = math.sqrt(within), math.sqrt(between)
p('   its leftovers: within a month %.2f; from month to month %.2f (months with two rows or more: %d)' % (sw, sb, len(groups)))
f0 = fit(base, True, False); res0 = f0['res']; g0 = [res0[MI == i] for i in range(len(YM))]; g0 = [g for g in g0 if len(g) >= 2]
w0 = sum(float(((g - g.mean()) ** 2).sum()) for g in g0) / sum(len(g) - 1 for g in g0); gm0 = sum(float(g.sum()) for g in g0) / ntot; msb0 = sum(len(g) * (g.mean() - gm0) ** 2 for g in g0) / (len(g0) - 1)
p('   (without a level for the stretch the same count gives within %.2f, from month to month %.2f)' % (math.sqrt(w0), math.sqrt(max(0.0, (msb0 - w0) / n0))))
p('2. the page\'s three reckonings, without and with the stretch allowed for (yearly term either way; greatest northward):')
for lab, y, fk in (('Busch\'s column at Chandler\'s size (his reckoning)', chand, False), ('today\'s, at the passage, at Chandler\'s size', base - STRUVE * pas, False), ('the same, the size left free', base, True)):
    a = fit(y, fk, False); b = fit(y, fk, True)
    p('   %-52s without: %.3f, %s%s | with: %.3f, %s%s, the stretch +%.2f' % (lab, a['size'], when(a['c'], a['s']), (' (size %.3f)' % a['K']) if fk else '', b['size'], when(b['c'], b['s']), (' (size %.3f)' % b['K']) if fk else '', b['box']))
p('3. made-up tables (300 each): aberration 20.2, the stretch 0.8, no yearly term; rows scatter %.2f; the zero wanders by months' % sw)
rng = np.random.default_rng(1728)
for wander in (0.0, sb, 2 * sb):
    sizes = []
    for _ in range(300):
        y = C @ np.zeros(len(ts)) + 20.2 * pas - 0.8 * box + rng.normal(0.0, sw, N) + (rng.normal(0.0, wander, len(YM))[MI] if wander else 0.0)
        sizes.append(fit(y, True, True)['size'])
    sizes = np.array(sizes)
    p('   wander %.2f: a yearly term as large as the real %.3f in %3d of 300; as large as 0.28 (the least with a star left out) in %3d; the middle size %.3f, the largest %.3f' % (wander, f['size'], int((sizes >= f['size']).sum()), int((sizes >= 0.28).sum()), float(np.median(sizes)), float(sizes.max())))
