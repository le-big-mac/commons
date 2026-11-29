"""Lemma 3a on the integer combinations of lines (cosets of subgroups of prime order) of Z_m, coefficients in a box:
every such relation a with sum |a_y| <= 9 is 0 or +-(one line); the smallest norm of the others is recorded."""
import itertools, sys
import numpy as np
from tools import *
def primes(n): return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]
def lines(m):
    out = []
    for p in primes(m):
        for y0 in range(m // p):
            v = np.zeros(m, dtype=np.int16); v[[(y0 + t * (m // p)) % m for t in range(p)]] = 1; out.append(v)
    return np.array(out)
for m, box in ((35, 2), (55, 1), (25, 4), (49, 4), (65, 1) if len(sys.argv) > 1 else (25, 3)):
    Ls = lines(m); n = len(Ls); vals = np.arange(-box, box + 1, dtype=np.int16); tot = 0; small = 0; bad = 0; least = 10**9; hist = {}
    assert not np.any(Ls.astype(np.int64) @ redmat(m))          # the lines are relations
    head = n - min(n, 8)                                         # enumerate the last 8 coefficients as a block
    tailc = np.array(list(itertools.product(vals, repeat=n - head)), dtype=np.int16); tailv = tailc @ Ls[head:]
    for hc in itertools.product(vals, repeat=head):
        A = tailv + (np.array(hc, dtype=np.int16) @ Ls[:head] if head else 0)
        norm = np.abs(A).sum(axis=1); tot += len(A)
        sel = (norm > 0) & (norm <= 9); small += int(sel.sum())
        for a in A[sel]:
            sup = np.nonzero(a)[0]; ok = any(np.array_equal(np.abs(a), l) for l in Ls) and len(set(a[sup])) == 1
            bad += not ok
        nz = norm[(norm > 0)]
        for a, nn in zip(A[(norm > 0) & (norm <= 12)], norm[(norm > 0) & (norm <= 12)]):
            if not (any(np.array_equal(np.abs(a), l) for l in Ls) and len(set(a[np.nonzero(a)[0]])) == 1): least = min(least, int(nn))
    print(f"m = {m}: {n} lines, coefficients in [-{box}, {box}]: {tot} combinations; with 0 < norm <= 9: {small}, not +-(one line): {bad}; least norm of a relation that is not 0 or +-(a line): {least if least < 10**9 else 'above 12'}", flush=True)
