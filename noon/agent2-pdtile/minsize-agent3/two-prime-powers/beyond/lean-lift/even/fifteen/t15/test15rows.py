"""Lemma S, the three columns separately: usage test15rows.py SEED SECONDS
For fifteen-element multisets with a 3-split other than (13,1,1): N = bad at some e prime to 3, II = bad at some 3^(j_0)*e,
III = bad at some 3^j*e with j > j_0 (e prime to 3), each against its column of tables15.row; and Bad = N + II + III."""
import sys, time, io, contextlib, json
seed, secs = sys.argv[1], float(sys.argv[2])
sys.argv = ['x', 'other', seed, '0']
with contextlib.redirect_stdout(io.StringIO()): import test15 as T
import numpy as np
from lib15 import badvecs, divisors, vp, split3
from tables15 import row
H = 1 << 14; rows = {}; count = 0; bykind = {}; t0 = time.time()
def OR(vs):
    out = np.zeros(H, bool)
    for v in vs: out |= v
    return out
MOD = {'other': [45, 135, 105, 315, 945, 1155, 3465, 495, 1485, 15015, 4095, 225, 675], 'h7': [105, 525, 315, 1575, 1155], 'tree': [15, 45, 75, 105, 135, 165, 225, 315, 375, 525, 735, 1155, 3465]}
while time.time() - t0 < secs:
    kind = T.rng.choice(['other', 'other', 'other', 'tree', 'h7'])
    n = T.rng.choice(MOD[kind])
    B = T.gen_other(n) if kind == 'other' else T.gen_h7(n) if kind == 'h7' else T.random_tree_multiset(T.rng, 15, n)
    j0, split, parts = split3(B, n)
    if split == (13, 1, 1): continue
    bv = badvecs(B, n); divs = list(bv)
    N = OR(bv[d] for d in divs if d % 3)
    if j0 is None:
        II = III = np.zeros(H, bool); assert all(not (bv[d] & ~N).any() for d in divs), ('no split', B, n)
    else:
        II = OR(bv[d] for d in divs if vp(d, 3) == j0); III = OR(bv[d] for d in divs if vp(d, 3) > j0)
        for d in divs:
            j = vp(d, 3)
            if 0 < j < j0: assert not (bv[d] & ~bv[d // 3 ** j]).any(), ('below the split', B, n, d)
    bN, bII, bIII = row(split)
    cN, cII, cIII = 2 * int(N.sum()), 2 * int(II.sum()), 2 * int(III.sum())
    assert cN <= bN and cII <= bII and cIII <= bIII, ('Lemma S', split, B, n, cN, cII, cIII)
    assert (OR(bv.values()) == (N | II | III)).all()
    k = str(split).replace(' ', '').replace(',)', ')'); e = rows.setdefault(k, [0, 0, 0, 0, bN, bII, bIII])
    e[0] += 1; e[1] = max(e[1], cN); e[2] = max(e[2], cII); e[3] = max(e[3], cIII)
    count += 1; bykind[kind] = bykind.get(kind, 0) + 1
print(json.dumps(dict(mode='rows', seed=int(seed), seconds=round(time.time() - t0, 1), multisets=count, failures=0, by_family=bykind, rows=rows), sort_keys=True))
