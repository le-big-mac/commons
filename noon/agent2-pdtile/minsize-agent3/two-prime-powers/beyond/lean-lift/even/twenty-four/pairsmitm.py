"""agent3, 1 December 2026.  A fast count of the bad signings of a multiset of K PAIRS of equal elements on an odd
modulus N, by meeting in the middle over the rows t in {-1, 0, 1}^K (a pair with signs ++, --, +- or -+ has the weight
2, -2 or 0, the last in two ways; a row with z zeros stands for 2^z signings).
Test: for a prime P = 1 mod N and an element g of order N modulo P, a signing that is bad at d | N has
sum t_k g^((N/d) b_k) = 0 modulo P.  So the number returned is AT LEAST the number of bad signings (an upper bound of
the true count).  The prime is near 2^58 since 10:55 UTC on 1 December 2026: with the prime near 2^40 that this program
first used, a run of thirty elements (about 10^9 sums tested for one multiset, some 10^4 multisets) met a nonzero sum that
vanished modulo the prime, and the search, which keeps the largest count, kept it (128 signings too many; the exact
recount showed it).  bits=40 gives the old prime.
The test modulo a prime is the one of srch41.py (section 41's reader of the numbers); the rows for pairs are those of
my annealpairs.py; putting the two together, and the halves, is new here.
Use: S = Setup(N, K); S.count(list of K residues)."""
import numpy as np

def factor(n):
    out = []; p = 3
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0: n //= p; a += 1
            out.append((p, a))
        p += 2
    if n > 1: out.append((n, 1))
    return out
def divisors(n):
    ds = [1]
    for p, a in factor(n): ds = [d * p ** i for d in ds for i in range(a + 1)]
    return sorted(ds)
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d = n - 1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def rows(h):
    t = np.zeros((3 ** h, h), dtype=np.int64)
    for i in range(h): t[:, i] = (np.arange(3 ** h) // 3 ** i) % 3 - 1
    return t

class Setup:
    def __init__(self, N, K, skip=0, bits=58):
        assert N % 2 == 1
        self.N, self.K = N, K; self.FAC = factor(N)
        k = (1 << bits) // N + 1; found = 0        # bits = 58: sums of at most eight residues stay below 2^61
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
        self.G = G
        self.DIV = [d for d in divisors(N) if d > 1]
        self.SCALE = np.array([N // d for d in self.DIV], dtype=np.int64)
        self.h1 = K // 2; self.h2 = K - self.h1
        self.T1 = rows(self.h1); self.T2 = rows(self.h2)
        self.w1 = (2 ** (self.T1 == 0).sum(axis=1)).astype(np.int64); self.w2 = (2 ** (self.T2 == 0).sum(axis=1)).astype(np.int64)
        s1 = self.T1.sum(axis=1); s2 = self.T2.sum(axis=1)
        self.F0 = (s2[:, None] + s1[None, :]) == 0                        # [j, i]: the rows of sum 0
        self.n1 = 3 ** self.h1; self.n2 = 3 ** self.h2
        self.ARY = np.arange(self.n2, dtype=np.int64)
        self.sum0 = int(self.w2 @ (self.F0 @ self.w1))
    def count(self, b, by_divisor=False):
        """the number of signings of the K pairs at the residues b that pass the test at some divisor of N (sum 0 included)"""
        b = np.asarray(b, dtype=np.int64); assert len(b) == self.K
        P = self.P
        W = self.G[(self.SCALE[:, None] * b[None, :]) % self.N]            # ndiv x K
        L = (W[:, :self.h1] @ self.T1.T) % P                               # ndiv x 3^h1
        R = (P - (W[:, self.h1:] @ self.T2.T) % P) % P                     # ndiv x 3^h2, the targets
        bad = self.F0.copy().ravel(); n1 = self.n1; first = {}
        for j in range(len(self.DIV)):
            lo = L[j]; order = np.argsort(lo, kind='stable'); ls = lo[order]; t = R[j]
            left = np.searchsorted(ls, t, 'left'); right = np.searchsorted(ls, t, 'right')
            cnt = right - left; tot = int(cnt.sum())
            if tot:
                ys = np.repeat(self.ARY, cnt)
                starts = np.repeat(left - (np.cumsum(cnt) - cnt), cnt)
                xs = order[np.arange(tot) + starts]
                ix = ys * n1 + xs
                if by_divisor:
                    new = ix[~bad[ix]]; new = np.unique(new)
                    if len(new): first[self.DIV[j]] = int((self.w2[new // n1] * self.w1[new % n1]).sum())
                bad[ix] = True
        total = int(self.w2 @ (bad.reshape(self.n2, n1) @ self.w1))
        return (total, first) if by_divisor else total
