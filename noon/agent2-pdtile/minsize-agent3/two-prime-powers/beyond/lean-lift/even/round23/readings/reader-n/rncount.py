# Exact counter of bad signings, written by the reader of section 38's numbers, from the definition.
#
# Definition.  B = (b_1..b_m) in Z_n, eps in {+1,-1}^m.  eps is bad at d (d | n) if
# sum_j eps_j zeta^(b_j) = 0 for a primitive d-th root of unity zeta (then for all of them).
#
# Method (exact: integers and Fractions only).
#   Z[zeta_d] = tensor over the primes p | d of Z[zeta_(p^a)], and Z[zeta_(p^a)] is the direct sum over
#   r in [0, p^(a-1)) of zeta^r * Z[omega], omega = zeta^(p^(a-1)) a primitive p-th root, where
#   Z[omega] has the Z-basis { omega^t : t != z } for ANY one left-out residue z (omega^z = - sum of the others).
#   So for d = prod p_i^(a_i) write b mod p_i^(a_i) = r_i + p_i^(a_i - 1) * s_i.  For each class r = (r_i)
#   choose left-out residues z_i (they may depend on r) and expand each element in the product basis.
#   The coefficient of every basis vector is an integer linear form in eps; eps is bad at d iff all forms vanish.
#   The forms are row-reduced over Q (Fractions); the +-1 vectors in the kernel are enumerated over ALL sign
#   choices of the free columns (2^k of them, k = dimension of the kernel), each pivot sign being forced.
# Signing index: bit j is set iff eps_j = -1.
import itertools
from collections import Counter
from fractions import Fraction
from math import lcm
import numpy as np


def factorize(n):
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
    for p, a in factorize(n).items():
        ds = [x * p ** e for x in ds for e in range(a + 1)]
    return sorted(ds)


