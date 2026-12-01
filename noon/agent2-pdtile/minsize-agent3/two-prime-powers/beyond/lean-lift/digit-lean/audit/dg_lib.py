# Audit library: BadAt by exact polynomial division over the integers.  No exponent is ever reduced modulo anything.
import numpy as np


def poly_divmod(num, den):
    """long division of integer polynomials (lists, lowest degree first) by a monic den; returns (quotient, remainder)"""
    num = list(num)
    dd = len(den) - 1
    assert den[-1] == 1
    q = [0] * max(len(num) - dd, 0)
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        if c:
            q[i - dd] = c
            for t in range(dd + 1):
                num[i - dd + t] -= c * den[t]
    return q, num[:dd]


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


_PHI = {}


def phi_poly(d):
    """cyclotomic polynomial of order d as Mathlib has it: Phi_0 = 1; Phi_d = (X^d - 1) / prod of Phi_t, t | d, t < d"""
    if d in _PHI:
        return _PHI[d]
    if d == 0:
        p = [1]
    else:
        p = [-1] + [0] * (d - 1) + [1]
        for t in divisors(d):
            if t < d:
                p, r = poly_divmod(p, phi_poly(t))
                assert not any(r)
    _PHI[d] = p
    return p


_REM = {}


def rem_mono(d, a):
    """remainder of X^a on division by Phi_d (numpy int64 vector of length deg Phi_d); built by multiplying by X,
    step by step from X^0, never reducing a"""
    ph = phi_poly(d)
    deg = len(ph) - 1
    if deg == 0:
        return np.zeros(0, dtype=np.int64)
    tab = _REM.get(d)
    if tab is None:
        r0 = np.zeros(deg, dtype=np.int64)
        r0[0] = 1
        tab = [r0]
        _REM[d] = tab
    if a >= len(tab):
        low = np.array(ph[:deg], dtype=np.int64)
        r = tab[-1]
        for _ in range(len(tab), a + 1):
            lead = r[deg - 1]
            s = np.empty(deg, dtype=np.int64)
            s[0] = 0
            s[1:] = r[:-1]
            if lead:
                s -= lead * low
            tab.append(s)
            r = s
    return tab[a]


_S = {}


def sign_matrix(m):
    """row i: the signing with index i; bit k of i set <-> eps_k = true <-> +1"""
    if m not in _S:
        idx = np.arange(1 << m)[:, None]
        _S[m] = (((idx >> np.arange(m)[None, :]) & 1) * 2 - 1).astype(np.int64).reshape(1 << m, m)
    return _S[m]


def bad_vec(e, d):
    """Boolean vector over all 2^m signings: Phi_d divides sum_k sg(eps_k) X^(e_k)"""
    m = len(e)
    deg = len(phi_poly(d)) - 1
    if m == 0 or deg == 0:
        return np.ones(1 << m, dtype=bool)
    R = np.stack([rem_mono(d, a) for a in e])
    return ~((sign_matrix(m) @ R) != 0).any(axis=1)


def bad_long(e, i, d):
    """the same for the one signing with index i, by ONE long division of the whole signed mask"""
    if len(e) == 0:
        return True
    co = [0] * (max(e) + 1)
    for k, a in enumerate(e):
        co[a] += 1 if (i >> k) & 1 else -1
    q, r = poly_divmod(co, phi_poly(d))
    return not any(r)


def digit_mask(e, t):
    """bit k set <-> e_k / 2^t % 2 = 1 (the test of flipDigit t e)"""
    return sum(1 << k for k, a in enumerate(e) if (a // 2 ** t) % 2 == 1)


def four_terms(e, K, npr, twists):
    """the four cardinalities of the fourth statement for the exponents e, K, n' = npr, for each twist digit in twists
    (T1 and T3 do not depend on the twist).  Returns T1, T3, {t: (T2, T4)}."""
    m = len(e)
    n = (2 ** K) * npr
    dn = divisors(npr)
    vec = {d: bad_vec(e, d) for d in divisors(n)}
    ALL = np.zeros(1 << m, dtype=bool)
    for d in vec:
        ALL |= vec[d]
    A = np.zeros(1 << m, dtype=bool)
    for d in dn:
        A |= vec[d]
    idx = np.arange(1 << m)
    out = {}
    for t in twists:
        perm = idx ^ digit_mask(e, t)
        T2 = int((A & A[perm]).sum())
        U = np.zeros(1 << m, dtype=bool)
        for d in dn:
            U |= vec[d] & vec[d][perm]
        out[t] = (T2, int(U.sum()))
    return int(ALL.sum()), int(A.sum()), out


def lean_div(a, b):
    return 0 if b == 0 else a // b
