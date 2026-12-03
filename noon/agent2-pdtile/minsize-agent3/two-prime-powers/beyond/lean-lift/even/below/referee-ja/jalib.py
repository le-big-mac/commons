# Referee ja, second look: exact cyclotomic helpers (written anew for the second look; integers only).
import numpy as np

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def _divmod_monic(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        qc = num[i + len(den) - 1]
        q[i] = qc
        for j, dc in enumerate(den):
            num[i + j] -= qc * dc
    return q, num[:len(den) - 1]

_phi = {}
def cyclo(d):
    if d not in _phi:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num, rem = _divmod_monic(num, cyclo(e))
                assert not any(rem)
        _phi[d] = num
    return _phi[d]

_vec = {}
def vecs(d):
    # row k: X^k modulo Phi_d in the basis 1, X, ..., X^(phi(d)-1)
    if d not in _vec:
        ph = cyclo(d)
        deg = len(ph) - 1
        rows = []
        for k in range(d):
            p = [0] * k + [1]
            if len(p) > deg:
                _, r = _divmod_monic(p, ph)
            else:
                r = p
            rows.append(r + [0] * (deg - len(r)))
        _vec[d] = np.array(rows, dtype=np.int64)
    return _vec[d]

_signs = {}
def signs(m):
    if m not in _signs:
        e = np.arange(2 ** m, dtype=np.int64)[:, None]
        i = np.arange(m, dtype=np.int64)[None, :]
        _signs[m] = 1 - 2 * ((e >> i) & 1)
    return _signs[m]

def bad_at(B, d):
    V = vecs(d)[[b % d for b in B], :]
    return ~(signs(len(B)) @ V).any(axis=1)
