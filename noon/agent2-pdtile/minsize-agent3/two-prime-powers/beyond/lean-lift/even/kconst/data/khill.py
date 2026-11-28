"""Hill-climbing for decorations with a large K_same (see asym/kdec.py): r elements of Z_n minus 0.
Moves: one element, or two elements at once, to new residues; a move is taken if K_same does not fall.
usage: khill.py N R SEED STEPS RESTARTS [start b1,b2,...]"""
import sys, itertools, random
from fractions import Fraction
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/shares')
from minshare import red_matrix
n = int(sys.argv[1]); r = int(sys.argv[2]); seed = int(sys.argv[3]); STEPS = int(sys.argv[4]); RESTARTS = int(sys.argv[5])
start = [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
R, blocks = red_matrix(n); R = R.astype(np.int16)
E = np.array(list(itertools.product((1, -1), repeat=r - 1)), dtype=np.int16).T
E = np.vstack([np.ones((1, E.shape[1]), dtype=np.int16), E]); n2 = E.shape[1]
SENT = 30000
def count(V):
    M = np.full((len(blocks), n2), SENT, dtype=np.int16)
    for i, (st, k, d) in enumerate(blocks):
        blk = V[st:st + k]
        isint = ~np.any(blk[1:] != 0, axis=0) if k > 1 else np.ones(n2, dtype=bool)
        M[i, isint] = blk[0][isint]
    M.sort(axis=0)
    distinct = np.ones_like(M, dtype=bool); distinct[1:] = M[1:] != M[:-1]
    valid = (M != SENT) & distinct & ((M - r) % 2 == 0)
    return int(valid.sum())
rng = random.Random(seed); best = (-1, None)
for rs in range(RESTARTS):
    D = list(start) if (start and rs == 0) else [rng.randrange(1, n) for _ in range(r)]
    V = (R[:, D].astype(np.int32) @ E.astype(np.int32)).astype(np.int16); cur = count(V)
    for step in range(STEPS):
        k = 1 if rng.random() < 0.5 else 2
        idx = rng.sample(range(r), k); new = [rng.randrange(1, n) for _ in idx]
        if k == 2 and rng.random() < 0.5: new[1] = new[0]
        V2 = V.copy()
        for i, b in zip(idx, new): V2 += np.outer(R[:, b] - R[:, D[i]], E[i])
        c2 = count(V2)
        if c2 >= cur:
            if c2 > cur: print(f"  n={n} r={r} seed={seed} restart {rs} step {step}: {Fraction(c2, n2)} = {c2 / n2:.6f}", flush=True)
            V = V2; cur = c2
            for i, b in zip(idx, new): D[i] = b
    if cur > best[0]: best = (cur, sorted(D))
    print(f"n={n} r={r} seed={seed} restart {rs}: ended at {Fraction(cur, n2)} = {cur / n2:.6f} at {sorted(D)}", flush=True)
print(f"BEST n={n} r={r} seed={seed}: {Fraction(best[0], n2)} = {best[0] / n2:.6f} at {best[1]}", flush=True)
