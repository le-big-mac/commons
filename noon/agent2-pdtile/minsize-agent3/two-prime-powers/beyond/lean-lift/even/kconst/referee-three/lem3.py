"""Referee: the lemmas of section 3 of the text and the inequality (I) with the TRUE probabilities, by exhaustion.

For every multiset B of n elements of Z_(3^b) that contains 0 (translation and multiplication by a unit change
neither flatness nor the sum; one multiset from each orbit under units is computed), all 2^n signings:
the set of levels 1..b at which B is flat (from the definition: Q_B(zeta_i) = 0 in the power basis), and sigma.
Checks, in exact integers:
  X(B) <= xi(n)  [(X6): 0 for n = 2, 4; only 0 or 1/32 for n = 6; quoted: 1/32 for n = 8, 309/8192 from 10];
  (D1) at a level i <= delta(B): flat iff sigma = 0;  Lemma 4 / (D2): h(B) <= min(1/4, c_n), z(B) <= 1/4 if B branches at the root;
and for every pair of the distinct (levels, sigma)-tables of even sizes n1 <= n2 (the two top classes B_1, B_2):
  P(Z) <= c1 c2 + xi1 xi2;  Lemma 5: P(G) <= max(h1 xi2 + xi1 c2, c1 xi2 + xi1 h2) + xi1 xi2;
  the true left side of (I), e(n1,n2) + (1/6) P(Z) + (7/6) P(Y_e), against Phi(n1, n2) and against 1/6.
usage: lem3.py b n1,n2,...   (even sizes)"""
import sys, itertools, time
from fractions import Fraction as F
from math import comb
import numpy as np
from kk import pp_vec

