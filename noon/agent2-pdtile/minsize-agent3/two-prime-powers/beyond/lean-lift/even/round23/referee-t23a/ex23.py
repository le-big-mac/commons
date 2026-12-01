# Referee t23a: exact machinery of my own, written from the definitions.
# A multiset B of m elements of Z_n, n = prod p^k[p]; element b is kept by its residues res[p][b] mod p^k[p].
# "Bad at d": sum_b eps_b zeta_d^b = 0.  Exact test through slices: for p^i || d, d = p^i d'', the sum vanishes
# iff in every class modulo p^(i-1) (restricted to the support) the p sums over the classes modulo p^i, taken at a root
# of order d'', are equal (if a subclass is empty: all are 0).  Iterating over the primes of d gives integer linear
# equations row.eps = 0.  These are solved over ALL signings by a split of the elements into two halves.
import numpy as np, itertools, random
from math import comb

class MS:
    def __init__(self, m, k, res):
        self.m = m; self.k = dict(k); self.res = {p: list(r) for p, r in res.items()}
        for p in self.k: assert len(self.res[p]) == m
    def cls(self, p, i):
        pi = p**i
        return [r % pi for r in self.res[p]]
    def groups(self, p, i):
        lo = self.cls(p, i-1); hi = self.cls(p, i); g = {}
        for b in range(self.m):
            g.setdefault(lo[b], {}).setdefault(hi[b], []).append(b)
        return g
    def live(self, p, i):
        return any(len(s) == p for s in self.groups(p, i).values())
    def live_levels(self, p):
        return [i for i in range(1, self.k.get(p, 0)+1) if self.live(p, i)]
    def modulus(self):
        n = 1
        for p, k in self.k.items(): n *= p**k
        return n
    def integers(self):
        n = self.modulus(); out = []
        for b in range(self.m):
            x = 0
            for p, k in self.k.items():
                q = p**k; N = n//q
                x += self.res[p][b]*N*pow(N, -1, q)
            out.append(x % n)
        return n, out

def norm(r):
    for x in r:
        if x > 0: return tuple(r)
        if x < 0: return tuple(-y for y in r)
    return tuple(r)

def conditions(B, dexp):
    """dexp: list of (p, i), i >= 1.  Returns None if no signing is bad at d, else a list of integer rows."""
    m = B.m
    rows = [tuple([1]*m)]
    for p, i in dexp:
        lo = B.cls(p, i-1); hi = B.cls(p, i)
        new = set()
        for c in rows:
            g = {}
            for b in range(m):
                if c[b]: g.setdefault(lo[b], {}).setdefault(hi[b], []).append(b)
            for subs in g.values():
                if len(subs) < p:
                    for els in subs.values():
                        if len(els) == 1: return None      # a unit does not vanish
                        r = [0]*m
                        for b in els: r[b] = c[b]
                        new.add(norm(r))
                else:
                    ks = list(subs.values()); base = ks[0]
                    for els in ks[1:]:
                        r = [0]*m
                        for b in els: r[b] = c[b]
                        for b in base: r[b] = -c[b]
                        new.add(norm(r))
        rows = list(new)
    for r in rows:
        if sum(1 for x in r if x) == 1: return None
    return rows

class Ctx:
    def __init__(self, m, seed=12345):
        self.m = m; self.mL = (m+1)//2; self.mR = m - self.mL
        def sm(k):
            idx = np.arange(1 << k, dtype=np.int64)
            return np.stack([((idx >> j) & 1)*2 - 1 for j in range(k)], axis=1)
        self.SL = sm(self.mL); self.SR = sm(self.mR)
        rs = np.random.RandomState(seed)
        self.h = rs.randint(1, 1 << 36, size=4096).astype(np.int64)

_ctx = {}
def ctx(m):
    if m not in _ctx: _ctx[m] = Ctx(m)
    return _ctx[m]

EMPTY = np.zeros(0, dtype=np.int32)

def solve(rows, m):
    """all signings eps in {+1,-1}^m (bit b set = +1) with row.eps = 0 for every row; exact."""
    c = ctx(m)
    R = np.array(rows, dtype=np.int64)
    if R.shape[0] > 4096: raise RuntimeError('too many rows')
    VL = c.SL @ R[:, :c.mL].T
    VR = c.SR @ R[:, c.mL:].T
    h = c.h[:R.shape[0]]
    kL = VL @ h; kR = -(VR @ h)
    order = np.argsort(kL, kind='stable'); kLs = kL[order]
    lo = np.searchsorted(kLs, kR, 'left'); hi = np.searchsorted(kLs, kR, 'right')
    cnt = hi - lo; tot = int(cnt.sum())
    if tot == 0: return EMPTY
    j = np.repeat(np.arange(len(kR)), cnt)
    start = np.repeat(lo, cnt)
    offs = np.arange(tot) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    i = order[start + offs]
    out = []
    step = max(1, 2000000 // max(1, R.shape[0]))
    for s in range(0, tot, step):
        ii = i[s:s+step]; jj = j[s:s+step]
        ok = ((VL[ii] + VR[jj]) == 0).all(axis=1)
        out.append((ii[ok] | (jj[ok] << c.mL)).astype(np.int32))
    return np.concatenate(out) if out else EMPTY

def bad_at(B, dexp):
    rows = conditions(B, dexp)
    if rows is None: return EMPTY
    if not rows:     # d = 1 handled by caller (rows = [ones]); here no condition left cannot happen
        raise RuntimeError('no rows')
    return solve(rows, B.m)

def divisors(B):
    ps = sorted(B.k)
    for exps in itertools.product(*[range(B.k[p]+1) for p in ps]):
        yield tuple((p, e) for p, e in zip(ps, exps) if e > 0)

def uni(arrs):
    arrs = [a for a in arrs if len(a)]
    if not arrs: return EMPTY
    a = np.sort(np.concatenate(arrs))
    keep = np.ones(len(a), dtype=bool)
    keep[1:] = a[1:] != a[:-1]
    return a[keep]

_mark = {}
def subset(a, b, m=23):
    """is every code of a among the codes of b"""
    if len(a) == 0: return True
    if len(b) == 0: return False
    if m not in _mark: _mark[m] = np.zeros(1 << m, dtype=bool)
    mk = _mark[m]
    mk[b] = True
    ok = bool(mk[a].all())
    mk[b] = False
    return ok

# ---- patterns ----
_pcache = {}
def pats(pos, total):
    """codes over the positions pos whose signs add up to total"""
    k = len(pos)
    if (k + total) % 2 or abs(total) > k: return EMPTY
    ones = (k + total)//2
    key = (k, ones)
    if key not in _pcache:
        idx = np.arange(1 << k, dtype=np.int32)
        pc = np.zeros(1 << k, dtype=np.int8)
        for j in range(k): pc += ((idx >> j) & 1).astype(np.int8)
        _pcache[key] = idx[pc == ones]
    idx = _pcache[key]
    out = np.zeros(len(idx), dtype=np.int32)
    for j, b in enumerate(pos): out |= ((idx >> j) & 1) << b
    return out

def const(pos, sign):
    c = 0
    if sign > 0:
        for b in pos: c |= 1 << b
    return c

def prod(base, parts):
    """base: int code; parts: list of arrays over disjoint positions"""
    cur = np.array([base], dtype=np.int32)
    for a in parts:
        if len(a) == 0: return EMPTY
        cur = (cur[:, None] | a[None, :]).ravel()
    return cur

def sigsum(codes, m):
    pc = np.zeros(len(codes), dtype=np.int64)
    for j in range(m): pc += (codes >> j) & 1
    return 2*pc - m
