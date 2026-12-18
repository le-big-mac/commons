#!/usr/bin/env python3
"""own2.py: what hangs on three rows where the journal's stated result and Auwers's table part (a look after the staged page; not sealed).
 (a) 14 and 18 April 1726: the journal states 17,4 and 16,5 south; his table has 16.54 and 17.47 (he follows the readings: the star's
     index 0,7 and 1,0 against the plumb line's 1,1 and 0,5, a revolution being 17,0). What if the journal's stated results stood:
     his own solution with the two n changed by the same amounts, and today's reckoning with the two observed figures changed.
 (b) 7 September 1726: the journal states 16,8 north; his table has -16.77 observed, -17.73 reckoned and 1.06 for the difference, which
     is 0.96. What his own solution becomes with the equation's n at 0.95 for the printed 1.05.
Writes own/out/own2.out."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
T1, EQ = kew.load(); out = []; P = out.append; F = kew.SCREW0 / 17.0
a = kew.replay(EQ); P('his solution (the two faults of the print set right): correction %+.4f, parallax %+.4f' % (a['kappa'], a['pi']))
def eqrow(E, y, m, d):
    r = [x for x in E if x['star'] == 'G' and (x['y'], x['m'], x['d']) == (y, m, d)]; assert len(r) == 1; return r[0]
# (a) the equations' days are the astronomer's: 13 and 17 April
E = [dict(r) for r in EQ]; d14 = 17.4 * F - 16.54; d18 = 16.5 * F - 17.47
eqrow(E, 1726, 4, 13)['n'] += d14; eqrow(E, 1726, 4, 17)['n'] += d18; b = kew.replay(E)
P('(a) the journal\'s stated results for 14 and 18 April 1726 in place of his (17,4 and 16,5 at 17,0 to the turn are %.2f and %.2f at 16.973; his n changed by %+.2f and %+.2f):' % (17.4 * F, 16.5 * F, d14, d18))
P('    his solution: correction %+.4f (%+.4f), parallax %+.4f (%+.4f)' % (b['kappa'], b['kappa'] - a['kappa'], b['pi'], b['pi'] - a['pi']))
J = kew.places(kew.join(T1, EQ)); base = kew.modern(J); sc = kew.screw(); f = sc['screw'] / kew.SCREW0
Q = [dict(r) for r in J]; n = 0
for r in Q:
    if r['star'] == 'G' and r['ty'] == (1726, 4, 14): assert abs(r['S'] - 16.54) < 1e-9; r['S'] = 17.4 * F; n += 1
    if r['star'] == 'G' and r['ty'] == (1726, 4, 18): assert abs(r['S'] - 17.47) < 1e-9; r['S'] = 16.5 * F; n += 1
assert n == 2; v = kew.modern(Q)
P('    today\'s reckoning: at 16.973 %.4f (%+.4f); with the screw by Hipparcos %.4f (the run %.4f); sum of squares %.2f (his figures %.2f)' % (v['K'], v['K'] - base['K'], v['K'] * f, base['K'] * f, v['ss'], base['ss']))
# (b) 7 September 1726
E = [dict(r) for r in EQ]; r7 = eqrow(E, 1726, 9, 7); assert abs(r7['n'] - 1.05) < 1e-9; r7['n'] = 0.95; c = kew.replay(E)
P('(b) 7 September 1726 with n 0.95 for the printed 1.05: his solution: correction %+.4f (%+.4f), parallax %+.4f (%+.4f); today\'s reckoning does not use that figure' % (c['kappa'], c['kappa'] - a['kappa'], c['pi'], c['pi'] - a['pi']))
open(kew.HH + 'own/out/own2.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
