"""Referee's own engine (written from the definition, not from the author's code).
A multiset B of m elements of Z_n, n odd.  A signing eps is bad at d (d | n) iff sum_b eps_b zeta_d^b = 0 for a primitive
d-th root of unity, iff the cyclotomic polynomial Phi_d divides sum_b eps_b X^(b mod d).  Decided exactly: X^r mod Phi_d
as integer vectors (long division by the monic Phi_d), and the signed sum of these vectors must be the zero vector.
The matrix product is done in float32 on small integers (|entries| <= 10 * max|coef|, far below 2^24): exact.
Signings: only those with first sign +1 are listed (a signing and its negative are bad at the same d); counts are doubled
by the callers."""
import itertools, math
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

_phi = {}
def cyclo(d):
    """Phi_d as a list of integer coefficients, lowest first."""
    if d in _phi: return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e); q = [0] * (len(num) - len(den) + 1); num = num[:]
            for k in range(len(q) - 1, -1, -1):
                c = num[k + len(den) - 1]          # den is monic
                q[k] = c
                if c:
                    for t, a in enumerate(den): num[k + t] -= c * a
            assert not any(num[:len(den) - 1]), 'division not exact'
            num = q
    _phi[d] = num
    return num

def redrows(d):
    """rows r = 0..d-1: integer vector of X^r mod Phi_d (length phi(d))."""
    ph = cyclo(d); deg = len(ph) - 1
    rows = []; v = [0] * deg
    if deg == 0: return np.zeros((d, 0), dtype=np.int64)
    v[0] = 1
    for r in range(d):
        rows.append(v[:])
        top = v[-1]; v = [0] + v[:-1]
        if top:
            for t in range(deg): v[t] -= top * ph[t]
    return np.array(rows, dtype=np.int64)

def signs(m):
    """the 2^(m-1) signings with first sign +1, as a float32 matrix."""
    return np.array([(1,) + s for s in itertools.product((1, -1), repeat=m - 1)], dtype=np.float32)

class Mod:
    """everything about one modulus n: divisors, the concatenated reduction matrix, column starts."""
    def __init__(self, n):
        self.n = n; self.f = factor(n); self.divs = divisors(n)
        blocks = []; starts = []; col = 0
        for d in self.divs:
            R = redrows(d)
            assert np.abs(R).max(initial=0) <= 1000
            blocks.append(R[np.arange(n) % d]); starts.append(col); col += R.shape[1]
        self.M = np.concatenate(blocks, axis=1).astype(np.float32)
        self.starts = np.array(starts)
        self.v3 = np.array([self._v(d, 3) for d in self.divs])
        self.a3 = self.f.get(3, 0)
    @staticmethod
    def _v(d, p):
        k = 0
        while d % p == 0: d //= p; k += 1
        return k
    def badmat(self, B, E):
        """boolean matrix (signings x divisors): signing bad at divisor."""
        S = E @ self.M[np.asarray(B) % self.n]
        nz = S != 0
        return ~np.logical_or.reduceat(nz, self.starts, axis=1)

_mods = {}
def mod(n):
    if n not in _mods: _mods[n] = Mod(n)
    return _mods[n]

_signs = {}
def sg(m):
    if m not in _signs: _signs[m] = signs(m)
    return _signs[m]

def bad_count_slow(B, n):
    """pure integer cross-check: number of bad signings (all 2^m), by polynomial remainder with Python integers."""
    m = len(B); cnt = 0
    phis = [(d, cyclo(d)) for d in divisors(n)]
    for s in itertools.product((1, -1), repeat=m):
        bad = False
        for d, ph in phis:
            pol = [0] * d
            for e, b in zip(s, B): pol[b % d] += e
            deg = len(ph) - 1
            for k in range(d - 1, deg - 1, -1):
                c = pol[k]
                if c:
                    for t in range(deg + 1): pol[k - deg + t] -= c * ph[t]
            if not any(pol): bad = True; break
        cnt += bad
    return cnt

def split3(B, n):
    """(j0, sizes largest first, list of classes as index lists); j0 = 0 and sizes (m,) if B never splits."""
    a = 0; t = n
    while t % 3 == 0: t //= 3; a += 1
    for j in range(1, a + 1):
        cl = {}
        for k, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(k)
        if len(cl) > 1:
            cls = sorted(cl.values(), key=lambda c: -len(c))
            return j, tuple(len(c) for c in cls), cls
    return 0, (len(B),), [list(range(len(B)))]

