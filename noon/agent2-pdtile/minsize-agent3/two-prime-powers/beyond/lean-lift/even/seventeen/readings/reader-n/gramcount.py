# Reader's own count of bad signings, from the definition, in exact integer arithmetic.
#
# A signing eps of the multiset B on Z_n is bad at the divisor d of n if  sum_b eps_b zeta^b = 0  for a primitive d-th
# root of unity zeta (one primitive root is enough: the others are its conjugates).
#
# Method (shares nothing with the author's programs; no polynomial remainders, no primes, no transforms):
#   Z[zeta_d] is the tensor product over the prime powers q = p^k exactly dividing d of Z[x]/(Phi_q(x)), and
#   zeta^b = prod_q zeta_q^(b mod q) for the primitive d-th root zeta = prod_q zeta_q.  In Z[x]/(Phi_q), with the basis
#   x^0 .. x^(phi(q)-1), x^a is the unit vector e_a if a < phi(q), and otherwise (a = (p-1)p^(k-1) + r)
#   x^a = -(x^r + x^(r+p^(k-1)) + ... + x^(r+(p-2)p^(k-1))),  because Phi_q(x) = 1 + x^(p^(k-1)) + ... + x^((p-1)p^(k-1)).
#   So zeta^b is an integer vector v_b = tensor of the vectors t_q(b mod q), and the signed sum vanishes iff
#   sum_b eps_b v_b = 0 in Z^phi(d).  With G = (v_b . v_c) (the Gram matrix, an m x m integer matrix,
#   G = entrywise product over q of the Gram matrices of the t_q), |sum eps_b v_b|^2 = eps G eps^T, and
#   sum eps_b v_b = 0  iff  eps G = 0.   Everything is integers of absolute value below 2^40: float64 is exact here,
#   and the test "eps G = 0" is carried out in int64 after rounding is not needed (products of small integers).
#
# usage: gramcount.py LABEL n b1,b2,...   [detail]
import sys, time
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
    for p, k in factor(n).items():
        ds = [d * p ** j for d in ds for j in range(k + 1)]
    return sorted(ds)


def tvec(a, p, k):
    q = p ** k
    ph = q - q // p
    v = np.zeros(ph, dtype=np.int64)
    a %= q
    if a < ph:
        v[a] = 1
    else:
        r = a - ph
        step = q // p
        for t in range(p - 1):
            v[r + t * step] = -1
    return v


def gram(B, d):
    m = len(B)
    G = np.ones((m, m), dtype=np.int64)
    for p, k in factor(d).items():
        T = np.array([tvec(b, p, k) for b in B], dtype=np.int64)
        G *= T @ T.T
    return G


def signings(m, lo, hi):
    idx = np.arange(lo, hi, dtype=np.int64)
    S = np.empty((hi - lo, m), dtype=np.float64)   # entries +1, -1: exact
    for j in range(m):
        S[:, j] = 1 - 2 * ((idx >> j) & 1)
    return S


def count(B, n, detail=False, chunk=1 << 17):
    m = len(B)
    ds = divisors(n)
    Gs = [gram(B, d) for d in ds]
    # the products S @ G are sums of at most m integers of absolute value at most phi(d) < 2^18: exact in float64
    assert all(int(np.abs(G).max()) * m < 2 ** 50 for G in Gs)
    Gs = [G.astype(np.float64) for G in Gs]
    N = 1 << m
    total = 0
    first = {}
    odd = n
    while odd % 2 == 0:
        odd //= 2
    kinds = {'odd': 0, 'twice': 0, 'four': 0, 'odd_or_twice': 0, 'higher': 0}
    for lo in range(0, N, chunk):
        hi = min(N, lo + chunk)
        S = signings(m, lo, hi)
        least = np.zeros(hi - lo, dtype=np.int64)
        k_odd = np.zeros(hi - lo, dtype=bool)
        k_two = np.zeros(hi - lo, dtype=bool)
        k_four = np.zeros(hi - lo, dtype=bool)
        k_hi = np.zeros(hi - lo, dtype=bool)
        for d, G in zip(ds, Gs):
            z = ~np.any(S @ G, axis=1)
            least[(least == 0) & z] = d
            if d % 2 == 1:
                k_odd |= z
            elif d % 4 == 2:
                k_two |= z
            elif d % 8 == 4:
                k_four |= z
            else:
                k_hi |= z
        bad = least > 0
        total += int(bad.sum())
        kinds['odd'] += int(k_odd.sum())
        kinds['twice'] += int(k_two.sum())
        kinds['four'] += int(k_four.sum())
        kinds['higher'] += int(k_hi.sum())
        kinds['odd_or_twice'] += int((k_odd | k_two).sum())
        if detail:
            u, c = np.unique(least[bad], return_counts=True)
            for a, b in zip(u, c):
                first[int(a)] = first.get(int(a), 0) + int(b)
    return total, kinds, first, len(ds)


if __name__ == '__main__':
    label = sys.argv[1]
    n = int(sys.argv[2])
    B = [int(x) for x in sys.argv[3].split(',')]
    detail = len(sys.argv) > 4
    t0 = time.time()
    total, kinds, first, nd = count(B, n, detail)
    dt = time.time() - t0
    print(f"{label}: m={len(B)} n={n} divisors={nd} BAD={total} of {1 << len(B)}  seconds={dt:.1f}")
    print(f"   bad at some odd divisor: {kinds['odd']}; at some divisor 2*odd: {kinds['twice']}; at some divisor 4*odd: "
          f"{kinds['four']}; at some divisor 8k: {kinds['higher']}; at an odd divisor or twice one: {kinds['odd_or_twice']}")
    if detail:
        print("   by least divisor at which bad:", dict(sorted(first.items())))
    print("   multiset:", B)
