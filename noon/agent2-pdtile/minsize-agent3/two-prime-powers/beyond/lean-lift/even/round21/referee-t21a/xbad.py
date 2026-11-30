# Referee's exact counter, written from the definition (not from the author's lib21.py, which I did not open).
# A signing eps of the multiset B (elements of Z_n) is bad at d | n when sum_b eps_b z^b = 0 for the primitive d-th roots z.
# Criterion used (no slices): with c(r) = sum of the signs of the elements congruent to r modulo d, an element of Z[Z_d],
#   eps is bad at d  <=>  prod_{p | d} (1 - h_p) * c = 0 in Z[Z_d],  h_p = the shift by d/p.
# (A character of order e | d sends prod (1 - h_p) to a nonzero number exactly when e = d; so the product kills c
#  exactly when c vanishes at all characters of order d.)  This is a linear system M eps = 0 with small integer rows.
# Its +-1 solutions are listed through an elimination modulo a prime (every true solution passes it) and every
# candidate is then verified by the exact integer product M eps = 0: the returned set is exact.
import numpy as np

PR = 2147483647


def factorize(n):
    f = {}
    p = 3
    assert n % 2 == 1
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(fac):
    ds = [(1, {})]
    for p, e in sorted(fac.items()):
        new = []
        for d, fd in ds:
            pk = 1
            for k in range(0, e + 1):
                g = dict(fd)
                if k:
                    g[p] = k
                new.append((d * pk, g))
                pk *= p
        ds = new
    return sorted(ds, key=lambda t: t[0])


def rows_at(B, d, primes):
    m = len(B)
    shifts = [0]
    sg = [1]
    for p in primes:
        h = d // p
        shifts = shifts + [(s + h) % d for s in shifts]
        sg = sg + [-t for t in sg]
    rows = {}
    for b, r0 in enumerate(B):
        r0 %= d
        for s, t in zip(shifts, sg):
            r = (r0 + s) % d
            row = rows.get(r)
            if row is None:
                row = rows[r] = [0] * m
            row[b] += t
    uniq = set()
    for row in rows.values():
        nz = [x for x in row if x]
        if not nz:
            continue
        if len(nz) == 1:
            return None  # one sign would have to be 0: no signing
        if nz[0] < 0:
            row = [-x for x in row]
        uniq.add(tuple(row))
    return sorted(uniq)


def rref_mod(A):
    A = A % PR
    nr, nc = A.shape
    piv = []
    r = 0
    for c in range(nc):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), PR - 2, PR)
        A[r] = (A[r] * inv) % PR
        col = A[:, c].copy()
        col[r] = 0
        A = (A - (col[:, None] * A[r][None, :]) % PR) % PR
        piv.append(c)
        r += 1
        if r == nr:
            break
    return A[:r], piv


def bad_at(B, d, primes):
    """sorted int32 array of the signings (bit b set: +1 on element b) bad at d; exact."""
    m = len(B)
    U = rows_at(B, d, primes)
    if U is None:
        return np.zeros(0, dtype=np.int32)
    if not U:
        return np.arange(1 << m, dtype=np.int32)
    Ua = np.array(U, dtype=np.int64)
    R, piv = rref_mod(Ua.copy())
    free = [c for c in range(m) if c not in piv]
    f = len(free)
    if f == 0:
        return np.zeros(0, dtype=np.int32)
    t = np.arange(1 << f, dtype=np.int64)
    pivbits = np.zeros(1 << f, dtype=np.int64)
    # the rows with the fewest free coefficients first
    order = sorted(range(len(piv)), key=lambda i: int(np.count_nonzero(R[i, free])))
    for i in order:
        val = np.zeros(len(t), dtype=np.int64)
        for k, c in enumerate(free):
            a = int(R[i, c])
            if a:
                val += a * (((t >> k) & 1) * 2 - 1)
        val %= PR
        # eps_piv = -val modulo PR must be +1 or -1
        plus = val == PR - 1
        minus = val == 1
        keep = plus | minus
        pivbits = pivbits[keep] | (plus[keep].astype(np.int64) << piv[i])
        t = t[keep]
        if len(t) == 0:
            return np.zeros(0, dtype=np.int32)
    s = pivbits
    for k, c in enumerate(free):
        s = s | (((t >> k) & 1) << c)
    # exact verification over the integers
    ok = np.ones(len(s), dtype=bool)
    step = 100000
    for a0 in range(0, len(s), step):
        ss = s[a0:a0 + step]
        signs = (((ss[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1).astype(np.int64)
        ok[a0:a0 + step] = ~np.any(signs @ Ua.T, axis=1)
    s = s[ok]
    return np.sort(s).astype(np.int32)


def all_bad(B, n):
    """dict d -> array of the signings bad at d (only the nonempty ones), for every divisor d of n; and the list of all divisors."""
    fac = factorize(n)
    out = {}
    ds = divisors(fac)
    for d, fd in ds:
        arr = bad_at(B, d, sorted(fd))
        if len(arr):
            out[d] = arr
    return out, ds, fac


def brute(B, n, d):
    """floating check from the definition, for small multisets only"""
    m = len(B)
    z = np.exp(2j * np.pi * (np.array(B) % d) / d)
    s = np.arange(1 << m)
    signs = ((s[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1
    val = signs @ z
    return s[np.abs(val) < 1e-7].astype(np.int32)
