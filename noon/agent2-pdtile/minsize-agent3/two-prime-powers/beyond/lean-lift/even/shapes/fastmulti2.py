"""agent3, 1 December 2026.  (fastmulti2.py: fastmulti.py with the bitmap kept block by block of right rows, so that
thirty-two elements with sixteen single ones are counted in seconds and not in a minute; fastmulti.py is kept as the
first two lists of runs used it.)  A fast count of the bad signings of ANY multiset on an odd modulus N, without the table of
all pairs of rows that multimitm.py keeps (which did not fit into 2 GB for twenty-eight elements with broken pairs).
Equal elements are gathered into one variable (a residue with mu elements has the sum t = -mu, -mu+2, ..., mu of its
signs, in C(mu, (mu+t)/2) ways), the variables are met in the middle, and a signed sum is tested modulo one prime
P = 1 mod N (near 2^55) at an element of each order d | N, d > 1.  The matches outside "sum 0" are gathered as pairs
of rows and counted once each (marked in a bitmap of the pairs of rows when that has at most 2^28 places); "sum 0" is counted from the two halves' sums.  A signing that is bad at d passes the
test, so the number returned is AT LEAST the number of bad signings: what matters is recounted exactly.
Use: C = Counter(N); C.count(list of elements) or C.count(elements, by_divisor=True) -> (total, {least divisor: number})."""
import sys, os
import numpy as np
from math import comb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four'))
from pairsmitm import factor, divisors, is_prime
class Counter:
    def __init__(self, N, bits=55, skip=0):
        assert N % 2 == 1
        self.N = N; self.FAC = factor(N)
        k = (1 << bits) // N + 1; found = 0
        while True:
            if is_prime(k * N + 1):
                if found == skip: break
                found += 1
            k += 1
        self.P = P = k * N + 1
        h = 2
        while True:
            g = pow(h, (P - 1) // N, P)
            if all(pow(g, N // p, P) != 1 for p, a in self.FAC): break
            h += 1
        G = np.empty(N, dtype=np.int64); x = 1
        for i in range(N): G[i] = x; x = x * g % P
        self.G = G; self.DIV = [d for d in divisors(N) if d > 1]; self.SCALE = np.array([N // d for d in self.DIV], dtype=np.int64); self.cache = {}; self.mark = None
    def tables(self, mus):
        key = tuple(mus)
        if key not in self.cache:
            if len(self.cache) > 400: self.cache.clear()
            T = np.zeros((1, 0), dtype=np.int64); w = np.ones(1, dtype=np.int64)
            for mu in mus:
                vals = np.arange(-mu, mu + 1, 2, dtype=np.int64); wt = np.array([comb(mu, (mu + int(t)) // 2) for t in vals], dtype=np.int64)
                T = np.concatenate([np.repeat(T, len(vals), axis=0), np.tile(vals, len(T))[:, None]], axis=1); w = np.repeat(w, len(vals)) * np.tile(wt, len(w))
            self.cache[key] = (np.ascontiguousarray(T.T), w, T.sum(axis=1))
        return self.cache[key]
    def count(self, B, by_divisor=False):
        items = {}
        for b in B: items[b % self.N] = items.get(b % self.N, 0) + 1
        items = sorted(items.items(), key=lambda x: (-x[1], x[0])); assert max(mu for b, mu in items) <= 16
        left, right, nl, nr = [], [], 1, 1
        for b, mu in items:                      # two halves with about the same number of rows
            if nl <= nr: left.append((b, mu)); nl *= mu + 1
            else: right.append((b, mu)); nr *= mu + 1
        T1, w1, s1 = self.tables([mu for b, mu in left]); T2, w2, s2 = self.tables([mu for b, mu in right]); n1, n2 = len(w1), len(w2); P = self.P
        b1 = np.array([b for b, mu in left], dtype=np.int64); b2 = np.array([b for b, mu in right], dtype=np.int64)
        W1 = self.G[(self.SCALE[:, None] * b1[None, :]) % self.N]; W2 = self.G[(self.SCALE[:, None] * b2[None, :]) % self.N]
        L = (W1 @ T1) % P; R = (P - (W2 @ T2) % P) % P
        off = len(B)
        c1 = np.bincount(s1 + off, weights=w1.astype(np.float64), minlength=2 * off + 1); c2 = np.bincount(off - s2, weights=w2.astype(np.float64), minlength=2 * off + 1)
        sum0 = int(round(float(c1 @ c2)))
        if not by_divisor:
            # the pairs of rows that pass the test at some divisor, outside "sum 0", are marked in a bitmap, block by block of
            # right rows (a block times the left rows has at most 2^27 places), and counted once each with their weights
            nd = len(self.DIV); orders = [np.argsort(L[j], kind='stable') for j in range(nd)]; sorted_L = [L[j][orders[j]] for j in range(nd)]
            blk = max(1, (1 << 27) // n1); total = sum0
            if self.mark is None or len(self.mark) < min(n2, blk) * n1: self.mark = np.zeros(min(n2, blk) * n1, dtype=bool)
            for y0 in range(0, n2, blk):
                y1 = min(n2, y0 + blk); nb = y1 - y0; ary = np.arange(nb, dtype=np.int64); s2b = s2[y0:y1]; touched = False
                for j in range(nd):
                    ls = sorted_L[j]; t = R[j][y0:y1]
                    le = np.searchsorted(ls, t, 'left'); ri = np.searchsorted(ls, t, 'right'); cnt = ri - le; tot = int(cnt.sum())
                    if not tot: continue
                    ys = np.repeat(ary, cnt); st = np.repeat(le - (np.cumsum(cnt) - cnt), cnt); xs = orders[j][np.arange(tot) + st]
                    keep = (s1[xs] + s2b[ys]) != 0
                    if not keep.any(): continue
                    self.mark[ys[keep] * n1 + xs[keep]] = True; touched = True
                if touched:
                    allix = np.flatnonzero(self.mark[:nb * n1]); total += int((w2[y0 + allix // n1] * w1[allix % n1]).sum()); self.mark[allix] = False
            return total
        ARY = np.arange(n2, dtype=np.int64); seen = np.zeros(0, dtype=np.int64); first = {1: sum0}
        for j in range(len(self.DIV)):
            lo = L[j]; order = np.argsort(lo, kind='stable'); ls = lo[order]; t = R[j]
            le = np.searchsorted(ls, t, 'left'); ri = np.searchsorted(ls, t, 'right'); cnt = ri - le; tot = int(cnt.sum())
            if not tot: continue
            ys = np.repeat(ARY, cnt); st = np.repeat(le - (np.cumsum(cnt) - cnt), cnt); xs = order[np.arange(tot) + st]
            keep = (s1[xs] + s2[ys]) != 0
            if not keep.any(): continue
            ix = ys[keep] * n1 + xs[keep]
            new = np.setdiff1d(ix, seen)
            if len(new): first[self.DIV[j]] = int((w2[new // n1] * w1[new % n1]).sum()); seen = np.union1d(seen, new)
        return sum0 + sum(v for d, v in first.items() if d > 1), first
