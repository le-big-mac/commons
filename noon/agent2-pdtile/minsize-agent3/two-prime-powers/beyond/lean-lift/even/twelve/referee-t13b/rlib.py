"""Referee (part b): exact counts from the definition, written from the texts' definitions (no code of the author's).

"Bad at d": sum_b eps_b zeta^b = 0 for zeta a primitive d-th root of unity.  Method A (fast, exact): let l be a prime
with l = 1 (mod n), l > 13.  alpha = sum eps_b zeta_d^b in Z[zeta_d] is 0 iff its image is 0 in F_l under ALL phi(d)
homomorphisms zeta_d -> g (g of order d in F_l): if all images vanish, alpha lies in every prime above l, so in l*Z[zeta_d]
(l is unramified), and alpha != 0 would give |Norm| >= l^phi(d) > 13^phi(d) >= |Norm|.  One root is used as a sieve, then
every candidate signing is verified at all phi(d) roots.  Method B (slow, for comparison): the polynomial
sum eps_b X^(b mod d) reduced modulo the cyclotomic polynomial Phi_d(X) over the integers."""
import numpy as np
from math import gcd
from fractions import Fraction as F
from math import comb

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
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

_E = {}
def signs(m):
    """all signings with first sign +, int64 matrix 2^(m-1) x m; row index r: sign of element t (t >= 1) is - iff bit t-1 of r"""
    if m not in _E:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        A = np.ones((len(idx), m), dtype=np.int64)
        A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
        _E[m] = A
    return _E[m]