b = int(sys.argv[1]); sizes = [int(x) for x in sys.argv[2].split(',')]; L = 3 ** b; NM = max(sizes)
units = [u for u in range(1, L) if u % 3]
Vs = [np.stack([pp_vec(3, i, x) for x in range(L)], axis=0).astype(np.int16) for i in range(1, b + 1)]
def c(n): return F(comb(n, n // 2), 2 ** n)
def Pn(n, w): return F(comb(n, (n + w) // 2), 2 ** n) if (n + w) % 2 == 0 and abs(w) <= n else F(0)
def e(n1, n2): return sum(Pn(n1, w) * Pn(n2, w) for w in range(-n1, n1 + 1) if w != 0)
def xi(n): return F(0) if n <= 4 else (F(1, 32) if n <= 8 else F(309, 8192))
def hh(n): return min(F(1, 4), c(n))
def Phi(n1, n2):
    c1, c2, x1, x2, h1, h2 = c(n1), c(n2), xi(n1), xi(n2), hh(n1), hh(n2)
    return e(n1, n2) + F(1, 6) * (c1 * c2 + x1 * x2) + F(7, 6) * (max(h1 * x2 + x1 * c2, c1 * x2 + x1 * h2) + x1 * x2)

NMASK = 1 << b; NSIG = NM + 1                      # sigma index (sigma + NM)/2 on a common grid
tables = {}
for n in sizes:
    t0 = time.time()
    ns = 1 << n; j = np.arange(ns)
    S = np.stack([1 - 2 * ((j >> i) & 1) for i in range(n)], axis=1).astype(np.int16)
    sig = S.sum(axis=1).astype(np.int64); sidx = (sig + NM) // 2
    pw = (L ** np.arange(n - 1, -1, -1)).astype(np.int64)
    K = NMASK * NSIG
    uniq = {}; total = 0; orbits = 0; fails = 0; maxX = 0; Xvals = set(); maxz_branch = 0; maxh = 0
    it = itertools.combinations_with_replacement(range(L), n - 1)
    while True:
        chunk = list(itertools.islice(it, 200000))
        if not chunk: break
        arr = np.zeros((len(chunk), n), dtype=np.int64); arr[:, 1:] = np.array(chunk, dtype=np.int64).reshape(len(chunk), n - 1)
        total += len(arr)
        key = arr @ pw; keep = np.ones(len(arr), dtype=bool)
        for u in units[1:]:
            keep &= key <= (np.sort((arr * u) % L, axis=1) @ pw)
        arr = arr[keep]; orbits += len(arr)
        BS = max(20, min(2000, 20_000_000 // (ns * 2 * 3 ** (b - 1))))
        for c0 in range(0, len(arr), BS):
            res = arr[c0:c0 + BS]; M = len(res)
            mask = np.zeros((M, ns), dtype=np.int64)
            for i in range(b):
                co = np.matmul(S[None, :, :], Vs[i][res])
                mask |= (~np.any(co != 0, axis=2)).astype(np.int64) << i
            # delta: the largest d <= b with all elements = 0 mod 3^d (0 is an element)
            delta = np.zeros(M, dtype=np.int64)
            for d in range(1, b + 1): delta[np.all(res % (3 ** d) == 0, axis=1)] = d
            # (D1)
            for i in range(b):
                rows = delta > i
                if rows.any():
                    fl = (mask[rows] >> i) & 1
                    if not np.array_equal(fl == 1, np.broadcast_to(sig == 0, fl.shape)): fails += 1; print("FAIL D1", res[rows][0].tolist())
            keyv = mask * NSIG + sidx[None, :]
            hist = np.zeros((M, K), dtype=np.int64)
            np.add.at(hist, (np.repeat(np.arange(M), ns), keyv.ravel()), 1)
            H3 = hist.reshape(M, NMASK, NSIG)
            U = H3[:, 1:, :].sum(axis=1)                       # flat at some level, by sigma
            z = U[:, NM // 2]; X = U.sum(axis=1) - z
            # h(B): flat at some level > delta and sigma = 0
            hm = np.zeros(M, dtype=np.int64)
            for m in range(1, NMASK):
                hm += np.where((m >> delta) != 0, H3[:, m, NM // 2], 0)
            bad = (X * xi(n).denominator > xi(n).numerator * ns) | (4 * hm > ns) | (hm * c(n).denominator > c(n).numerator * ns) | ((delta == 0) & (4 * z > ns))
            if bad.any():
                fails += int(bad.sum()); print("FAIL bound", n, res[np.nonzero(bad)[0][0]].tolist(), flush=True)
            maxX = max(maxX, int(X.max())); Xvals |= set(np.unique(X).tolist()); maxh = max(maxh, int(hm.max()))
            if (delta == 0).any(): maxz_branch = max(maxz_branch, int(z[delta == 0].max()))
            for row, ex in zip(*np.unique(hist, axis=0, return_index=True)):
                kb = row.tobytes()
                if kb not in uniq: uniq[kb] = (row.reshape(NMASK, NSIG).copy(), res[ex].tolist())
    tables[n] = list(uniq.values())
    print(f"Z_{L} n={n}: {total} multisets containing 0, {orbits} orbits computed, failures {fails}; largest X = {F(maxX, ns)} (xi(n) = {xi(n)}); "
          f"values of X: {sorted(str(F(x, ns)) for x in Xvals)[:12]}{' ...' if len(Xvals) > 12 else ''}; largest z with a branching root = {F(maxz_branch, ns)}; "
          f"largest h = {F(maxh, ns)} (min(1/4, c_n) = {hh(n)}); distinct tables {len(tables[n])}; {time.time()-t0:.0f}s", flush=True)

# pairs of tables
Cm = np.array([[1 if (m1 & m2) else 0 for m2 in range(NMASK)] for m1 in range(NMASK)], dtype=np.int64)
print("pairs (n1, n2): tables; largest P(Z) against c1c2 + xi1xi2; largest P(G) against Lemma 5; largest true left side of (I) against Phi and 1/6")
for i1, n1 in enumerate(sizes):
    for n2 in sizes[i1:]:
        T1 = np.stack([t[0] for t in tables[n1]]); T2 = np.stack([t[0] for t in tables[n2]])
        N1, N2 = len(T1), len(T2); tot = 1 << (n1 + n2)
        T1C = np.einsum('ims,mn->ins', T1, Cm)
        PJ = T1C.sum(axis=2) @ T2.sum(axis=2).T
        PZ = T1C.reshape(N1, -1) @ T2[:, :, ::-1].reshape(N2, -1).T
        P00 = T1C[:, :, NM // 2] @ T2[:, :, NM // 2].T
        PG = PJ - P00; PYe = PJ - PZ
        bz = c(n1) * c(n2) + xi(n1) * xi(n2)
        b5 = max(hh(n1) * xi(n2) + xi(n1) * c(n2), c(n1) * xi(n2) + xi(n1) * hh(n2)) + xi(n1) * xi(n2)
        lhs6 = PZ + 7 * PYe                                   # 6 * tot * ((1/6) P(Z) + (7/6) P(Y_e))
        mz = F(int(PZ.max()), tot); mg = F(int(PG.max()), tot)
        k = int(lhs6.argmax()); a, bb = divmod(k, N2)
        ml = e(n1, n2) + F(int(lhs6.max()), 6 * tot); ph = Phi(n1, n2)
        flag = "" if (mz <= bz and mg <= b5 and ml <= ph and ml <= F(1, 6)) else "  FAILURE"
        print(f"({n1},{n2}): {N1} x {N2}; P(Z) {mz} <= {bz}: {mz <= bz}; P(G) {mg} <= {b5}: {mg <= b5}" + (f" (ratio {float(mg/b5):.4f})" if b5 else "")
              + f"; (I) {ml} = {float(ml):.6f} <= Phi = {float(ph):.6f}: {ml <= ph}, 1/6 - (I) = {float(F(1,6)-ml):.6f}, at B1 = {tables[n1][a][1]}, B2 = {tables[n2][bb][1]}{flag}", flush=True)
