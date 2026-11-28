"""Exhaustive: for all decorations of r elements of Z_n minus 0, what each divisor adds to K_same (new values of the
parity of r, credited to the smallest divisor at which they are met), by the parity type at a prime p0:
EE = both... for p0 = 3: (n1 mod 2, n2 mod 2) where n_i = number of elements congruent to i modulo 3.
Prints, for each type, the maxima of the single contributions and of some sums.   usage: ktype.py N R NPROC"""
import sys, itertools
from fractions import Fraction
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/shares')
from minshare import red_matrix
n = int(sys.argv[1]); r = int(sys.argv[2]); NP = int(sys.argv[3])
R, blocks = red_matrix(n)
order = sorted(range(len(blocks)), key=lambda i: blocks[i][2]); ds = [blocks[i][2] for i in order]
E = np.array(list(itertools.product((1, -1), repeat=r - 1)), dtype=np.int64).T
E = np.vstack([np.ones((1, E.shape[1]), dtype=np.int64), E]); n2 = E.shape[1]
SENT = 10**6
def contrib(D):
    V = R[:, D] @ E
    M = np.full((len(blocks), n2), SENT, dtype=np.int64)
    for row, bi in enumerate(order):
        st, k, d = blocks[bi]; blk = V[st:st + k]
        isint = ~np.any(blk[1:] != 0, axis=0) if k > 1 else np.ones(n2, dtype=bool)
        M[row, isint] = blk[0][isint]
    out = []
    for row in range(len(order)):
        v = M[row]; new = (v != SENT) & ((v - r) % 2 == 0)
        for q in range(row): new &= (M[q] != v)
        out.append(int(new.sum()))
    return out
def work(w):
    best = {}
    for i, D in enumerate(itertools.combinations_with_replacement(range(1, n), r)):
        if i % NP != w: continue
        c = contrib(list(D))
        t = (sum(1 for b in D if b % 3 == 1) % 2, sum(1 for b in D if b % 3 == 2) % 2)
        key = 'EE' if t == (0, 0) else ('OO' if t == (1, 1) else 'mixed')
        b = best.setdefault(key, {})
        vals = {f"d={d}": c[j] for j, d in enumerate(ds) if d > 1}
        vals["all d>1"] = sum(c[1:])
        vals["composite d"] = sum(c[j] for j, d in enumerate(ds) if d > 1 and len([p for p in (3, 5, 7, 11, 13) if d % p == 0]) > 1)
        vals["d with 3 | d, composite"] = sum(c[j] for j, d in enumerate(ds) if d % 3 == 0 and len([p for p in (3, 5, 7, 11, 13) if d % p == 0]) > 1)
        for k, x in vals.items():
            if x > b.get(k, (-1, None))[0]: b[k] = (x, D)
    return best
if __name__ == '__main__':
    with Pool(NP) as p: res = p.map(work, range(NP))
    tot = {}
    for b in res:
        for key, d in b.items():
            t = tot.setdefault(key, {})
            for k, (x, D) in d.items():
                if x > t.get(k, (-1, None))[0]: t[k] = (x, D)
    for key in sorted(tot):
        print(f"n = {n} r = {r} type at 3: {key}")
        for k, (x, D) in tot[key].items(): print(f"    max of {k}: {Fraction(x, n2)} = {x / n2:.6f} at {D}")
