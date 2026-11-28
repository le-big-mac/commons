# usage: python3 -I rank_example.py p q
# Reads no download.  Exact check of one example for statement (Y):
# D on Z_(pq) = each nonzero element of the subgroup of order p ONCE, each nonzero element of the subgroup of order q TWICE.
# Counts the signings for which Q(zeta) is an integer -v at a primitive pq-th root zeta with v of the parity other than r,
# and v different from the values at zeta^p and zeta^q.  Arithmetic is exact: an element of Z[x]/(Phi_pq) is reduced by
# polynomial division, and "is an integer" means the remainder is constant.
import sys, itertools
from fractions import Fraction

def cyclo(n):
    # Phi_n by dividing x^n - 1 by Phi_d for proper divisors d
    def polydiv(a, b):
        a = a[:]; q = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            c = a[i + len(b) - 1] // b[-1]
            q[i] = c
            for j, bj in enumerate(b): a[i + j] -= c * bj
        assert not any(a), "inexact"
        return q
    f = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0: f = polydiv(f, cyclo(d))
    return f

def reduce_mod(vec, phi):
    a = vec[:]
    while len(a) >= len(phi):
        c = a[-1]
        if c:
            off = len(a) - len(phi)
            for j, bj in enumerate(phi): a[off + j] -= c * bj
        a.pop()
    return a

def value_at(coeffs_by_exp, n, k, phi_cache):
    # value of sum c_b x^b at a primitive (n/gcd(k,n))-th root x = zeta^k, as a reduced polynomial in a primitive root of that order
    from math import gcd
    d = n // gcd(k, n)
    vec = [0] * d
    for b, c in coeffs_by_exp.items(): vec[(b * k // gcd(k, n)) % d] += c
    if d == 1: return [sum(vec)]
    if d not in phi_cache: phi_cache[d] = cyclo(d)
    return reduce_mod(vec, phi_cache[d])

def main():
    p, q = int(sys.argv[1]), int(sys.argv[2]); n = p * q
    D = [q * j for j in range(1, p)] + [p * j for j in range(1, q)] * 2
    r = len(D); cache = {}
    good = 0; integer_any = 0
    for eps in itertools.product((1, -1), repeat=r):
        co = {}
        for b, e in zip(D, eps): co[b] = co.get(b, 0) + e
        v1 = value_at(co, n, 1, cache)
        if any(v1[1:]): continue
        integer_any += 1
        v = -v1[0]
        if (v - r) % 2 == 0: continue
        vp = value_at(co, n, p, cache); vq = value_at(co, n, q, cache)
        if (not any(vp[1:]) and -vp[0] == v) or (not any(vq[1:]) and -vq[0] == v): continue
        good += 1
    # rank over Q of the distinct roots zeta^b (b in D) together with 1
    rows = []
    for b in sorted(set(D)) + [0]:
        rows.append([Fraction(x) for x in (value_at({b: 1}, n, 1, cache) + [0] * n)[:len(cache[n]) - 1]])
    rank = 0; m = [row[:] for row in rows]
    for col in range(len(m[0])):
        piv = next((i for i in range(rank, len(m)) if m[i][col] != 0), None)
        if piv is None: continue
        m[rank], m[piv] = m[piv], m[rank]
        for i in range(len(m)):
            if i != rank and m[i][col] != 0:
                f = m[i][col] / m[rank][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[rank])]
        rank += 1
    print(f"p={p} q={q} r={r} signings={2**r}")
    print(f"signings with an integer value at a primitive pq-th root: {integer_any}")
    print(f"signings in the event of (Y) (other parity, not the value at zeta^p nor zeta^q): {good}  probability {Fraction(good, 2**r)}")
    print(f"bound of (Y): 2^-({p}+{q}-3) = {Fraction(1, 2**(p+q-3))}")
    print(f"rank over Q of the distinct roots with 1: {rank}; subspace-lemma bound 2^-(rank-1) = {Fraction(1, 2**(rank-1))}")

main()
