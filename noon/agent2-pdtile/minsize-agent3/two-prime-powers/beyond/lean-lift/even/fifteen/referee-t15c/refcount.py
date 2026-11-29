"""Referee's exact counter, written from the definition.
A signing eps of B (elements of Z_n) is bad at d | n iff sum_b eps_b zeta^b = 0 at the primitive d-th roots zeta,
that is iff Phi_d divides P(X) = sum_b eps_b X^(b mod d).  Since X^d - 1 = prod_{k | d} Phi_k and
Q_d(X) = prod_{p | d, p prime} (X^(d/p) - 1) is divisible by every Phi_k, k | d, k < d, and prime to Phi_d:
        Phi_d | P   iff   P * Q_d = 0 in Z[X]/(X^d - 1).
Multiplication by X^(d/p) - 1 there is 'cyclic shift by d/p, minus the vector'.  All arithmetic is in integers
(held in float64, all values far below 2^53).  A random integer projection only PRE-selects candidates
(bad => projection 0 always); every candidate is then verified with the whole integer vector."""
import numpy as np
def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n):
    ds = [1]
    for p, a in factor(n).items(): ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)
def vp(d, p):
    k = 0
    while d % p == 0: d //= p; k += 1
    return k
class Eng:
    def __init__(self, m, seed=1):
        self.m = m; self.H = 1 << (m - 1); idx = np.arange(self.H)
        E = np.ones((self.H, m))
        for k in range(1, m): E[:, k] = 1 - 2 * ((idx >> (k - 1)) & 1)
        self.E = E; self.rng = np.random.default_rng(seed); self.tab = None
    def table(self, n):
        if self.tab is None or len(self.tab) < n: self.tab = self.rng.integers(1, 1 << 28, size=n).astype(np.float64)
        return self.tab
    def shifts(self, d):
        ps = list(factor(d)); k = len(ps); out = []
        for mask in range(1 << k):
            sh = 0; cnt = 0
            for i in range(k):
                if mask >> i & 1: sh += d // ps[i]; cnt += 1
            out.append((sh % d, -1 if (k - cnt) % 2 else 1))
        return out
    def badvec(self, B, d, n):
        """boolean vector over the signings with first sign +: bad at d"""
        Bd = np.array(B, dtype=np.int64) % d; tab = self.table(n); sh = self.shifts(d)
        w = np.zeros(self.m)
        for s, sg in sh: w += sg * tab[(Bd + s) % d]
        t = self.E @ w
        cand = np.nonzero(t == 0)[0]; out = np.zeros(self.H, bool)
        if cand.size == 0: return out
        col = {}; rows = []
        for s, sg in sh:
            for i in range(self.m):
                c = col.setdefault(int((Bd[i] + s) % d), len(col)); rows.append((i, c, sg))
        V = np.zeros((self.m, len(col)))
        for i, c, sg in rows: V[i, c] += sg
        ok = ~((self.E[cand] @ V) != 0).any(axis=1)
        out[cand[ok]] = True
        return out
    def allbad(self, B, n):
        return {d: self.badvec(B, d, n) for d in divisors(n)}
def split3(B, n):
    """(j0, sizes in falling order, list of classes as index lists); j0 None if B never splits modulo the powers of 3 dividing n"""
    a = vp(n, 3)
    for j in range(1, a + 1):
        cl = {}
        for i, x in enumerate(B): cl.setdefault(x % 3 ** j, []).append(i)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda v: -len(v)); return j, tuple(len(v) for v in parts), parts
    return None, (len(B),), [list(range(len(B)))]
def analyse(eng, B, n):
    """split, |N|, |II|, |III|, |Bad| (numbers of signings, both signs), and the check 'below the split: bad at 3^j e => bad at e'"""
    bv = eng.allbad(B, n); j0, split, parts = split3(B, n); H = eng.H
    N = np.zeros(H, bool); II = np.zeros(H, bool); III = np.zeros(H, bool); below_ok = True
    for d, v in bv.items():
        j = vp(d, 3)
        if j == 0: N |= v
        elif j0 is None or j < j0:
            if (v & ~bv[d // 3 ** j]).any(): below_ok = False
        elif j == j0: II |= v
        else: III |= v
    tot = N | II | III
    for d, v in bv.items():
        if (v & ~tot).any(): below_ok = False
    return split, 2 * int(N.sum()), 2 * int(II.sum()), 2 * int(III.sum()), 2 * int(tot.sum()), below_ok, bv
