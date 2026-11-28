"""Referee: the remark of the text's section 8 that it marks "not written out, not tested": on a general odd modulus L
with 9 | d | L, Q_D(zeta_d) is an integer iff the first layer W = {b : 3 does not divide b} has Q_W(zeta_d) = 0 and
Q_D'(zeta_(d/3)) is an integer (D' = {b/3 : 3 | b} on Z_(L/3)), and then v_d(D) = v_(d/3)(D').  All signings, from the
definition (coordinates in the tensor power basis).   usage: strip9.py seed count"""
import sys, random
import numpy as np
from kk import vec, divisors
rng = random.Random(int(sys.argv[1])); cnt = int(sys.argv[2]); done = 0; bad = 0; nint = 0; ndiv = 0
_S = {}
def signs(r):
    if r not in _S:
        j = np.arange(1 << r); _S[r] = np.stack([1 - 2 * ((j >> i) & 1) for i in range(r)], axis=1).astype(np.int64)
    return _S[r]
def coords(S, d, res):
    if len(res) == 0: return np.zeros((S.shape[0], 1), dtype=np.int64)
    return S @ np.stack([vec(d, b) for b in res], axis=0)
while done < cnt:
    L = rng.choice([9, 27, 45, 63, 135, 315, 225, 81]); r = rng.randrange(2, 12); kind = rng.randrange(4)
    if kind == 0: D = [rng.randrange(L) for _ in range(r)]
    elif kind == 1: D = [x for _ in range(r // 2) for x in [rng.randrange(L)] * 2]
    elif kind == 2:                                               # a full cell of 3 in the first layer, twice or once
        x = rng.choice([1, 2]) + 3 * rng.randrange(L // 9); k = rng.choice([1, 2])
        D = [(x + u * (L // 3 if rng.random() < 0.5 else 3)) % L for u in range(3)] * k + [3 * rng.randrange(L // 3) for _ in range(rng.randrange(0, 5))]
    else:
        pool = [rng.randrange(L) for _ in range(4)]; D = [rng.choice(pool) for _ in range(r)]
    D = np.array(D[:12], dtype=np.int64); S = signs(len(D)); iw = np.nonzero(D % 3 != 0)[0]; ii = np.nonzero(D % 3 == 0)[0]
    for d in divisors(L):
        if d % 9: continue
        co = coords(S, d, D); ok = ~np.any(co[:, 1:] != 0, axis=1); v = -co[:, 0]
        cw = coords(S[:, iw], d, D[iw]); flat = ~np.any(cw != 0, axis=1)
        ci = coords(S[:, ii], d // 3, D[ii] // 3); okp = ~np.any(ci[:, 1:] != 0, axis=1); vp = -ci[:, 0]
        ndiv += 1; nint += int(ok.any() and len(iw) > 0)
        if not np.array_equal(ok, flat & okp) or np.any(ok & (v != vp)): bad += 1; print("DIFFERS", L, d, D.tolist())
    done += 1
print(f"{done} decorations of 2 to 12 elements on Z_9, 27, 45, 63, 81, 135, 225, 315, {ndiv} pairs (D, d) with 9 | d; "
      f"{nint} of them with a nonempty first layer and some signing with an integer value; the statement fails in {bad}")
