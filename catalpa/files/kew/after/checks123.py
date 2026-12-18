#!/usr/bin/env python3
"""checks123.py (after the checker's report 123; not sealed): its figure for what the odd coefficient of 5 August 1726 is worth, made again:
his solution from the equations with the two faults set right, and the same with that c put on the yearly curve (-0.546 for the printed
-0.523), and with the b of 27 September 1727 on its curve (-0.925 for -0.935).  Writes after/out/checks123.out."""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/kew/src')); import kew
T1, EQ = kew.load(); out = []; P = out.append
a = kew.replay(EQ); P('the two faults set right:                     correction %+.4f, parallax %+.4f' % (a['kappa'], a['pi']))
def changed(y, m, d, key, old, new):
    E = [dict(r) for r in EQ]; rows = [r for r in E if r['star'] == 'G' and (r['y'], r['m'], r['d']) == (y, m, d)]; assert len(rows) == 1 and abs(rows[0][key] - old) < 1e-9; rows[0][key] = new; return kew.replay(E)
b = changed(1726, 8, 5, 'c', -0.523, -0.546); P('and the c of 5 August 1726 on its curve:      correction %+.4f, parallax %+.4f   (moved by %+.4f and %+.4f)' % (b['kappa'], b['pi'], b['kappa'] - a['kappa'], b['pi'] - a['pi']))
c = changed(1727, 9, 27, 'b', -0.935, -0.925); P('and the b of 27 September 1727 on its curve:  correction %+.4f, parallax %+.4f   (moved by %+.4f and %+.4f)' % (c['kappa'], c['pi'], c['kappa'] - a['kappa'], c['pi'] - a['pi']))
open(kew.HH + 'after/out/checks123.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
