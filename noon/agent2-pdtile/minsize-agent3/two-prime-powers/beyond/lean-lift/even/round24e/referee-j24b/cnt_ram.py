# A counter of bad signings, written by the referee from the definition.
# A signing eps of a multiset B of Z_n is bad at a divisor d of n if  sum_b eps_b zeta^b = 0  at the primitive d-th roots zeta.
# Criterion used here (exact, integers only):  with f(s) = sum of eps_b over b = s (mod d),  f^(zeta) = 0 for every primitive
# d-th root zeta  <=>  (f * c_d)(r) = sum_b eps_b c_d(r - b) = 0 for every r in Z_d,  c_d the Ramanujan sum
# c_d(k) = sum over primitive d-th roots zeta of zeta^k = mu(d/g) phi(d)/phi(d/g), g = gcd(d,k).
# (f * c_d is the part of f on the primitive frequencies; it is 0 iff all those Fourier coefficients are 0; and the sum
# vanishes at one primitive d-th root iff at all of them, the sum being a rational combination of powers of it.)
# c_d(k) != 0 only if d/rad(d) divides k, so only rows r = b (mod d/rad d) for some b of B are nonzero.
# The rows are integer linear forms in eps; a row basis is chosen (independent modulo a prime, hence over Q) and it is
# verified exactly, with Python integers, that every row is orthogonal to the integer kernel of the basis.
# Then the 2^m signings are met as two halves and the half sums of the basis rows are compared exactly.
import sys, math, itertools
from fractions import Fraction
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
        ds = [x * p ** k for x in ds for k in range(a + 1)]
    return sorted(ds)

def mu_phi(q):
    f = factor(q)
    mu = 0 if any(a > 1 for a in f.values()) else (-1) ** len(f)
    phi = 1
    for p, a in f.items():
        phi *= (p - 1) * p ** (a - 1)
    return mu, phi