# ---------- generators of residues -------------------------------------------------------------------------------
def tree_digits(idx, p, a, rng, full_bias=0.45):
    """residues modulo p^a for the indices idx, drawn as a random tree: at each level a class stays together, or
    splits into all p subclasses (often one heavy and singles), or into a few."""
    res = {k: 0 for k in idx}
    def rec(ix, level):
        if level == a or not ix: return
        u = rng.random(); m = len(ix)
        if m == 1 or u < 0.25:
            parts = [ix]
        elif u < 0.25 + full_bias and m >= p:
            ix2 = ix[:]; rng.shuffle(ix2)
            v = rng.random()
            if v < 0.4:                              # one heavy, singles
                parts = [ix2[:m - p + 1]] + [[x] for x in ix2[m - p + 1:]]
            elif v < 0.7:                            # as equal as possible
                parts = [ix2[t::p] for t in range(p)]
            else:                                    # random sizes, all occupied
                parts = [[x] for x in ix2[:p]]
                for x in ix2[p:]: parts[rng.randrange(p)].append(x)
        else:
            k = rng.randint(2, min(p, m, 3) if rng.random() < 0.7 else min(p, m))
            ix2 = ix[:]; rng.shuffle(ix2); parts = [[x] for x in ix2[:k]]
            for x in ix2[k:]: parts[rng.randrange(k)].append(x)
        digs = rng.sample(range(p), len(parts))
        for part, dg in zip(parts, digs):
            for x in part: res[x] += dg * p ** level
            rec(part, level + 1)
    rec(list(idx), 0)
    return res

def crt(n):
    f = factor(n); out = []
    for p, a in f.items():
        q = p ** a; c = (n // q) * pow(n // q, -1, q) % n; out.append((p, a, q, c))
    return out

def compose(n, comp):
    """comp: dict prime -> list of residues modulo p^a; returns the list of elements of Z_n."""
    cr = crt(n); m = len(next(iter(comp.values()))); B = [0] * m
    for p, a, q, c in cr:
        for k in range(m): B[k] = (B[k] + c * (comp[p][k] % q)) % n
    return B

def gen_tree(n, m, rng):
    comp = {}
    for p, a, q, c in crt(n):
        if rng.random() < 0.9:
            r = tree_digits(list(range(m)), p, a, rng); comp[p] = [r[k] for k in range(m)]
        else:
            comp[p] = [rng.randrange(q) for _ in range(m)]
    return compose(n, comp), comp

def gen_split_first(n, split, rng, m=10):
    """the 3-split first: level j0 and classes of the given sizes; inside each class a tree of its own for 3;
    for the other primes a common tree, or a tree for each class, or residues copied from a small pool."""
    cr = crt(n); a3 = factor(n)[3]
    j0 = rng.randint(1, a3) if rng.random() < 0.3 else rng.randint(1, max(1, a3 - 1))
    idx = list(range(m)); rng.shuffle(idx); cls = []; k = 0
    for sz in split: cls.append(idx[k:k + sz]); k += sz
    comp = {}
    base = rng.randrange(3 ** (j0 - 1)); digs = rng.sample(range(3), len(cls)); r3 = [0] * m
    for c, dg in zip(cls, digs):
        inner = tree_digits(c, 3, a3 - j0, rng, full_bias=0.6)
        for x in c: r3[x] = base + dg * 3 ** (j0 - 1) + inner[x] * 3 ** j0
    comp[3] = r3
    for p, a, q, cf in cr:
        if p == 3: continue
        u = rng.random()
        if u < 0.35:
            r = tree_digits(list(range(m)), p, a, rng); comp[p] = [r[x] for x in range(m)]
        elif u < 0.75:
            rr = [0] * m
            for c in cls:
                r = tree_digits(c, p, a, rng)
                for x in c: rr[x] = r[x]
            if rng.random() < 0.5:                    # shift the classes against each other
                for c in cls:
                    sh = rng.randrange(q) if rng.random() < 0.5 else rng.randrange(p) * (q // p)
                    for x in c: rr[x] = (rr[x] + sh) % q
            comp[p] = rr
        else:
            pool = [rng.randrange(q) for _ in range(rng.randint(1, p))]
            comp[p] = [rng.choice(pool) for _ in range(m)]
    return compose(n, comp), comp

def mutate(n, comp, rng):
    """one element, one prime power: a new residue (random, or copied from another element, or one digit changed)."""
    comp = {p: r[:] for p, r in comp.items()}
    cr = crt(n); p, a, q, c = rng.choice(cr); m = len(comp[p]); k = rng.randrange(m); u = rng.random()
    if u < 0.35: comp[p][k] = comp[p][rng.randrange(m)]
    elif u < 0.75:
        lv = rng.randrange(a); comp[p][k] = (comp[p][k] + rng.randrange(1, p) * p ** lv) % q
    else: comp[p][k] = rng.randrange(q)
    return compose(n, comp), comp
