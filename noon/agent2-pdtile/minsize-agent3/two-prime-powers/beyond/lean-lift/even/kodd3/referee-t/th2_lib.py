# Referee's own library for Theorem 2 / Theorem 5 of the text under review (written from the definitions).
# g odd squarefree, Z_g = prod Z_p.  A mask is an integer array a of shape (p_1, ..., p_n).
# sum_y a_y w^y (w primitive g-th root) lies in the tensor product of the Q(eta_p); the kernel of
# Q^(Z_p) -> Q(eta_p) is the constants, so  a in K_g  iff  the iterated differences
# (a_x - a_(p-1))_(x < p-1), taken along every axis, vanish.  D(delta_0) is the unit vector at the origin,
# so  "sum = -v"  iff  D(a) vanishes off the origin, and then v = -D(a)[origin].
import itertools, random
from fractions import Fraction as Fr
from math import comb
import numpy as np

def primes_of(g):
    ps = []; m = g; p = 3
    while m > 1:
        if m % p == 0:
            ps.append(p); m //= p; assert m % p != 0
        else:
            p += 2
    return ps

class Z:
    def __init__(self, g):
        self.g = g; self.ps = primes_of(g); self.n = len(self.ps); self.shape = tuple(self.ps)
        self.co = [tuple(b % p for p in self.ps) for b in range(g)]
        self.back = {c: b for b, c in enumerate(self.co)}
        self.prodf = Fr(1)
        for p in self.ps: self.prodf /= 2 ** (p - 2)
    @staticmethod
    def D(a):
        for ax in range(a.ndim):
            m = a.shape[ax]
            a = np.take(a, range(m - 1), axis=ax) - np.take(a, [m - 1], axis=ax)
        return a
    def val(self, a):
        d = np.array(self.D(a)).ravel().copy()
        v = -int(d[0]); d[0] = 0
        if d.any(): return None
        return v
    def newval(self, a):
        v = self.val(a)
        if v is None: return None
        for ax in range(a.ndim):
            w = self.val(a.sum(axis=ax))
            if w is not None and w == v: return None
        return v
    def arr(self, elems, signs):
        a = np.zeros(self.shape, dtype=np.int64)
        for b, e in zip(elems, signs): a[self.co[b % self.g]] += e
        return a

# ---- definition-level check: polynomial arithmetic modulo the cyclotomic polynomial -------------------
def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] += x * y
    return r
def polydivexact(a, b):
    a = a[:]; q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = a[i + len(b) - 1] // b[-1]
        for j, y in enumerate(b): a[i + j] -= q[i] * y
    assert not any(a)
    return q
def mobius(n):
    r = 1; p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    if n > 1: r = -r
    return r
