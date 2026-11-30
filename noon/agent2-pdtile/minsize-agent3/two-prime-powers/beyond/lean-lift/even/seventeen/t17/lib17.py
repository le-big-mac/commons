"""Exact tools for the thirteen-element text (role T13).  "Bad at d" is decided from the definition: the signed sum
sum eps_b zeta^b is 0 at a primitive d-th root of unity iff its image in the tensor product of the Z[X]/(Phi_{p^a}),
p^a || d, is 0; integer arithmetic only (small integers held in float64 for the matrix product, exact)."""
import numpy as np, random
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

@lru_cache(maxsize=None)
def pvec(p, a, res):
    """image of X^res in Z[X]/(Phi_{p^a}) in the basis X^(r + p^(a-1) t), r < p^(a-1), t < p-1"""
    q = p ** (a - 1); r, t = res % q, res // q
    v = np.zeros((q, p - 1), dtype=np.int64)
    if t < p - 1: v[r, t] = 1
    else: v[r, :] = -1
    return v.reshape(-1)

def Mmat(B, d):
    f = factor(d); rows = []
    for b in B:
        v = np.ones(1, dtype=np.int64)
        for p, a in f.items(): v = np.kron(v, pvec(p, a, b % (p ** a)))
        rows.append(v)
    M = np.array(rows)
    M = M[:, np.any(M != 0, axis=0)]
    if M.shape[1] > 1: M = np.unique(M, axis=1)
    return M

_signs = {}
def signs(m):
    """all signings with first sign +, as a float matrix (2^(m-1) x m)"""
    if m not in _signs:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m)); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _signs[m] = A
    return _signs[m]

def badvecs(B, n, divs=None):
    """dict d -> boolean vector over the signings with first sign + : bad at d"""
    m = len(B); A = signs(m); out = {}
    for d in (divs or divisors(n)):
        if d == 1: out[1] = (A.sum(1) == 0); continue
        M = Mmat(B, d).astype(float); K = M.shape[1]
        if K == 0: out[d] = np.ones(len(A), bool); continue
        k1 = min(K, 6)
        alive = ~np.any(A @ M[:, :k1], axis=1)
        if K > k1:
            ix = np.nonzero(alive)[0]
            if len(ix): alive[ix] = ~np.any(A[ix] @ M[:, k1:], axis=1)
        out[d] = alive
    return out

def classes(B, idx, mod):
    cl = {}
    for i in idx: cl.setdefault(B[i] % mod, []).append(i)
    return cl
def split3(B, n):
    a = vp(n, 3); m = len(B)
    for j in range(1, a + 1):
        cl = classes(B, range(m), 3 ** j)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: -len(c))
            return j, tuple(len(c) for c in parts), parts
    return None, (m,), None
def live(B, n, q):
    """dict level i -> list of full groups (sizes largest first, R, list of subclasses largest first)"""
    out = {}; m = len(B)
    for i in range(1, vp(n, q) + 1):
        fulls = []
        for g in classes(B, range(m), q ** (i - 1)).values():
            sub = classes(B, g, q ** i)
            if len(sub) == q:
                parts = sorted(sub.values(), key=lambda c: -len(c))
                fulls.append((tuple(len(c) for c in parts), m - len(g), parts))
        if fulls: out[i] = fulls
    return out

