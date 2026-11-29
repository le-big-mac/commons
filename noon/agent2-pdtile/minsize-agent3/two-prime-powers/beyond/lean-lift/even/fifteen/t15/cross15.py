"""My count (lib15.badvecs, tensor product of the rings Z[X]/(Phi_(p^a))) against the brief's count14.count
(reduction modulo Phi_d by eng.redmat) on fifteen-element multisets of the test families; moduli up to 3465 only."""
import sys, time, io, contextlib
sys.argv = ['x', 'tree', '5', '0']
sys.path += ['/home/agent3/lean/lift-check/even/fourteen', '/home/agent3/signspicture']
with contextlib.redirect_stdout(io.StringIO()): import test15 as T
import numpy as np, count14
from lib15 import badvecs
secs = 100.0; t0 = time.time(); n_cmp = 0; diff = 0; bymod = {}; bykind = {}
while time.time() - t0 < secs:
    kind = T.rng.choice(['main', 'other', 'h7', 'tree', 'y'])
    n = T.rng.choice({'main': [105, 315, 525, 735, 1155], 'other': [45, 135, 105, 315, 945, 1155, 495], 'h7': [105, 525, 315, 1155], 'tree': [15, 45, 75, 105, 135, 165, 225, 315, 375, 525, 1155], 'y': [1155, 105, 525, 165, 825]}[kind])
    B = {'main': T.gen_main, 'other': T.gen_other, 'h7': T.gen_h7, 'y': T.gen_y}[kind](n) if kind != 'tree' else T.random_tree_multiset(T.rng, 15, n)
    bv = badvecs(B, n); tot = np.zeros(1 << 14, bool)
    for v in bv.values(): tot |= v
    mine = 2 * int(tot.sum()); other = count14.count(B, n)
    n_cmp += 1; diff += (mine != other); bymod[n] = bymod.get(n, 0) + 1; bykind[kind] = bykind.get(kind, 0) + 1
print('compared', n_cmp, 'multisets of fifteen elements; different:', diff, '; by family:', dict(sorted(bykind.items())), '; by modulus:', dict(sorted(bymod.items())))
