"""Referee's own library (written from the definitions of w1/result.md section 0, not from the author's code).
Exact flatness of every signing of a multiset B on Z_M at every divisor d of M:
sum_b eps_b X^(b mod d) reduced modulo Phi_d over the integers; flat iff the remainder is 0."""
import numpy as np
from math import comb
from fractions import Fraction as Fr

def divisors(M): return [d for d in range(1, M + 1) if M % d == 0]

def pdiv(num, den):
    num = list(num); q = [0] * (len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        c = num[i + len(den) - 1]; q[i] = c
        for j, dj in enumerate(den): num[i + j] -= c * dj
    assert all(v == 0 for v in num), 'not exact'
    return q

_cy = {}
def cyclo(d):
    if d not in _cy:
        p = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d: p = pdiv(p, cyclo(e))
        _cy[d] = p
    return _cy[d]

def redtable(d):
    phi = cyclo(d); k = len(phi) - 1
    cur = [1] + [0] * (k - 1); rows = []
    for y in range(d):
        rows.append(list(cur))
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(k): cur[j] -= top * phi[j]
    return np.array(rows, dtype=np.int16)

def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k

class Mod:
    def __init__(self, M):
        assert M % 2 == 1
        self.M = M; self.divs = divisors(M); self.a = v3(M)
        blocks = []; self.sl = {}; pos = 0
        for d in self.divs:
            t = redtable(d); self.sl[d] = (pos, pos + t.shape[1]); pos += t.shape[1]
            blocks.append(t[np.arange(M) % d])
        self.tab = np.concatenate(blocks, axis=1)          # M x M
        self.d3 = [d for d in self.divs if d % 3 == 0]
        self.dn = [d for d in self.divs if d % 3 != 0 and d > 1]

_E = {}
def signs(n):
    if n not in _E:
        idx = np.arange(2 ** n)[:, None]
        _E[n] = (1 - 2 * ((idx >> np.arange(n)[None, :]) & 1)).astype(np.int16)
    return _E[n]

def analyse(Bs, mod, want_hist=False):
    """Bs: K x n integer array (rows = multisets on Z_M). Returns counts over the 2^n signings, per multiset."""
    Bs = np.asarray(Bs) % mod.M; K, n = Bs.shape; E = signs(n); a = mod.a
    W = mod.tab[Bs]                                   # K x n x M
    V = np.matmul(E[None, :, :], W)                   # K x 2^n x M
    flat = {}
    for d in mod.divs:
        lo, hi = mod.sl[d]; flat[d] = (V[:, :, lo:hi] == 0).all(axis=2)
    sig = E.sum(axis=1); s0 = (sig == 0)
    assert (flat[1] == s0[None, :]).all()
    delta = np.zeros(K, dtype=int)
    for j in range(1, a + 1):
        same = ((Bs % 3 ** j) == (Bs[:, :1] % 3 ** j)).all(axis=1)
        delta = np.where(same & (delta == j - 1), j, delta)
    F = np.zeros((K, 2 ** n), bool); N = np.zeros((K, 2 ** n), bool); H = np.zeros((K, 2 ** n), bool)
    anyf = np.zeros((K, 2 ** n), bool)
    for d in mod.divs:
        anyf |= flat[d]
        if d % 3 == 0:
            F |= flat[d]
            H |= flat[d] & (v3(d) > delta)[:, None]
        elif d > 1: N |= flat[d]
    ns0 = ~s0[None, :]
    out = dict(n=n, delta=delta,
               x=(F & ns0).sum(1), z=(F & s0[None, :]).sum(1), y=(N & ns0).sum(1),
               h=(H & s0[None, :]).sum(1), chi=(H & ns0).sum(1), xbar=(anyf & ns0).sum(1),
               bad=anyf.sum(1), c=comb(n, n // 2) if n % 2 == 0 else 0)
    # Lemma A, level by level: d = 3^i m, i <= delta: flat at d iff flat at m
    okA = np.ones(K, bool)
    for d in mod.d3:
        i = v3(d); m = d // 3 ** i
        diff = (flat[d] != flat[m]).any(axis=1)
        okA &= ~(diff & (delta >= i))
    # decomposition of F
    dec1 = (F == (s0[None, :] | N | H)).all(axis=1)
    dec0 = (F == H).all(axis=1)
    okA &= np.where(delta >= 1, dec1, dec0)
    if n % 2 == 0: okA &= np.where(delta >= 1, out['z'] == out['c'], out['z'] == out['h'])
    out['okA'] = okA
    # class sizes modulo 3^(delta+1) inside the class modulo 3^delta (only meaningful if delta < a)
    r = np.zeros((K, 3), dtype=int)
    for k in range(K):
        dl = delta[k]
        if dl < a:
            t = (Bs[k] % 3 ** (dl + 1)) // 3 ** dl
            r[k] = np.bincount(t, minlength=3)
    out['r'] = r
    if want_hist:
        code = np.zeros((K, 2 ** n), dtype=np.int64)
        for j, d in enumerate(mod.d3): code |= flat[d].astype(np.int64) << j
        code |= (s0[None, :].astype(np.int64)) << len(mod.d3)
        L = 2 ** (len(mod.d3) + 1)
        out['hist'] = np.stack([np.bincount(code[k], minlength=L) for k in range(K)])
    out['flat'] = flat; out['F'] = F; out['s0'] = s0
    return out

def gmats(mod):
    nd = len(mod.d3); L = 2 ** (nd + 1)
    G = np.zeros((L, L), dtype=np.int64); Z = np.zeros((L, L), dtype=np.int64)
    for c1 in range(L):
        for c2 in range(L):
            m1, z1 = c1 & (2 ** nd - 1), c1 >> nd; m2, z2 = c2 & (2 ** nd - 1), c2 >> nd
            if m1 & m2:
                if z1 and z2: Z[c1, c2] = 1
                else: G[c1, c2] = 1
    return G, Z

def cfr(r): return Fr(comb(r, r // 2), 2 ** r)
# bounds bb for beta, as the text uses them (upper variant: 47/128 for even r >= 10)
BBsmall = {0: Fr(1), 1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128),
           9: Fr(55, 256), 11: Fr(105, 512), 13: Fr(831, 4096)}
XBAR = {10: Fr(17, 256), 12: Fr(63, 1024), 14: Fr(289, 4096), 16: Fr(631, 8192), 18: Fr(10659, 131072),
        20: Fr(24421, 262144), 22: Fr(96611, 1048576), 24: Fr(812941, 8388608)}
def bb(r, variant='text'):
    if r in BBsmall: return BBsmall[r]
    if r % 2: return Fr(1, 4)
    if variant == 'text' and r in XBAR: return min(cfr(r) + XBAR[r], Fr(47, 128))
    return Fr(47, 128)
