"""A reader's program, written from the definition.  A signing eps of a multiset D (m residues modulo an odd L) is
BAD if Q(X) = sum_i eps_i X^(b_i) vanishes at some root of unity of order d dividing L (d = 1 included).
Criterion used here (exact integers, no polynomial reduction): Q(zeta_d) = 0 iff
   N_d(eps) := sum over k prime to d of |Q(zeta_d^k)|^2 = 0   (all conjugates vanish together; a sum of squares),
and N_d(eps) = eps^T G_d eps with G_d[i, j] = c_d(b_i - b_j), the Ramanujan sum
   c_d(t) = sum over e dividing gcd(d, t) of mu(d/e) * e.
The WHOLE multiset is signed: no splitting into a heavy element and the rest."""
import numpy as np
from math import gcd
from fractions import Fraction as Fr
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def mobius(n):
    res, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            res = -res
        p += 1
    if n > 1: res = -res
    return res
_rs = {}
def ramanujan(d, t):
    t %= d; key = (d, t)
    if key not in _rs:
        g = gcd(d, t) if t else d
        _rs[key] = sum(mobius(d // e) * e for e in divisors(g))
    return _rs[key]
def gram(D, d): return np.array([[ramanujan(d, bi - bj) for bj in D] for bi in D], dtype=np.int64)
def bad_count(D, L, chunk=1 << 15):
    """number of bad signings among the 2^m signings of the whole multiset D on Z_L"""
    D = [b % L for b in D]; m = len(D); Gs = [gram(D, d) for d in divisors(L)]; total = 0
    sh = np.arange(m, dtype=np.int64)[None, :]
    for start in range(0, 1 << m, chunk):
        idx = np.arange(start, min(start + chunk, 1 << m), dtype=np.int64)
        A = 1 - 2 * ((idx[:, None] >> sh) & 1)
        bad = np.zeros(len(idx), dtype=bool)
        for G in Gs:
            N = ((A @ G) * A).sum(axis=1)
            assert N.min() >= 0
            bad |= (N == 0)
        total += int(bad.sum())
    return total
def bad_count_float(D, L):
    """the same by floating-point evaluation at the roots of unity (a guard on the criterion; small cases only)"""
    D = [b % L for b in D]; m = len(D)
    idx = np.arange(1 << m, dtype=np.int64); A = 1 - 2 * ((idx[:, None] >> np.arange(m)[None, :]) & 1)
    bad = np.zeros(len(idx), dtype=bool)
    for d in divisors(L):
        z = np.exp(2j * np.pi * (np.array(D) % d) / d); bad |= (np.abs(A @ z) < 1e-7)
    return int(bad.sum())
def share(D, L): return Fr(bad_count(D, L), 2 ** len(D))
if __name__ == '__main__':
    import random
    random.seed(5)
    print('known small cases:', share([0, 1, 2], 3), share([0, 0, 1, 2], 3), share([0, 0, 1, 1, 2, 2], 3), share([4, 11], 15))
    n = 0
    for _ in range(60):
        L = random.choice([3, 5, 9, 15, 21, 27, 45, 105]); m = random.randint(2, 10)
        D = [random.choice([0, 0, random.randrange(L), (L // random.choice([p for p in (3, 5, 7) if L % p == 0])) * random.randrange(7)]) % L for _ in range(m)]
        a, b = bad_count(D, L), bad_count_float(D, L); assert a == b, (D, L, a, b); n += 1
    print('exact criterion = floating-point evaluation on', n, 'random multisets')
