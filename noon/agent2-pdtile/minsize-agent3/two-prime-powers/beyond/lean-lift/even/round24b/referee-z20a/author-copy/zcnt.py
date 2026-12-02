"""Z20: exact sets of bad signings of a multiset C of m <= 22 elements of Z_n, n odd, from the definition.
A signing eps is bad at d (d | n) iff sum eps_b X^(b mod d) is divisible by the cyclotomic polynomial Phi_d,
that is iff phi(d) integer linear forms in eps vanish (the coefficients of X^r modulo Phi_d).  All integers; no prime,
no hash, no floating point.  Signing number s: element k has the sign +1 if bit k of s is 0, and -1 if it is 1.
Z(C) (W18's "Setting and words"): bad at some 3^j e (j >= 1, 3 not dividing e) and at no divisor of this e (1 included).
"""
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

_phi = {}
def cyclo(d):
    """Phi_d as a list of integers, lowest degree first."""
    if d in _phi: return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for g in divisors(d):
        if g == d: continue
        den = cyclo(g); q = [0] * (len(num) - len(den) + 1); num = num[:]
        for i in range(len(q) - 1, -1, -1):
            c = num[i + len(den) - 1]            # den is monic
            q[i] = c
            if c:
                for k, a in enumerate(den): num[i + k] -= c * a
        assert not any(num); num = q
    _phi[d] = num
    return num

def forms(B, d):
    """integer matrix F (rows: forms, columns: the elements of B) with: eps bad at d iff F eps = 0."""
    phi = np.array(cyclo(d), dtype=np.int64); deg = len(phi) - 1
    need = sorted(set(b % d for b in B)); top = need[-1]
    vecs = {}; v = np.zeros(deg, dtype=np.int64)
    if deg == 0:      # d = 1: X = 1
        return np.ones((1, len(B)), dtype=np.int64)
    v[0] = 1
    for r in range(top + 1):
        if r in need: vecs[r] = v.copy()
        lead = v[deg - 1]; w = np.zeros(deg, dtype=np.int64); w[1:] = v[:-1]
        if lead: w -= lead * phi[:deg]
        v = w
    F = np.array([vecs[b % d] for b in B], dtype=np.int64).T
    F = F[np.any(F != 0, axis=1)]
    if len(F): F = np.unique(F, axis=0)
    return F

class Signings:
    def __init__(self, m):
        self.m = m; self.N = 1 << m
        self.h = m // 2
        lo = np.arange(1 << self.h); hi = np.arange(1 << (m - self.h))
        self.slo = (1 - 2 * ((lo[:, None] >> np.arange(self.h)) & 1)).astype(np.int64)          # signs of elements 0..h-1
        self.shi = (1 - 2 * ((hi[:, None] >> np.arange(m - self.h)) & 1)).astype(np.int64)
    def bad_at(self, B, d):
        """boolean array over the 2^m signings: bad at d"""
        F = forms(B, d)
        alive = None
        for f in F:
            a = self.slo @ f[:self.h]; b = self.shi @ f[self.h:]
            if alive is None:
                alive = np.flatnonzero((b[:, None] + a[None, :]).ravel() == 0)        # index = hi * 2^h + lo
            else:
                alive = alive[a[alive & ((1 << self.h) - 1)] + b[alive >> self.h] == 0]
            if len(alive) == 0: break
        out = np.zeros(self.N, dtype=bool)
        if alive is None: out[:] = True
        else: out[alive] = True
        return out
    def sums(self):
        a = self.slo.sum(axis=1); b = self.shi.sum(axis=1)
        return (b[:, None] + a[None, :]).ravel()

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k

def analyse(B, n, S=None, want_sets=False):
    """exact: dict with |F_0|, |N'|, |Z|, |Z3| (signings of Z bad at some 3^j, j >= 1), |Z0| (Z bad at no power of 3),
    and the count of Bad outside F_0 and N'.  Also the first witness divisor of each signing of Z0 (the least 3^j e)."""
    m = len(B); S = S or Signings(m)
    bad = {d: S.bad_at(B, d) for d in divisors(n)}
    F0 = bad[1]
    Np = np.zeros(S.N, dtype=bool); P3 = np.zeros(S.N, dtype=bool); B3 = np.zeros(S.N, dtype=bool)
    for d in bad:
        if d % 3: 
            if d > 1: Np |= bad[d]
        else:
            B3 |= bad[d]
            if d == 3 ** v3(d): P3 |= bad[d]
    Np &= ~F0
    Z = np.zeros(S.N, dtype=bool); wit = {}
    for d in sorted(bad):
        j = v3(d)
        if j == 0: continue
        e = d // 3 ** j
        ok = bad[d].copy()
        for g in divisors(e): ok &= ~bad[g]
        new = ok & ~Z
        if new.any(): wit[d] = new
        Z |= ok
    Z3 = Z & P3; Z0 = Z & ~P3
    res = dict(F0=int(F0.sum()), Np=int(Np.sum()), Z=int(Z.sum()), Z3=int(Z3.sum()), Z0=int(Z0.sum()),
               P3=int((P3 & ~F0).sum()), outside=int((B3 & ~F0 & ~Np).sum()),
               allbad=int((B3 | Np | F0).sum()),
               firstwit={d: int((wit[d]).sum()) for d in wit}, firstwit0={d: int((wit[d] & ~P3).sum()) for d in wit if (wit[d] & ~P3).any()})
    if want_sets: res['sets'] = dict(bad=bad, Z=Z, Z0=Z0, P3=P3, F0=F0, Np=Np)
    return res

def crt(res, mods):
    x, M = 0, 1
    for r, q in zip(res, mods):
        while x % q != r % q: x += M
        M *= q
    return x