def c(r): return Fr(comb(r, r // 2), 2 ** r) if r % 2 == 0 else Fr(0)
def P(k, v):
    if k < 0 or abs(v) > k or (k + v) % 2: return Fr(0)
    return Fr(comb(k, (k + v) // 2), 2 ** k)
E3 = {1: Fr(0), 2: Fr(0), 3: Fr(1, 4), 4: Fr(0), 5: Fr(3, 16), 6: Fr(1, 32), 7: Fr(5, 32), 8: Fr(1, 32), 9: Fr(35, 256),
      10: Fr(5, 128), 11: Fr(63, 512), 12: Fr(9, 256)}
def term3(sizes):
    """the term of Proposition 3 (third text) for the class sizes of the 3-split"""
    s = [r for r in sizes if r > 0]
    if len(s) == 1: return Fr(0)
    if len(s) == 2:
        r0, r1 = s
        if r0 in (3, 5) and r1 in (3, 5): return E3[r0] * E3[r1] / 2
        return c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
    g = sum(P(s[0], v) * P(s[1], v) * P(s[2], v) for v in range(-13, 14) if v != 0)
    pr = Fr(1); pc = Fr(1)
    for r in s: pr *= c(r) + E3[r]; pc *= c(r)
    return g + pr - pc

# bounds for fewer elements: third text, Theorem 6 (3..8 exact) and its Remark 6.1 (9..12)
BB = {1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128),
      9: Fr(25, 128), 10: Fr(83, 256), 11: Fr(235, 1024), 12: Fr(615, 2048)}
NOSINGLE = {((5, 2, 2, 2, 2), 0): Fr(112, 4096), ((4, 3, 2, 2, 2), 0): Fr(192, 4096), ((3, 3, 3, 2, 2), 0): Fr(80, 4096),
            ((3, 2, 2, 2, 2), 2): Fr(40, 4096), ((2, 2, 2, 2, 2), 3): Fr(68, 4096),
            ((4, 2, 2, 2, 2), 1): Fr(0), ((3, 3, 2, 2, 2), 1): Fr(0)}
def lam(sizes, R):
    """bound for one live level of q >= 5 with a full group of these sizes and R elements outside (thirteen elements)"""
    if R == 1: return Fr(0)
    k = sum(1 for r in sizes if r == 1)
    if k == 0: return NOSINGLE[(tuple(sizes), R)]
    f = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: f *= BB[r + 1]
    return f * (Fr(1, 2) if R >= 2 else 1)

def partitions(total, parts, maxpart=None):
    """partitions of total into exactly `parts` positive parts, largest first"""
    if maxpart is None: maxpart = total
    if parts == 0:
        if total == 0: yield ()
        return
    for first in range(min(maxpart, total - parts + 1), 0, -1):
        for rest in partitions(total - first, parts - 1, first): yield (first,) + rest

def crt(res, mods):
    x = 0; n = 1
    for r, m in zip(res, mods):
        # x = x mod n, want = r mod m
        t = ((r - x) * pow(n, -1, m)) % m
        x += n * t; n *= m
    return x

def tree_digits(rng, idx, p, a, level, heavy_bias):
    """random tree: returns dict index -> residue mod p^a (digits from `level` on; lower digits 0)"""
    res = {i: 0 for i in idx}
    def rec(group, lev, prob):
        if lev >= a or len(group) <= 1: return
        if rng.random() > prob: 
            rec(group, lev + 1, prob * 0.5); return
        k = len(group)
        mode = rng.random()
        if mode < heavy_bias and k >= p:
            sizes = [k - p + 1] + [1] * (p - 1)
        else:
            nc = rng.choice([p, p, min(p, 2), min(p, 3), rng.randint(1, p)]); nc = max(1, min(nc, k))
            cuts = sorted(rng.sample(range(1, k), nc - 1)) if nc > 1 else []
            sizes = [b - a_ for a_, b in zip([0] + cuts, cuts + [k])]
            if rng.random() < 0.5:
                sizes = sorted(sizes, reverse=True)
                # push weight to the first
                for t in range(1, len(sizes)):
                    while sizes[t] > 1 and rng.random() < 0.5: sizes[t] -= 1; sizes[0] += 1
        g = group[:]; rng.shuffle(g)
        digs = rng.sample(range(p), len(sizes)); pos = 0
        for s, dg in zip(sizes, digs):
            part = g[pos:pos + s]; pos += s
            for i in part: res[i] += dg * p ** lev
            rec(part, lev + 1, prob * 0.35)
    rec(list(idx), level, 1.0)
    return res

def random_tree_multiset(rng, m, n, heavy_bias=0.4):
    f = factor(n); mods = []; cols = []
    for p, a in f.items():
        level = rng.randint(0, a - 1) if rng.random() < 0.7 else 0
        r = tree_digits(rng, range(m), p, a, level, heavy_bias)
        mods.append(p ** a); cols.append(r)
    B = [crt([cols[t][i] for t in range(len(mods))], mods) for i in range(m)]
    sh = rng.randrange(n)
    return [(b + sh) % n for b in B]