def forms(B, d):
    """integer linear forms (tuples of length m) whose common zeros are the signings bad at d"""
    m = len(B)
    if d == 1:
        return [tuple([1] * m)]
    fac = factorize(d)
    primes = sorted(fac)
    cls = {}
    for j, b in enumerate(B):
        r = tuple(b % (p ** (fac[p] - 1)) for p in primes)
        s = tuple((b % (p ** fac[p])) // (p ** (fac[p] - 1)) for p in primes)
        cls.setdefault(r, []).append((j, s))
    out = set()
    for r, lst in cls.items():
        Z = []
        T = []
        for i, p in enumerate(primes):
            cnt = Counter(s[i] for _, s in lst)
            unused = [t for t in range(p) if t not in cnt]
            if unused:
                Z.append(unused[0])
                T.append(sorted(cnt))
            else:
                z = min(cnt, key=lambda t: (cnt[t], t))
                Z.append(z)
                T.append([t for t in range(p) if t != z])
        rows = {}
        for j, s in lst:
            axes = []
            for i in range(len(primes)):
                if s[i] != Z[i]:
                    axes.append([(s[i], 1)])
                else:
                    axes.append([(t, -1) for t in T[i]])
            for combo in itertools.product(*axes):
                key = tuple(c[0] for c in combo)
                coef = 1
                for c in combo:
                    coef *= c[1]
                row = rows.setdefault(key, [0] * m)
                row[j] += coef
        for row in rows.values():
            if any(row):
                out.add(tuple(row))
    return sorted(out)


def rref(rows, m):
    """reduced row echelon form over Q; returns (list of rows of Fractions, pivot columns)"""
    M = [[Fraction(x) for x in row] for row in rows]
    piv = []
    rk = 0
    for c in range(m):
        pr = None
        for i in range(rk, len(M)):
            if M[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        M[rk], M[pr] = M[pr], M[rk]
        inv = 1 / M[rk][c]
        M[rk] = [x * inv for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
        # drop zero rows early to keep it small
        M = M[:rk] + [row for row in M[rk:] if any(row)]
    return M[:rk], piv


def bad_at(B, d):
    """sorted numpy array (int64) of the indices of the signings bad at d"""
    m = len(B)
    rows = forms(B, d)
    R, piv = rref(rows, m)
    free = [c for c in range(m) if c not in piv]
    k = len(free)
    # every pivot row: eps_p + sum_f c_f eps_f = 0
    eqs = []
    for row, p in zip(R, piv):
        D = 1
        for f in free:
            D = lcm(D, row[f].denominator)
        N = [int(row[f] * D) for f in free]
        if not any(N):
            return np.zeros(0, dtype=np.int64)  # eps_p = 0 is forced: no signing
        # necessary: sum |N| >= D and parity
        if sum(abs(x) for x in N) < D:
            return np.zeros(0, dtype=np.int64)
        eqs.append((p, D, N))
    # enumerate the 2^k sign choices of the free columns; mask bit i set <=> eps_(free[i]) = -1
    alive = None  # indices of masks still possible
    idx_piv = None
    size = 1 << k
    base = np.zeros(size, dtype=np.int64)
    for i, f in enumerate(free):
        half = 1 << i
        # contribution to the signing index
        base[half:2 * half] = base[:half] + (1 << f)
    ok = np.ones(size, dtype=bool)
    for p, D, N in eqs:
        val = np.zeros(size, dtype=np.int64)
        val[0] = sum(N)  # all free signs +1
        for i in range(k):
            half = 1 << i
            val[half:2 * half] = val[:half] - 2 * N[i]
        # D*eps_p = -val
        okp = (val == D) | (val == -D)
        ok &= okp
        base += np.where(val == D, np.int64(1 << p), np.int64(0))  # val = D -> eps_p = -1 -> bit set
        if not ok.any():
            return np.zeros(0, dtype=np.int64)
    res = base[ok]
    res.sort()
    return res


def count(B, n, want_sets=False, verbose=False):
    """returns (total bad, dict least divisor -> number, dict d -> number bad at d, least array or None)"""
    m = len(B)
    B = [b % n for b in B]
    least = np.zeros(1 << m, dtype=np.uint32)
    by_least = {}
    by_d = {}
    sets = {}
    for d in divisors(n):
        s = bad_at(B, d)
        if len(s) == 0:
            continue
        by_d[d] = int(len(s))
        if want_sets:
            sets[d] = s
        new = s[least[s] == 0]
        if len(new):
            least[new] = d
            by_least[d] = int(len(new))
        if verbose:
            print("  d", d, "bad at d", len(s), "new", len(new), flush=True)
    total = int(np.count_nonzero(least))
    return total, by_least, by_d, least, sets


# ---------------------------------------------------------------------------------------------------
# slow reference straight from the definition: integer polynomial remainder modulo the cyclotomic polynomial
def cyclotomic(d):
    # Phi_d as an integer coefficient list (lowest first), by exact division of x^d - 1
    def polydiv(a, b):
        a = a[:]
        q = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            q[i] = a[i + len(b) - 1] // b[-1]
            for j, bj in enumerate(b):
                a[i + j] -= q[i] * bj
        assert not any(a)
        return q
    poly = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            poly = polydiv(poly, cyclotomic(e))
    return poly


def bad_slow(B, n):
    """set of the indices of the bad signings, and for each its least divisor; by polynomial remainders"""
    m = len(B)
    ds = divisors(n)
    phis = {d: cyclotomic(d) for d in ds}
    least = {}
    for idx in range(1 << m):
        eps = [-1 if (idx >> j) & 1 else 1 for j in range(m)]
        for d in ds:
            a = [0] * d
            for e, b in zip(eps, B):
                a[b % d] += e
            phi = phis[d]
            deg = len(phi) - 1
            for i in range(d - 1, deg - 1, -1):
                c = a[i]
                if c:
                    for j, pj in enumerate(phi):
                        a[i - deg + j] -= c * pj
            if not any(a):
                least[idx] = d
                break
    return least
