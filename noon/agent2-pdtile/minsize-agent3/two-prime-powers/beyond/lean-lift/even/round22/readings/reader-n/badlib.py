# Exact counter of bad signings, written from the definition (reader of the numbers, section 41).
# A signing eps of a multiset B on Z_n is bad at d (d | n) if sum_b eps_b zeta_d^b = 0.
# Exactness: zeta_d^r is written in the integer basis of Z[zeta_d] that is the tensor product of the
# power bases {zeta_q^j : 0 <= j < q - q/p} of the prime-power parts q = p^a of d (Q(zeta_d) is the
# tensor product of the Q(zeta_q), of degree phi(d) = prod phi(q)); for j >= q - q/p the relation
# sum_{k=0}^{p-1} zeta_q^{j - k q/p} = 0 gives zeta_q^j = - sum_{k=1}^{p-1} zeta_q^{j - k q/p}.
# (Replacing zeta_d by the primitive root prod zeta_q, i.e. taking r mod q in each factor, changes nothing:
# an integer combination vanishes at one primitive d-th root iff at all.)
# So "bad at d" is the integer linear system M_d eps = 0; it is tested in integer arithmetic only.
from fractions import Fraction
import numpy as np


def factor(n):
    f = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            f.append((p, a))
        p += 1
    if n > 1:
        f.append((n, 1))
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def coords(r, fac):
    out = {(): 1}
    for p, a in fac:
        q = p ** a
        s = q // p
        j = r % q
        if j < q - s:
            lst = [(j, 1)]
        else:
            lst = [(j - k * s, -1) for k in range(1, p)]
        out = {key + (jj,): c * cc for key, c in out.items() for jj, cc in lst}
    return out


def rows_at(B, d):
    """integer rows whose common kernel is the set of signings bad at d (a maximal independent subset)."""
    fac = factor(d)
    m = len(B)
    M = {}
    for i, b in enumerate(B):
        for key, c in coords(b % d, fac).items():
            row = M.get(key)
            if row is None:
                row = [0] * m
                M[key] = row
            row[i] += c
    distinct = set()
    for row in M.values():
        if any(row):
            t = tuple(row)
            # normalise sign
            for x in t:
                if x:
                    if x < 0:
                        t = tuple(-y for y in t)
                    break
            distinct.add(t)
    # exact elimination to pick an independent subset
    basis = []  # list of (pivot, reduced fraction row)
    chosen = []
    for t in sorted(distinct):
        v = [Fraction(x) for x in t]
        for piv, w in basis:
            if v[piv]:
                f = v[piv] / w[piv]
                v = [x - f * y for x, y in zip(v, w)]
        piv = next((k for k, x in enumerate(v) if x), None)
        if piv is not None:
            basis.append((piv, v))
            chosen.append(t)
    return chosen


def half_tables(m):
    lo_n = m // 2
    hi_n = m - lo_n
    return lo_n, hi_n


def sign_table(k):
    """table[x, i] = +1 if bit i of x is 0 else -1, for x < 2^k."""
    x = np.arange(1 << k, dtype=np.int64)
    return 1 - 2 * ((x[:, None] >> np.arange(k)[None, :]) & 1)


_ST = {}


def kernel_mask(rows, m):
    """bool array over all 2^m signings (bit i set <=> eps_i = -1): True where every row vanishes."""
    lo_n, hi_n = half_tables(m)
    if lo_n not in _ST:
        _ST[lo_n] = sign_table(lo_n)
    if hi_n not in _ST:
        _ST[hi_n] = sign_table(hi_n)
    SL, SH = _ST[lo_n], _ST[hi_n]
    idx = None
    for r in rows:
        v = np.array(r, dtype=np.int64)
        lo = SL @ v[:lo_n]
        hi = SH @ v[lo_n:]
        if idx is None:
            full = (hi[:, None] + lo[None, :]) == 0
            idx = np.flatnonzero(full.ravel())
        else:
            val = hi[idx >> lo_n] + lo[idx & ((1 << lo_n) - 1)]
            idx = idx[val == 0]
        if idx.size == 0:
            break
    mask = np.zeros(1 << m, dtype=bool)
    if idx is None:
        mask[:] = True
    else:
        mask[idx] = True
    return mask


def bad_set(B, n, ds=None, report=None):
    """union over d | n of the signings bad at d; also the count at each d."""
    m = len(B)
    tot = np.zeros(1 << m, dtype=bool)
    per = {}
    for d in (ds if ds is not None else divisors(n)):
        rows = rows_at(B, d)
        mk = kernel_mask(rows, m)
        per[d] = int(mk.sum())
        tot |= mk
        if report:
            report(d, len(rows), per[d], int(tot.sum()))
    return tot, per