def cyclo(d):
    num = [1]; den = [1]
    for e in range(1, d + 1):
        if d % e == 0:
            mu = mobius(d // e); f = [-1] + [0] * (e - 1) + [1]
            if mu == 1: num = polymul(num, f)
            elif mu == -1: den = polymul(den, f)
    return polydivexact(num, den)
def val_poly(d, elems, signs, _c={}):
    """v_d by the definition: sum eps X^b modulo Phi_d(X) is the constant -v, or None."""
    if d not in _c: _c[d] = cyclo(d)
    phi = _c[d]; a = [0] * d
    for b, e in zip(elems, signs): a[b % d] += e
    for i in range(d - 1, len(phi) - 2, -1):
        c = a[i]
        if c:
            for j, y in enumerate(phi): a[i - (len(phi) - 1) + j] -= c * y
    a = a[:len(phi) - 1]
    if any(a[1:]): return None
    return -a[0]
def newval_poly(g, ps, elems, signs):
    v = val_poly(g, elems, signs)
    if v is None: return None
    for p in ps:
        w = val_poly(g // p, elems, signs)
        if w is not None and w == v: return None
    return v


# ---- the same value test on a sparse mask (dict: coordinate tuple -> integer), for large moduli --------------
def _D_sparse(sup, lens):
    d = {}
    for y, a in sup.items():
        if not a: continue
        opts = [[(yi, 1)] if yi < m - 1 else [(x, -1) for x in range(m - 1)] for yi, m in zip(y, lens)]
        for combo in itertools.product(*opts):
            x = tuple(c[0] for c in combo); sgn = 1
            for c in combo: sgn *= c[1]
            d[x] = d.get(x, 0) + a * sgn
    return d
def val_sparse(sup, lens):
    d = _D_sparse(sup, lens)
    v = -d.pop(tuple([0] * len(lens)), 0)
    if any(d.values()): return None
    return v
def newval_sparse(sup, lens):
    v = val_sparse(sup, lens)
    if v is None: return None
    for ax in range(len(lens)):
        f = {}
        for y, a in sup.items():
            k = y[:ax] + y[ax + 1:]; f[k] = f.get(k, 0) + a
        w = val_sparse(f, lens[:ax] + lens[ax + 1:])
        if w is not None and w == v: return None
    return v

# ---- the mask method ---------------------------------------------------------------------------------
def setup(zz, places):
    cols = []
    for y in places:
        a = np.zeros(zz.shape, dtype=np.int8); a[zz.co[y]] = 1
        cols.append(np.array(zz.D(a)).ravel()[1:])
    M = np.array(cols, dtype=np.int8).T
    M = M[M.any(axis=1)]
    rows = np.unique(M, axis=0) if len(M) else M
    R = [[Fr(int(x)) for x in r] for r in rows]
    m = len(places); piv = []; rr = 0
    for c in range(m):
        pr = None
        for i in range(rr, len(R)):
            if R[i][c] != 0: pr = i; break
        if pr is None: continue
        R[rr], R[pr] = R[pr], R[rr]
        inv = 1 / R[rr][c]; R[rr] = [x * inv for x in R[rr]]
        for i in range(len(R)):
            if i != rr and R[i][c] != 0:
                f = R[i][c]; R[i] = [x - f * y for x, y in zip(R[i], R[rr])]
        piv.append(c); rr += 1
    free = [c for c in range(m) if c not in piv]
    Rf = [[R[i][f] for f in free] for i in range(rr)]
    return piv, free, Rf, {}


def setup_sparse(zz, places):
    """the same linear system as setup(), built from the sparse differences (for large moduli)."""
    m = len(places); rowsd = {}
    org = tuple([0] * zz.n)
    for k, y in enumerate(places):
        for x, c in _D_sparse({zz.co[y]: 1}, zz.shape).items():
            if x == org or not c: continue
            rowsd.setdefault(x, [0] * m)[k] += c
    rows = set(tuple(r) for r in rowsd.values() if any(r))
    R = [[Fr(x) for x in r] for r in rows]
    piv = []; rr = 0
    for c in range(m):
        pr = None
        for i in range(rr, len(R)):
            if R[i][c] != 0: pr = i; break
        if pr is None: continue
        R[rr], R[pr] = R[pr], R[rr]
        inv = 1 / R[rr][c]; R[rr] = [x * inv for x in R[rr]]
        for i in range(len(R)):
            if i != rr and R[i][c] != 0:
                f = R[i][c]; R[i] = [x - f * y for x, y in zip(R[i], R[rr])]
        piv.append(c); rr += 1
    free = [c for c in range(m) if c not in piv]
    Rf = [[R[i][f] for f in free] for i in range(rr)]
    return piv, free, Rf, {}

SPARSE = False
def shares(zz, places, mult, cache, want_masks=False):
    """places: distinct nonzero residues; mult[i] >= 1 elements at places[i].  Elements at the place 0 do not
    matter (they shift every v_d alike and leave v - r unchanged).  Returns (#signings with v_g new,
    # of them with v_g != r + n mod 2, 2^(number of elements off 0)) [and the masks]."""
    key = tuple(places)
    if key not in cache: cache[key] = setup_sparse(zz, places) if SPARSE else setup(zz, places)
    piv, free, Rf, nv = cache[key]
    m = len(places); tot = sum(mult)
    rng = [range(-mult[c], mult[c] + 1, 2) for c in free]
    cnew = 0; cwrong = 0; masks = []
    for tv in itertools.product(*rng):
        s = [0] * m; ok = True
        for c, t in zip(free, tv): s[c] = t
        for i, c in enumerate(piv):
            x = 0
            for cf, t in zip(Rf[i], tv):
                if cf: x -= cf * t
            if x.denominator != 1: ok = False; break
            x = int(x)
            if abs(x) > mult[c] or (x - mult[c]) % 2: ok = False; break
            s[c] = x
        if not ok: continue
        ts = tuple(s)
        if ts in nv: v = nv[ts]
        else:
            if SPARSE:
                v = newval_sparse({zz.co[y]: x for y, x in zip(places, s)}, zz.shape)
            else:
                a = np.zeros(zz.shape, dtype=np.int64)
                for y, x in zip(places, s): a[zz.co[y]] = x
                v = zz.newval(a)
            nv[ts] = v
        if v is None: continue
        w = 1
        for c in range(m): w *= comb(mult[c], (mult[c] + s[c]) // 2)
        cnew += w
        if (v - tot - zz.n) % 2: cwrong += w
        if want_masks: masks.append((ts, v, w))
    if want_masks: return cnew, cwrong, 2 ** tot, masks
    return cnew, cwrong, 2 ** tot

def plain(zz, elems):
    """all signings by listing, with the numpy value test: (#new, #new and wrong parity, 2^r)."""
    r = len(elems); cnew = cwrong = 0
    for signs in itertools.product((1, -1), repeat=r):
        v = zz.newval(zz.arr(elems, signs))
        if v is None: continue
        cnew += 1
        if (v - r - zz.n) % 2: cwrong += 1
    return cnew, cwrong, 2 ** r

def deco_to_places(zz, elems):
    cnt = {}
    for b in elems:
        b %= zz.g
        if b: cnt[b] = cnt.get(b, 0) + 1
    places = sorted(cnt)
    return places, [cnt[y] for y in places]

# ---- trees of lines -----------------------------------------------------------------------------------
def line(zz, pt, ax):
    return [pt[:ax] + (x,) + pt[ax + 1:] for x in range(zz.ps[ax])]

def is_tree_minus_N(zz, Ostar):
    """Recogniser from the definition, by search: is the set Ostar (coordinate tuples) = T minus multiple points,
    T a connected union of one p-line for each prime?  Returns (lines, N) or None."""
    Os = set(Ostar); n = zz.n
    cand = []
    for ax in range(n):
        seen = set(); ls = []
        for pt in Os:
            k = pt[:ax] + pt[ax + 1:]
            if k in seen: continue
            seen.add(k); ls.append(frozenset(line(zz, pt, ax)))
        cand.append(ls)
    for combo in itertools.product(*cand):
        U = set().union(*combo)
        if not Os <= U: continue
        # connected?
        comp = {0}; changed = True
        while changed:
            changed = False
            for i in range(n):
                if i in comp: continue
                if any(combo[i] & combo[j] for j in comp): comp.add(i); changed = True
        if len(comp) < n: continue
        missing = U - Os
        if all(sum(1 for l in combo if pt in l) >= 2 for pt in missing):
            return combo, missing
    return None
