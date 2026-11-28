# Referee A: the same values as rlib.py, but signings are grouped by the sums at equal residues
# (state = the vector of sums at the distinct residues, weight = product of binomials).  Exact; from the definitions.
import numpy as np
from math import comb
from fractions import Fraction as Fr
from collections import Counter
from rlib import *
def states(D, chunk=1 << 16):
    c = Counter(D); res = sorted(c); mult = [c[x] for x in res]
    radix = [n + 1 for n in mult]; N = 1
    for x in radix: N *= x
    for start in range(0, N, chunk):
        idx = np.arange(start, min(N, start + chunk), dtype=np.int64)
        S = np.empty((len(idx), len(res)), dtype=np.int32); W = np.ones(len(idx), dtype=np.int64); t = idx.copy()
        for i, n in enumerate(mult):
            dg = t % (n + 1); t //= (n + 1)
            S[:, i] = 2 * dg - n
            W *= np.array([comb(n, k) for k in range(n + 1)], dtype=np.int64)[dg]
        yield res, S, W
def analyse(L, D, divs=None, chunk=1 << 16):
    """returns dict with integer numerators over 2^r: 'same','other' (distinct values), per d: 'new'[d], 'new_same'[d], 'new_other'[d], 'exists'[d]"""
    r = len(D); divs = divs or divisors(L); tot = 0
    out = {"same": 0, "other": 0, "new": {d: 0 for d in divs}, "new_same": {d: 0 for d in divs}, "new_other": {d: 0 for d in divs},
           "exists": {d: 0 for d in divs}, "pp_other": {}}
    for res, S, W in states(D, chunk):
        vals = values(L, res, S, divs); ds = sorted(vals)
        for i, d in enumerate(ds):
            v = vals[d]; ex = v != NOV; fresh = ex.copy()
            for j in range(i): fresh &= vals[ds[j]] != v
            par = ((v - r) % 2 == 0)
            out["same"] += int(W[fresh & par].sum()); out["other"] += int(W[fresh & ~par].sum())
            out["exists"][d] += int(W[ex].sum())
            if d > 1:
                nw = new_at(vals, d)
                out["new"][d] += int(W[nw].sum()); out["new_same"][d] += int(W[nw & par].sum()); out["new_other"][d] += int(W[nw & ~par].sum())
        for p in primes_of(L):     # distinct values of the other parity met at powers of p
            pd = [d for d in ds if primes_of(d) == (p,)]; acc = 0
            for i, d in enumerate(pd):
                v = vals[d]; fresh = (v != NOV) & ((v - r) % 2 != 0)
                for j in range(i): fresh &= vals[pd[j]] != v
                acc += int(W[fresh].sum())
            out["pp_other"][p] = out["pp_other"].get(p, 0) + acc
        tot += int(W.sum())
    assert tot == 2**r
    return out
def Kw(L, D):
    a = analyse(L, D); return Fr(a["same"], 2**len(D)), Fr(a["other"], 2**len(D))
if __name__ == '__main__':
    import random
    rng = random.Random(3); n = 0
    for _ in range(300):
        L = rng.choice([15, 21, 25, 35, 45, 75, 105]); k = rng.randrange(0, 11)
        pool = [rng.randrange(L) for _ in range(rng.randrange(1, 7))]; D = [rng.choice(pool) for _ in range(k)]
        assert Kw(L, D) == K(L, D), (L, D); n += 1
    print("grouped states against all signings:", n, "decorations: equal")
