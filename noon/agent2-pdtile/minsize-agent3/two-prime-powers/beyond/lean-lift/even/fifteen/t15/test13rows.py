"""Thirteen elements, the third referee's (d): the proof of Lemma S read for thirteen elements with |N| <= 330 and II struck
for two classes; every 3-split other than (11,1,1).  usage: test13rows.py SEED SECONDS"""
import sys, time, io, contextlib, json
seed, secs = sys.argv[1], float(sys.argv[2])
sys.argv = ['x', 'other', seed, '0']
with contextlib.redirect_stdout(io.StringIO()): import test15 as T
import numpy as np
from lib15 import badvecs, vp, split3, factor, tree_digits, random_tree_multiset
from tables15r import row13, ROW13, SPLITS13
rng = T.rng; m = 13; H = 1 << (m - 1)
L = {5: [[[9, 1, 1, 1, 1]]] * 4 + [[[7, 3, 1, 1, 1]], [[5, 5, 1, 1, 1]], [[5, 2, 2, 2, 2]], [[4, 3, 2, 2, 2]], [[1, 1, 1, 1, 1]], [[7, 1, 1, 1, 1]]],
     7: [[[7] + [1] * 6]] * 4 + [[[5, 3] + [1] * 5], [[1] * 7], [[5] + [1] * 6]], 11: [[[3] + [1] * 10]] * 3 + [[[1] * 11], [[2, 2] + [1] * 9]], 13: [[[1] * 13]]}
def OR(vs):
    out = np.zeros(H, bool)
    for v in vs: out |= v
    return out
def gen(n):
    f = factor(n); cols = {}
    sp = rng.choice([s for s in SPLITS13 if s != (11, 1, 1) and len(s) > 1]); o = rng.sample(range(m), m)
    lev = rng.randint(0, f[3] - 1); res = {}; pos = 0; digs = rng.sample(range(3), len(sp))
    for r, dg in zip(sp, digs):
        part = o[pos:pos + r]; pos += r
        t = tree_digits(rng, part, 3, f[3], lev + 1, 0.6) if lev + 1 < f[3] else {i: 0 for i in part}
        for i in part: res[i] = dg * 3 ** lev + t[i]
    cols[3] = res
    for p in f:
        if p == 3: continue
        cols[p] = T.place(p, f[p], rng.choice(L[p]), rng.sample(range(m), m)) if rng.random() < 0.7 else tree_digits(rng, range(m), p, f[p], rng.randint(0, f[p] - 1), 0.6)
    return T.assemble(cols, n, m)
MOD = [45, 135, 105, 315, 945, 1155, 3465, 15015, 495, 4095, 225, 675]
rows = {}; count = 0; t0 = time.time(); bymod = {}
while time.time() - t0 < secs:
    n = rng.choice(MOD)
    B = gen(n) if rng.random() < 0.85 else random_tree_multiset(rng, m, n)
    j0, split, parts = split3(B, n)
    if split == (11, 1, 1): continue
    bv = badvecs(B, n); divs = list(bv)
    N = OR(bv[d] for d in divs if d % 3)
    II = OR(bv[d] for d in divs if j0 is not None and vp(d, 3) == j0); III = OR(bv[d] for d in divs if j0 is not None and vp(d, 3) > j0)
    bN, bII, bIII = row13(split); cN, cII, cIII = 2 * int(N.sum()), 2 * int(II.sum()), 2 * int(III.sum()); cnt = 2 * int(OR(bv.values()).sum())
    assert (OR(bv.values()) == (N | II | III)).all()
    assert cN <= bN and cIII <= bIII, ('thirteen: N or III', split, B, n, cN, cIII)
    if len(split) == 2: assert not (II & ~N).any(), ('thirteen: II inside N', split, B, n)
    else: assert cII <= bII, ('thirteen: II', split, B, n, cII)
    assert cnt <= ROW13[split] and cnt <= 1146, ('thirteen: row', split, B, n, cnt)
    k = str(split).replace(' ', '').replace(',)', ')'); e = rows.setdefault(k, [0, 0, ROW13[split]]); e[0] += 1; e[1] = max(e[1], cnt)
    count += 1; bymod[n] = bymod.get(n, 0) + 1
print(json.dumps(dict(mode='rows13', seed=int(seed), seconds=round(time.time() - t0, 1), multisets=count, failures=0, by_modulus=bymod, rows=rows, largest=max(e[1] for e in rows.values())), sort_keys=True))
