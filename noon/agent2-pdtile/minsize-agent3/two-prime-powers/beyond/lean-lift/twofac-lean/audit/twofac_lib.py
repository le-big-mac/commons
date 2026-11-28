"""Audit of the Lean statement Pnq.card_badAt_le_choose_mul_choose: exact counting, own code.

A signing of exponents e_1..e_m is bad at d if the cyclotomic polynomial Phi_d divides sum_k s_k X^(e_k)
in Z[X] (s_k = +1 or -1).  Everything here is exact integer arithmetic (Python ints).

Three ways of counting the bad signings, to be compared with each other:
  count_bad_literal   every signing, the polynomial with the exponents as given, long division by Phi_d over Z
  count_bad_elements  every signing, vectors X^r mod Phi_d (r = e mod d), sums compared as integer tuples
  count_bad_classes   by classes with multiplicities: a class of n equal residues has signed sum T in
                      {-n, -n+2, .., n} with weight C(n, (n+T)/2); meet in the middle over the classes
"""
from itertools import product
from math import comb


def poly_divmod_monic(a, b):
    """quotient and remainder of a by the monic b; lists of ints, lowest degree first"""
    assert b[-1] == 1
    a = list(a)
    db = len(b) - 1
    q = [0] * max(len(a) - db, 0)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    return q, a[:db]


_cyc = {}


def cyclotomic(d):
    """Phi_d for d >= 1, from X^d - 1 = prod over k | d of Phi_k"""
    assert d >= 1
    if d not in _cyc:
        num = [-1] + [0] * (d - 1) + [1]
        for k in range(1, d):
            if d % k == 0:
                num, rem = poly_divmod_monic(num, cyclotomic(k))
                assert not any(rem)
        _cyc[d] = num
    return _cyc[d]


_vec = {}


def xpow_vectors(d):
    """the vectors of X^r modulo Phi_d for r = 0..d-1 (tuples of ints of length deg Phi_d)"""
    if d not in _vec:
        phi = cyclotomic(d)
        n = len(phi) - 1
        v = [0] * n
        # X^0 = 1; for d = 1 or 2 the degree is 1 and 1 is the vector (1,)
        v[0] = 1
        out = []
        for _ in range(d):
            out.append(tuple(v))
            w = [0] + v  # times X
            c = w[n]
            if c:
                for j in range(n + 1):
                    w[j] -= c * phi[j]
            assert w[n] == 0
            v = w[:n]
        # X^d = 1 modulo Phi_d
        assert tuple(v) == out[0], d
        _vec[d] = out
    return _vec[d]


BITS = 24
BASE = 1 << BITS
_enc = {}


def enc_table(d):
    """each vector of xpow_vectors(d) as one integer sum v_i * BASE^i; injective on integer combinations
    whose coefficients stay below BASE / 2 in absolute value (checked by the callers through `maxabs`)"""
    if d not in _enc:
        vs = xpow_vectors(d)
        mx = max(abs(c) for v in vs for c in v)
        _enc[d] = ([sum(c << (BITS * i) for i, c in enumerate(v)) for v in vs], mx)
    return _enc[d]


def count_bad_literal(d, exps):
    """all signings; polynomial with the exponents as given; long division by Phi_d over the integers"""
    phi = cyclotomic(d)
    top = max(exps) + 1 if exps else 1
    cnt = 0
    for signs in product((1, -1), repeat=len(exps)):
        poly = [0] * top
        for s, e in zip(signs, exps):
            poly[e] += s
        _, rem = poly_divmod_monic(poly, phi)
        if not any(rem):
            cnt += 1
    return cnt


def count_bad_elements(d, exps):
    """all signings; tuples modulo Phi_d"""
    vs = xpow_vectors(d)
    n = len(vs[0])
    cnt = 0
    vecs = [vs[e % d] for e in exps]
    for signs in product((1, -1), repeat=len(exps)):
        tot = [0] * n
        for s, v in zip(signs, vecs):
            for i in range(n):
                tot[i] += s * v[i]
        if not any(tot):
            cnt += 1
    return cnt


def _half(items):
    D = {0: 1}
    for v, n in items:
        w = [comb(n, j) for j in range(n + 1)]
        D2 = {}
        for s, c in D.items():
            key = s - n * v
            for j in range(n + 1):
                D2[key] = D2.get(key, 0) + c * w[j]
                key += 2 * v
        D = D2
    return D


def count_bad_classes(d, mult):
    """mult: list of (residue, n) with n >= 1 (a residue may occur twice); the number of signings of the
    sum(n) elements whose signed sum of X^residue vanishes modulo Phi_d"""
    E, mx = enc_table(d)
    m = sum(n for _, n in mult)
    assert 2 * m * mx < BASE // 2
    items = [(E[r % d], n) for r, n in mult]
    items.sort(key=lambda t: t[1])
    # split so that the two halves have dictionaries of similar size
    A, B = [], []
    sa = sb = 1
    for it in reversed(items):
        if sa <= sb:
            A.append(it)
            sa *= it[1] + 1
        else:
            B.append(it)
            sb *= it[1] + 1
    D1 = _half(A)
    D2 = _half(B)
    if len(D1) > len(D2):
        D1, D2 = D2, D1
    return sum(c * D2.get(-s, 0) for s, c in D1.items())


def bound(m, a):
    """the right-hand side of the Lean statement, with natural-number division"""
    return comb(a, a // 2) * comb(m - a, (m - a) // 2)
