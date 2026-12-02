"""R20h: the counter against a second one.  For a few multisets of the families: the number of bad signings by
cnt24.count_all (N22's counter, which sptest.py uses) and by twenty-four/exactmulti.count_multi (the forms of
exactn, residues with multiplicities, another program).  ASSERTED equal.
usage: xcheck.py SEED"""
import sys, time
from collections import Counter
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import exactmulti, cnt24
from sptest import build
from lib20h import *
seed = int(sys.argv[1]); rng = np.random.default_rng(seed); k = 0
for n, l, kind, kw in ((105, (8,4,4,4,4), 'in', dict(sa=4, seven='full')), (105, (10,4,4,4,2), 'same', dict(seven='full')), (105, (6,6,6,4,2), 'onesplit', dict(sa=6, seven='eq')),
                       (315, (8,6,4,4,2), 'in', dict(sa=8, seven='full')), (525, (12,4,4,2,2), 'in', dict(sa=12, seven='full', sub25='ten', three='eqpairs')),
                       (1155, (8,4,4,4,4), 'in', dict(sa=8, seven='full'))):
    C, P, Pp = build(rng, n, l, kind, **kw); B = C + P + Pp
    t = time.time(); a = cnt24.count_all(B, n); t1 = time.time() - t
    t = time.time(); b, first = exactmulti.count_multi(sorted(Counter(B).items()), n); t2 = time.time() - t
    print('Z_%d %s %s: %d by cnt24 (%.1f s), %d by exactmulti (%.1f s): %s; B = %s' % (n, l, kind, a, t1, b, t2, 'EQUAL' if a == b else 'DIFFERENT', B), flush=True)
    assert a == b; k += 1
print('%d multisets, the two counts equal on each (asserted)' % k)