class Mod:
    def __init__(self, n):
        assert n % 2 == 1
        self.n = n; self.f = factor(n); self.primes = sorted(self.f)
        self.divs = [d for d in range(1, n + 1) if n % d == 0]
        k = (1 << 40) // n + 1
        while not is_prime(k * n + 1): k += 1
        self.l = l = k * n + 1
        h = 2
        while True:
            g = pow(h, (l - 1) // n, l)
            if all(pow(g, n // p, l) != 1 for p in self.f): break
            h += 1
        assert pow(g, n, l) == 1
        pw = [1] * n
        for r in range(1, n): pw[r] = pw[r - 1] * g % l
        self.pw = np.array(pw, dtype=np.int64)
        self.units = {d: np.array([k for k in range(1, d) if gcd(k, d) == 1], dtype=np.int64) for d in self.divs if d > 1}
        # the divisors of L_(q,i): largest prime q, q^i || d ; the powers of 3
        self.Ldivs = {}
        for d in self.divs:
            if d == 1: continue
            q = max(factor(d)); self.Ldivs.setdefault((q, vp(d, q)), []).append(d)
    def bad(self, B, divs=None):
        """dict d -> boolean vector over the signings with first sign +: bad at d (every divisor d of n, or those given)"""
        m = len(B); E = signs(m); Bn = np.array(B, dtype=np.int64) % self.n; out = {}; l = self.l; n = self.n
        for d in (divs or self.divs):
            if d == 1: out[1] = (E.sum(1) == 0); continue
            c = n // d
            s = E @ self.pw[(c * Bn) % n]
            cand = np.nonzero(s % l == 0)[0]
            res = np.zeros(len(E), bool)
            if len(cand):
                ks = self.units[d]
                V = self.pw[((c * ks)[:, None] * Bn[None, :]) % n]      # phi(d) x m
                ok = np.ones(len(cand), bool)
                for a in range(0, len(ks), 512):
                    ok &= ~np.any((E[cand] @ V[a:a + 512].T) % l, axis=1)
                res[cand[ok]] = True
            out[d] = res
        return out

# ---------------- Method B
_phi = {}
def cyclo(d):
    """Phi_d as a list of Python integers, lowest degree first"""
    if d in _phi: return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            den = cyclo(e); q = [0] * (len(num) - len(den) + 1); num = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = num[i + len(den) - 1] // den[-1]
                for j, cj in enumerate(den): num[i + j] -= q[i] * cj
            assert not any(num)
            num = q
    _phi[d] = num
    return num
def bad_slow(B, n, d):
    """boolean vector over the signings with first sign +: bad at d, by reduction modulo Phi_d over the integers"""
    m = len(B); E = signs(m)
    if d == 1: return E.sum(1) == 0
    ph = np.array(cyclo(d), dtype=np.int64); deg = len(ph) - 1
    need = sorted(set(b % d for b in B)); vec = {}
    cur = np.zeros(deg, dtype=np.int64); cur[0] = 1 if deg > 0 else 0
    r = 0; top = max(need)
    while True:
        if r in need: vec[r] = cur.copy()
        if r == top: break
        lead = cur[-1]
        cur = np.concatenate(([0], cur[:-1])) - lead * ph[:-1]        # times X, minus lead * (Phi_d - X^deg)
        r += 1
    Mt = np.array([vec[b % d] for b in B], dtype=np.int64)            # m x deg
    ok = np.ones(len(E), bool)
    for a in range(0, deg, 256):
        ok &= ~np.any(E @ Mt[:, a:a + 256], axis=1)
    return ok

# ---------------- structures, from the definitions of the third text (section 1) and of the first text
def classes(B, idx, mod):
    cl = {}
    for i in idx: cl.setdefault(B[i] % mod, []).append(i)
    return cl
def split3(B, n):
    """sizes (largest first) of the classes modulo 3^j at the first level j where B meets more than one class; (m,) if never"""
    for j in range(1, vp(n, 3) + 1):
        cl = classes(B, range(len(B)), 3 ** j)
        if len(cl) > 1: return tuple(sorted((len(v) for v in cl.values()), reverse=True))
    return (len(B),)
def fullgroups(B, n, q):
    """dict level i -> list of (sizes largest first, R, subclasses as lists of indices largest first) over the full groups"""
    out = {}; m = len(B)
    for i in range(1, vp(n, q) + 1):
        fl = []
        for g in classes(B, range(m), q ** (i - 1)).values():
            sub = classes(B, g, q ** i)
            if len(sub) == q:
                ps = sorted(sub.values(), key=lambda v: -len(v))
                fl.append((tuple(len(v) for v in ps), m - len(g), ps))
        if fl: out[i] = fl
    return out

# ---------------- the numbers (rtab.py prints and compares them; here for the assertions)
def c(r): return F(comb(r, r // 2), 2 ** r) if r % 2 == 0 else F(0)
def P(r, v):
    if abs(v) > r or (r + v) % 2: return F(0)
    return F(comb(r, (r + v) // 2), 2 ** r)
E3 = {1: F(0), 2: F(0)}
def parts(total, k, mx=None):
    if mx is None: mx = total
    if k == 0:
        if total == 0: yield ()
        return
    for a in range(min(mx, total - k + 1), 0, -1):
        for rest in parts(total - a, k - 1, a): yield (a,) + rest
def term(s):
    if len(s) == 1: return F(0)
    if len(s) == 2:
        a, b = s
        if a in (3, 5) and b in (3, 5): return E3[a] * E3[b] / 2
        return c(a) * E3[b] + c(b) * E3[a] + E3[a] * E3[b]
    g = sum(P(s[0], v) * P(s[1], v) * P(s[2], v) for v in range(-40, 41) if v != 0)
    pr = F(1); pc = F(1)
    for r in s: pr *= c(r) + E3[r]; pc *= c(r)
    return g + pr - pc
for _m in range(3, 13): E3[_m] = max(term(s) for k in (2, 3) for s in parts(_m, k))
BB = {1: F(0), 2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128),
      9: F(25, 128), 10: F(83, 256), 11: F(235, 1024), 12: F(615, 2048)}
NOS = {((5, 2, 2, 2, 2), 0): 224, ((4, 3, 2, 2, 2), 0): 384, ((3, 3, 3, 2, 2), 0): 160, ((3, 2, 2, 2, 2), 2): 80,
       ((2, 2, 2, 2, 2), 3): 136, ((4, 2, 2, 2, 2), 1): 0, ((3, 3, 2, 2, 2), 1): 0}
def lamF(sizes, R):
    """Lemma F's number (signings of 8192) for one live level of q >= 5, thirteen elements"""
    if 1 not in sizes: return NOS[(tuple(sizes), R)]
    if R == 1: return 0
    k = sum(1 for r in sizes if r == 1); f = F(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: f *= BB[r + 1]
    v = f * (F(1, 2) if R >= 2 else 1) * 8192
    return v            # a Fraction; compared exactly

def crt(res, mods):
    x = 0; n = 1
    for r, mo in zip(res, mods):
        t = ((r - x) * pow(n, -1, mo)) % mo
        x += n * t; n *= mo
    return x
