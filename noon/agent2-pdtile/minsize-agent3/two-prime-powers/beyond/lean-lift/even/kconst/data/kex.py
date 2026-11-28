"""Exhaustive maximum of K_same and K_other (see asym/kdec.py) over all decorations of r elements of Z_n minus 0,
in parallel.  usage: kex.py N R NPROC   (prints the maxima and the decorations, up to multiplication by units, that attain K_same max)"""
import sys, itertools
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/shares'); sys.path.insert(0, '/home/agent3/lean/lift-check/even/asym')
from minshare import red_matrix
n = int(sys.argv[1]); r = int(sys.argv[2]); NP = int(sys.argv[3])
R, blocks = red_matrix(n)
E = np.array(list(itertools.product((1, -1), repeat=r - 1)), dtype=np.int64).T    # first sign fixed +1 (V(-e) = -V(e))
E = np.vstack([np.ones((1, E.shape[1]), dtype=np.int64), E]) if r > 0 else E
n2 = E.shape[1]
def K2(D):
    V = R[:, D] @ E
    M = np.full((len(blocks), n2), 10**6, dtype=np.int64)
    for i, (start, k, d) in enumerate(blocks):
        blk = V[start:start + k]
        isint = ~np.any(blk[1:] != 0, axis=0) if k > 1 else np.ones(n2, dtype=bool)
        M[i, isint] = blk[0][isint]
    M.sort(axis=0)
    distinct = np.ones_like(M, dtype=bool); distinct[1:] = M[1:] != M[:-1]
    valid = (M != 10**6) & distinct
    par = (M - r) % 2 == 0
    return int((valid & par).sum()), int((valid & ~par).sum())
def work(w):
    bs = -1; bo = -1; As = []; Ao = None; cnt = 0
    for i, D in enumerate(itertools.combinations_with_replacement(range(1, n), r)):
        if i % NP != w: continue
        s, o = K2(list(D)); cnt += 1
        if s > bs: bs = s; As = [D]
        elif s == bs and len(As) < 40: As.append(D)
        if o > bo: bo = o; Ao = D
    return bs, As, bo, Ao, cnt
if __name__ == '__main__':
    with Pool(NP) as p: res = p.map(work, range(NP))
    bs = max(x[0] for x in res); bo = max(x[2] for x in res); cnt = sum(x[4] for x in res)
    As = [D for x in res if x[0] == bs for D in x[1]]
    Ao = [x[3] for x in res if x[2] == bo][0]
    units = [u for u in range(1, n) if np.gcd(u, n) == 1]
    canon = sorted({min(tuple(sorted((u * b) % n for b in D)) for u in units) for D in As})
    print(f"n = {n}  r = {r}  decorations {cnt}:  K_same max {Fraction(bs, n2)} = {bs / n2:.6f}, attained (up to units; at most 40 kept per worker) by {len(canon)}: {canon[:12]};  K_other max {Fraction(bo, n2)} = {bo / n2:.6f} at {Ao}", flush=True)
