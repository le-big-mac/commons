"""Referee: Theorem 1 against exact counts, exhaustively.
Every multiset of r elements of Z_(3^a), one from each orbit under multiplication by the units (Q_eps(zeta^u) is a
Galois conjugate of Q_eps(zeta): the integer values are the same), all signings (the first sign fixed: V(-eps) = -V(eps)).
From the definition: Q_eps(zeta_(3^i)) in the power basis 1, zeta, ..., zeta^(2*3^(i-1)-1); an integer iff the
other coordinates vanish.  Checks K_same < 7/6 and K_other <= 1/2 in exact integers; prints the largest values.
usage: ex3.py a r1,r2,... [chunk]"""
import sys, itertools, time
from fractions import Fraction as F
import numpy as np
from kk import pp_vec

a = int(sys.argv[1]); rs = [int(x) for x in sys.argv[2].split(',')]; L = 3 ** a
CH = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
units = [u for u in range(1, L) if u % 3]
Vs = [np.stack([pp_vec(3, i, b) for b in range(L)], axis=0).astype(np.int16) for i in range(1, a + 1)]   # (L, phi(3^i))

for r in rs:
    t0 = time.time()
    ns = 1 << (r - 1)
    S = np.ones((ns, r), dtype=np.int16)
    j = np.arange(ns)
    for i in range(1, r): S[:, i] = 1 - 2 * ((j >> (i - 1)) & 1)
    v1 = -S.sum(axis=1).astype(np.int16)                          # (ns,)
    pw = (L ** np.arange(r - 1, -1, -1)).astype(np.int64)
    total = 0; canon = 0; fails = 0
    best_s = (-1, None); best_o = (-1, None); n_eq_o = 0
    hist = {}
    it = itertools.combinations_with_replacement(range(L), r)
    while True:
        chunk = list(itertools.islice(it, CH))
        if not chunk: break
        arr = np.array(chunk, dtype=np.int64); total += len(arr)
        key = arr @ pw; keep = np.ones(len(arr), dtype=bool)
        for u in units[1:]:
            keep &= key <= (np.sort((arr * u) % L, axis=1) @ pw)
        arr = arr[keep]; canon += len(arr)
        BS = max(20, min(2000, 30_000_000 // (ns * 2 * 3 ** (a - 1))))
        for c0 in range(0, len(arr), BS):
            res = arr[c0:c0 + BS]; M = len(res)
            oks = []; vals = []
            same = np.full(M, ns, dtype=np.int64); other = np.zeros(M, dtype=np.int64)
            for i in range(a):
                co = np.matmul(S[None, :, :], Vs[i][res])              # (M, ns, phi)
                ok = ~np.any(co[:, :, 1:] != 0, axis=2); val = -co[:, :, 0]
                new = ok & (val != v1[None, :])
                for q in range(i): new &= ~(oks[q] & (vals[q] == val))
                par = ((val - r) % 2 == 0)
                same += (new & par).sum(axis=1); other += (new & ~par).sum(axis=1)
                oks.append(ok); vals.append(val)
            bad = (6 * same >= 7 * ns) | (2 * other > ns)
            if bad.any():
                fails += int(bad.sum())
                for m in np.nonzero(bad)[0][:5]:
                    print("FAILURE", L, res[m].tolist(), F(int(same[m]), ns), F(int(other[m]), ns), flush=True)
            m = int(same.argmax())
            if same[m] > best_s[0]: best_s = (int(same[m]), res[m].tolist())
            m = int(other.argmax())
            if other[m] > best_o[0]: best_o = (int(other[m]), res[m].tolist())
            n_eq_o += int((2 * other == ns).sum())
    print(f"Z_{L} r={r}: {total} multisets, {canon} orbits under units computed, failures {fails}; "
          f"largest K_same = {F(best_s[0], ns)} = {best_s[0]/ns:.6f} at {best_s[1]} (7/6 - it = {float(F(7,6)-F(best_s[0], ns)):.6f}); "
          f"largest K_other = {F(best_o[0], ns)} at {best_o[1]} (orbits with K_other = 1/2: {n_eq_o}); {time.time()-t0:.0f}s", flush=True)