def rows_for(B, d):
    """the distinct nonzero rows (c_d(r - b))_b, r in Z_d, as an int64 array"""
    Bd = np.array([b % d for b in B], dtype=np.int64)
    f = factor(d)
    rad = 1
    for p in f:
        rad *= p
    e = d // rad
    us = sorted(set(int(b) % e for b in Bd))
    r = (np.array(us, dtype=np.int64)[:, None] + e * np.arange(rad, dtype=np.int64)[None, :]).ravel() % d
    K = (r[:, None] - Bd[None, :]) % d
    g = np.gcd(K, d)
    q = d // g
    phid = mu_phi(d)[1]
    look = np.zeros(d + 1, dtype=np.int64)
    for qq in divisors(d):
        m, ph = mu_phi(qq)
        look[qq] = m * (phid // ph)
    M = look[q]
    M = np.unique(M, axis=0)
    M = M[np.any(M != 0, axis=1)]
    return M

P1 = 2147483629  # a prime below 2^31

def pick_basis(M):
    """indices of rows of M that are independent modulo P1 and span the rows modulo P1"""
    A = M % P1
    nrow, ncol = A.shape
    free = np.ones(nrow, dtype=bool)
    chosen = []
    for c in range(ncol):
        cand = np.nonzero(free & (A[:, c] != 0))[0]
        if len(cand) == 0:
            continue
        i = int(cand[0])
        chosen.append(i)
        free[i] = False
        inv = pow(int(A[i, c]), P1 - 2, P1)
        piv = (A[i] * inv) % P1
        fac = A[:, c].copy()
        fac[i] = 0
        # A -= fac * piv  (mod P1), products below 2^62
        A = (A - (fac[:, None] * piv[None, :]) % P1) % P1
    return chosen

def int_kernel(R):
    """an integer basis (columns) of the rational kernel of the integer matrix R (list of rows)"""
    ncol = len(R[0]) if R else 0
    rows = [[Fraction(int(x)) for x in row] for row in R]
    piv = []
    ech = []
    for row in rows:
        row = row[:]
        for (pc, er) in zip(piv, ech):
            if row[pc] != 0:
                t = row[pc]
                row = [a - t * b for a, b in zip(row, er)]
        pc = next((j for j, a in enumerate(row) if a != 0), None)
        if pc is None:
            raise AssertionError("basis rows are dependent")
        t = row[pc]
        row = [a / t for a in row]
        # reduce the earlier ones
        for k in range(len(ech)):
            if ech[k][pc] != 0:
                t = ech[k][pc]
                ech[k] = [a - t * b for a, b in zip(ech[k], row)]
        piv.append(pc)
        ech.append(row)
    freec = [j for j in range(ncol) if j not in piv]
    ker = []
    for fc in freec:
        v = [Fraction(0)] * ncol
        v[fc] = Fraction(1)
        for pc, er in zip(piv, ech):
            v[pc] = -er[fc]
        den = 1
        for a in v:
            den = den * a.denominator // math.gcd(den, a.denominator)
        ker.append([int(a * den) for a in v])
    return ker

def basis_rows(B, d):
    M = rows_for(B, d)
    if len(M) == 0:
        return np.zeros((0, len(B)), dtype=np.int64), 0
    ch = pick_basis(M)
    R = M[ch]
    ker = int_kernel([list(map(int, row)) for row in R])
    # exact check: every row of M is orthogonal to every kernel vector (Python integers)
    if ker:
        Kobj = np.array(ker, dtype=object).T  # ncol x k
        prod = M.astype(object).dot(Kobj)
        if np.any(prod != 0):
            raise AssertionError("a row outside the span of the chosen basis at d = %d" % d)
    return R, len(M)

def count(B, n, verbose=True, out=sys.stdout):
    m = len(B)
    h1 = m // 2
    h2 = m - h1
    E1 = (((np.arange(1 << h1)[:, None] >> np.arange(h1)[None, :]) & 1) * 2 - 1).astype(np.int64)
    E2 = (((np.arange(1 << h2)[:, None] >> np.arange(h2)[None, :]) & 1) * 2 - 1).astype(np.int64)
    bitmap = np.zeros(1 << m, dtype=bool)
    perd = []
    for d in divisors(n):
        R, nrows = basis_rows(B, d)
        r = len(R)
        if r == 0:
            # no condition: every signing is bad at d (cannot happen for a multiset with an element: row r = b is nonzero)
            raise AssertionError("no row at d = %d" % d)
        SL = E1.dot(R[:, :h1].T)
        SR = -E2.dot(R[:, h1:].T)
        both = np.vstack([SL, SR])
        _, inv = np.unique(both, axis=0, return_inverse=True)
        inv = inv.ravel()
        idL = inv[: 1 << h1]
        idR = inv[1 << h1:]
        order = np.argsort(idR, kind="stable")
        sR = idR[order]
        lo = np.searchsorted(sR, idL, "left")
        hi = np.searchsorted(sR, idL, "right")
        cnt = hi - lo
        tot = int(cnt.sum())
        before = int(bitmap.sum()) if verbose else 0
        if tot:
            Lrep = np.repeat(np.arange(1 << h1, dtype=np.int64), cnt)
            start = np.repeat(lo, cnt)
            off = np.arange(tot, dtype=np.int64) - np.repeat(np.cumsum(cnt) - cnt, cnt)
            Ridx = order[start + off]
            bitmap[(Lrep << h2) | Ridx] = True
        after = int(bitmap.sum()) if verbose else 0
        perd.append((d, tot, after - before))
        if verbose:
            print("  d = %d: distinct rows %d, rank %d, bad at d: %d, new: %d" % (d, nrows, r, tot, after - before), file=out, flush=True)
    total = int(bitmap.sum())
    # the signings with sum 0: index i has (popcount of i) signs +1
    idx = np.nonzero(bitmap)[0]
    pc = np.zeros(len(idx), dtype=np.int64)
    x = idx.copy()
    for _ in range(m):
        pc += x & 1
        x >>= 1
    zero = int(np.sum(2 * pc == m)) if m % 2 == 0 else 0
    return total, zero, total - zero, perd

def first_split(B, n):
    """the sizes of the classes of B modulo 3^j for the least j >= 1 with 3^j | n at which B meets more than one class"""
    j = 1
    while n % (3 ** j) == 0:
        cls = {}
        for b in B:
            cls[b % 3 ** j] = cls.get(b % 3 ** j, 0) + 1
        if len(cls) > 1:
            return tuple(sorted(cls.values(), reverse=True)), j
        j += 1
    return (len(B),), None

if __name__ == "__main__":
    import ast
    n = int(sys.argv[1])
    B = ast.literal_eval(sys.argv[2])
    print("modulus", n, factor(n), "divisors", len(divisors(n)), "elements", len(B))
    print("multiset", B)
    print("first split by the definition:", first_split(B, n))
    t, z, o, perd = count(B, n)
    print("RESULT: bad signings %d of %d; with sum 0: %d; outside sum 0: %d" % (t, 1 << len(B), z, o))
    print("bad at d = 1:", perd[0][1], " binomial:", math.comb(len(B), len(B) // 2) if len(B) % 2 == 0 else 0)
