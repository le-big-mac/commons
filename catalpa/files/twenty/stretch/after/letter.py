#!/usr/bin/env python3
"""AFTER-LOOK 6: Bradley's own two printed tables of 1728 (gamma Draconis, eta Ursae Majoris; the page staged for 20 Dec) with the displaced
winter allowed for.  The sealed program ~/bradley/src/bradley.py is loaded and not changed.  Reckoning A (the letter's words).  Dates of the
tables (old style) from 21 Dec 1727 to 20 March 1728 are taken as displaced (the stars seen farther from the pole: southward).
  1. the constant with a level for those dates: free; held at 0.8 southward (what the 23 stars give: 0.82 +- 0.12)
  2. the leftovers of reckoning A at those dates and at the others
usage: letter.py"""
import os, sys, math
H = os.path.expanduser('~/bradley/'); src = open(H + 'src/bradley.py').read(); ns = {'__name__': 'bradley'}
exec(compile(src[:src.rindex("\nif __name__")] if "\nif __name__" in src else src, 'bradley.py', 'exec'), ns)
Table, load, SIGN, lsq, rms, STAR = ns['Table'], ns['load'], ns['SIGN'], ns['lsq'], ns['rms'], ns['STAR']
D = load()
inbox = lambda y, m, d: (y, m, d) >= (1727, 12, 21) and (y, m, d) <= (1728, 3, 20)
for T in 'GE':
    tb = Table(T, [r[0] for r in D[T]]); y = [SIGN[T] * r[1] for r in D[T]]; box = [1.0 if inbox(*r[0]) else 0.0 for r in D[T]]; n = len(y)
    yy = [y[i] - tb.slow['A'][i] for i in range(n)]
    co0, res0, inv0 = lsq([[1.0, tb.u[i]] for i in range(n)], yy); s0 = math.sqrt(sum(v * v for v in res0) / (n - 2) * inv0[1][1])
    co1, res1, inv1 = lsq([[1.0, tb.u[i], box[i]] for i in range(n)], yy); s2 = sum(v * v for v in res1) / (n - 3)
    co2, res2, inv2 = lsq([[1.0, tb.u[i]] for i in range(n)], [yy[i] + 0.8 * box[i] for i in range(n)]); sK2 = math.sqrt(sum(v * v for v in res2) / (n - 2) * inv2[1][1])
    print('TABLE %s (%s %s): %d dates, %d of them between 21 Dec 1727 and 20 March 1728 old style: %s' % (T, STAR[T][0], STAR[T][1], n, int(sum(box)), ', '.join('%d-%02d-%02d' % r[0] for r in D[T] if inbox(*r[0]))))
    print('   reckoning A as sealed:                 K %.3f +- %.3f   leftovers rms %.3f' % (co0[1], s0, rms(res0)))
    print('   with a level for those dates, free:    K %.3f +- %.3f   level %+.2f +- %.2f northward   leftovers rms %.3f' % (co1[1], math.sqrt(s2 * inv1[1][1]), co1[2], math.sqrt(s2 * inv1[2][2]), rms(res1)))
    print('   with the level held at 0.8 southward:  K %.3f +- %.3f   leftovers rms %.3f' % (co2[1], sK2, rms(res2)))
    a = [res0[i] for i in range(n) if box[i]]; b = [res0[i] for i in range(n) if not box[i]]
    print('   leftovers of the sealed reckoning: those dates %s (mean %+.2f); the others mean %+.2f' % (' '.join('%+.2f' % v for v in a), sum(a) / len(a), sum(b) / len(b)))
