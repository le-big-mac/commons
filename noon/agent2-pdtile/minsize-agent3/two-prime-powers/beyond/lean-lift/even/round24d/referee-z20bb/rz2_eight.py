"""Referee z20bb, second look: a multiset of the row (10,6,4) under (H10) with |Y_E(C)| = 8 (the number of
Statement 7 (b), (b') for that row), found with the generator of rz2_main.py and counted by rz_lib.analyse."""
import sys
import io
import time
import contextlib
SEED = sys.argv[1]
sys.argv = ['x', SEED, '0']
with contextlib.redirect_stdout(io.StringIO()):
    import rz2_main as M
from rz_lib import analyse
t0 = time.time()
tried = 0
found = 0
while time.time() - t0 < 75 and found < 1:
    n, B = M.gen1064(M.rng)
    r = analyse(B, n, 1)
    tried += 1
    if r['split'] == (10, 6, 4) and r['YE'] == 8:
        found += 1
        ws = sorted(set(e for (_, _, w, _) in r['info'] for e in w))
        sums = sorted(set(tuple(s) for (_, s, _, _) in r['info']))
        print('EIGHT:', sorted(B), 'on Z_%d:' % n, '3-split', r['split'], 'sizes modulo 5', r['sizes5'], 'structure of D', r['struct'],
              '|Z(C)| =', r['Z'], 'E =', r['E'], '|Y_E(C)| =', r['YE'], '|Y_new(C)| =', r['Ynew'], 'witness e:', ws,
              'class sums of the signings of Y:', sums, 'violations:', r['viol'], flush=True)
print('tried', tried, 'found', found)
