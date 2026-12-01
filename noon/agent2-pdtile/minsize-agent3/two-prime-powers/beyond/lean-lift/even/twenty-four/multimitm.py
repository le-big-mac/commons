"""agent3, 1 December 2026.  A fast count of the bad signings of ANY multiset on an odd modulus N, given as a list of
elements: equal elements are gathered into one variable (a residue with mu elements has the sum t = -mu, -mu+2, ..., mu
of its signs, in C(mu, (mu+t)/2) ways), the variables are met in the middle, and a signed sum is tested modulo one
prime P = 1 mod N at an element of each order d | N.  A signing that is bad at d passes the test, so the number
returned is AT LEAST the number of bad signings; what matters is recounted exactly (exactmulti.py).
It is pairsmitm.py with the variables of exactmulti.py; the prime is near 2^55, so that sums of eight terms of weight
up to 16 stay below 2^63.   Use: C = Counter(N); C.count(list of elements)."""
import numpy as np
from math import comb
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
        self.G = G; self.DIV = [d for d in divisors(N) if d > 1]; self.SCALE = np.array([N // d for d in self.DIV], dtype=np.int64); self.cache = {}
    def tables(self, mus):
        key = tuple(mus)
        if key not in self.cache:
            T = np.zeros((1, 0), dtype=np.int64); w = np.ones(1, dtype=np.int64)
            for mu in mus:
                vals = np.arange(-mu, mu + 1, 2, dtype=np.int64); wt = np.array([comb(mu, (mu + int(t)) // 2) for t in vals], dtype=np.int64)
                T = np.concatenate([np.repeat(T, len(vals), axis=0), np.tile(vals, len(T))[:, None]], axis=1); w = np.repeat(w, len(vals)) * np.tile(wt, len(w))
            self.cache[key] = (T, w, T.sum(axis=1))
        return self.cache[key]
    def count(self, B, by_divisor=False):
        items = {}
        for b in B: items[b % self.N] = items.get(b % self.N, 0) + 1
        items = sorted(items.items(), key=lambda x: (-x[1], x[0])); assert max(mu for b, mu in items) <= 16
        # two halves with about the same number of rows: the variables dealt out by size, largest first
        left, right, nl, nr = [], [], 1, 1
        for b, mu in items:
            if nl <= nr: left.append((b, mu)); nl *= mu + 1
            else: right.append((b, mu)); nr *= mu + 1
        T1, w1, s1 = self.tables([mu for b, mu in left]); T2, w2, s2 = self.tables([mu for b, mu in right]); n1, n2 = len(T1), len(T2); P = self.P
        b1 = np.array([b for b, mu in left], dtype=np.int64); b2 = np.array([b for b, mu in right], dtype=np.int64)
        W1 = self.G[(self.SCALE[:, None] * b1[None, :]) % self.N]; W2 = self.G[(self.SCALE[:, None] * b2[None, :]) % self.N]
        L = (W1 @ T1.T) % P; R = (P - (W2 @ T2.T) % P) % P
        bad = ((s2[:, None] + s1[None, :]) == 0).ravel(); first = {}
        if by_divisor: first[1] = int(w2 @ (bad.reshape(n2, n1) @ w1))
        ARY = np.arange(n2, dtype=np.int64)
        for j in range(len(self.DIV)):
            lo = L[j]; order = np.argsort(lo, kind='stable'); ls = lo[order]; t = R[j]
            le = np.searchsorted(ls, t, 'left'); ri = np.searchsorted(ls, t, 'right'); cnt = ri - le; tot = int(cnt.sum())
            if tot:
                ys = np.repeat(ARY, cnt); st = np.repeat(le - (np.cumsum(cnt) - cnt), cnt); xs = order[np.arange(tot) + st]; ix = ys * n1 + xs
                if by_divisor:
                    new = np.unique(ix[~bad[ix]])
                    if len(new): first[self.DIV[j]] = int((w2[new // n1] * w1[new % n1]).sum())
                bad[ix] = True
        total = int(w2 @ (bad.reshape(n2, n1) @ w1))
        return (total, first) if by_divisor else total
