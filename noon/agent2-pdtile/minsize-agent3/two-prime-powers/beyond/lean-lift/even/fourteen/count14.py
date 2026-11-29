"""agent3, 29 November 2026.  Exact count of the bad signings of a multiset B on Z_n (n odd or even): a signing is bad if
the signed sum vanishes at some n-th root of unity, that is, if for some divisor d of n the polynomial sum eps_b X^b is
divisible by Phi_d.  Reduction modulo Phi_d by the integer vectors of X^j mod Phi_d (eng.redmat); all signings with the
first sign +, doubled.  The products are made in float64, where the integers that occur (at most 14 or 20 terms times
small coefficients) are exact."""
import numpy as np
import eng
_signs = {}
def signs(r):
    if r not in _signs:
        idx = np.arange(1 << (r - 1), dtype=np.int64)
        A = np.ones((len(idx), r), dtype=np.float64)
        A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(r - 1)[None, :]) & 1)
        _signs[r] = A
    return _signs[r]
_red = {}
def red(d):
    if d not in _red: _red[d] = eng.redmat(d).astype(np.float64)
    return _red[d]
def bad_mask(B, n):
    r = len(B); A = signs(r); bad = np.zeros(A.shape[0], dtype=bool)
    for d in eng.divisors(n):
        M = np.zeros((r, d), dtype=np.float64)
        for i, b in enumerate(B): M[i, b % d] += 1
        rem = A @ (M @ red(d))
        bad |= ~np.any(rem != 0, axis=1)
    return bad
def count(B, n): return 2 * int(bad_mask(B, n).sum())
if __name__ == '__main__':
    for B, n, want in (([2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45, 292), ([5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45, 1078),
                       ([9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110], 135, 4038), ([0, 1, 2, 3, 9], 15, 8), ([0, 0, 0, 1], 2, 12),
                       ([5, 22, 22, 26, 26, 38, 38, 50, 72, 72, 74, 74], 90, 2156)):
        c = count(B, n); print(len(B), 'elements on Z_%d:' % n, c, 'expected', want, 'EQUAL' if c == want else 'DIFFERENT')
