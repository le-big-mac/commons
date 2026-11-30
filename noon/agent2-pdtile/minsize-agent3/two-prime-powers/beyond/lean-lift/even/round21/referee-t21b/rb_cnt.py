# Referee's own exact counter (written from the definition, not from the author's lib21.py).
# A signing eps is bad at d iff sum_b eps_b zeta^b = 0 for zeta of order d.
# Exact method: write d = q^a * d2 (q the largest prime), zeta = omega * x; Phi_{q^a} is irreducible over Q(x),
# so the sum vanishes iff in every class modulo q^(a-1) the q sub-sums (classes modulo q^a) are equal in Q(x);
# an equality of two sub-sums, or the vanishing of one, is again a vanishing sum at d2.  Recursion ends in
# integer linear equations in eps with coefficients 0, +1, -1.  All signings (first sign +1) are tested against them.
# Second method (floating point, for cross-checks only): evaluate the sum at exp(2 pi i / d).
import numpy as np


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


class Dead(Exception):
    pass


def rows_at(B, d):
    m = len(B)
    pf = factor(d)
    primes = sorted(pf, reverse=True)
    rows = set()

    def rec(terms, i):
        if len(terms) == 1:
            raise Dead  # one root of unity is not 0
        if i == len(primes):
            if len(terms) % 2:
                raise Dead  # an odd number of signs does not add up to 0
            row = [0] * m
            for idx, c in terms:
                row[idx] += c
            for y in row:
                if y:
                    if y < 0:
                        row = [-z for z in row]
                    break
            rows.add(tuple(row))
            return
        q = primes[i]
        a = pf[q]
        lo = q ** (a - 1)
        hi = lo * q
        groups = {}
        for idx, c in terms:
            r = B[idx] % hi
            groups.setdefault(r % lo, {}).setdefault(r // lo, []).append((idx, c))
        for s, sub in groups.items():
            if len(sub) < q:
                for t, tt in sub.items():
                    rec(tt, i + 1)
            else:
                keys = sorted(sub)
                base = [(idx, -c) for idx, c in sub[keys[0]]]
                for t in keys[1:]:
                    rec(sub[t] + base, i + 1)

    try:
        rec([(i, 1) for i in range(m)], 0)
    except Dead:
        return None
    return sorted(rows)


_E = {}


def signings(m):
    if m not in _E:
        idx = np.arange(1 << (m - 1), dtype=np.int64)
        E = np.ones((1 << (m - 1), m), dtype=np.float32)
        for j in range(1, m):
            E[:, j] = 1 - 2 * ((idx >> (j - 1)) & 1)
        _E.clear()
        _E[m] = E
    return _E[m]


def mask_at(B, d):
    rows = rows_at(B, d)
    if rows is None:
        return None
    E = signings(len(B))
    R = np.array(rows, dtype=np.float32)
    ok = np.ones(E.shape[0], dtype=bool)
    for s in range(0, len(R), 8):
        ok &= ~np.any(E @ R[s:s + 8].T, axis=1)
        if not ok.any():
            return None
    return ok


def mask_float(B, d):
    w = np.exp(2j * np.pi * (np.array([b % d for b in B], dtype=np.float64)) / d)
    z = np.array([w[0]])
    for j in range(1, len(B)):
        z = np.concatenate([z + w[j], z - w[j]])
    return (z.real ** 2 + z.imag ** 2) < 1e-12


def count(B, n, want_masks=False, check_float=False):
    """number of bad signings (all 2^m), dict least divisor -> number, dict d -> mask (half space, first sign +)"""
    m = len(B)
    half = 1 << (m - 1)
    bad = np.zeros(half, dtype=bool)
    least = {}
    masks = {}
    for d in divisors(n):
        mk = mask_at(B, d)
        if check_float:
            fm = mask_float(B, d)
            if mk is None:
                assert not fm.any(), ("float differs", d)
            else:
                assert np.array_equal(mk, fm), ("float differs", d)
        if mk is None:
            continue
        new = mk & ~bad
        c = int(new.sum())
        if c:
            least[d] = 2 * c
        bad |= mk
        if want_masks:
            masks[d] = mk
    return 2 * int(bad.sum()), least, masks


def count_float(B, n):
    m = len(B)
    bad = np.zeros(1 << (m - 1), dtype=bool)
    for d in divisors(n):
        bad |= mask_float(B, d)
    return 2 * int(bad.sum())


# ---------- reading the trees of a multiset ----------

def level(B, p, a):
    lo = p ** (a - 1)
    hi = lo * p
    g = {}
    for i, b in enumerate(B):
        r = b % hi
        g.setdefault(r % lo, {}).setdefault(r // lo, []).append(i)
    return g


def live_levels(B, p, n):
    e = factor(n).get(p, 0)
    out = []
    for a in range(1, e + 1):
        g = level(B, p, a)
        if any(len(sub) == p for sub in g.values()):
            out.append(a)
    return out


def single_structure(B, p, n):
    """the single structure at p: (level, frozenset S_p) or None.  First level at which B is not in one class."""
    e = factor(n).get(p, 0)
    m = len(B)
    for a in range(1, e + 1):
        g = level(B, p, a)
        if len(g) > 1:
            return None  # cannot happen at the first splitting level
        sub = list(g.values())[0]
        if len(sub) == 1:
            continue
        sizes = sorted((len(v) for v in sub.values()), reverse=True)
        if len(sub) == p and sizes == [m + 1 - p] + [1] * (p - 1):
            S = frozenset(v[0] for v in sub.values() if len(v) == 1)
            return a, S
        return None
    return None


def q_structure(B, q, n):
    """first live level of q: (a, singles (frozenset), T-pieces (list of frozensets), U-pieces) or None"""
    lv = live_levels(B, q, n)
    if not lv:
        return None
    a = lv[0]
    g = level(B, q, a)
    full = [s for s, sub in g.items() if len(sub) == q]
    assert len(full) == 1
    singles = set()
    T = []
    U = []
    for s, sub in g.items():
        for t, v in sub.items():
            if s == full[0]:
                if len(v) == 1:
                    singles.add(v[0])
                else:
                    T.append(frozenset(v))
            else:
                U.append(frozenset(v))
    return a, frozenset(singles), T, U
