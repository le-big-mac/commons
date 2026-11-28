"""A second computation of K_same for a decoration with multiplicities, by a different test of "Q(zeta_d) is an integer":
arithmetic modulo a prime q = 1 (mod L).  F_q contains the L-th roots of unity; for a divisor d and three primitive
d-th roots w in F_q (w = g^((L/d) u), u = 1 and two other units), a state counts at d with the value v if
sum_j t_j w^(b_j) = -v (mod q) for the same integer v, |v| <= r, at all three.  A true integer value always passes
(no state can be lost); a state that is not an integer could pass only by an accident modulo q at three roots at once
(q is about 10^9), so this is a cross-check of kmult.py, not a proof.  No floating point, no reduction modulo Phi_d.
usage: modcheck.py L b1^k1,b2^k2,...
"""
import sys, random
from fractions import Fraction
from math import comb, gcd
import numpy as np


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def main(L, D):
    m = {}
    for b, k in D:
        m[b % L] = m.get(b % L, 0) + k
    res = sorted(m); mult = [m[b] for b in res]; r = sum(mult); nres = len(res)
    q = (1 << 30) // L * L + 1
    while not is_prime(q):
        q += L
    primes = [p for p in range(3, L + 1, 2) if L % p == 0 and is_prime(p)]
    rng = random.Random(11)
    while True:
        g = pow(rng.randrange(2, q), (q - 1) // L, q)
        if all(pow(g, L // p, q) != 1 for p in primes):
            break
    ds = [d for d in range(2, L + 1) if L % d == 0]
    roots = {}
    for d in ds:
        us = [1]
        while len(us) < 3 and len(us) < sum(1 for u in range(1, d) if gcd(u, d) == 1):
            u = rng.randrange(1, d)
            if gcd(u, d) == 1 and u not in us:
                us.append(u)
        roots[d] = [np.array([pow(g, (L // d) * u * b, q) for b in res], dtype=np.int64) for u in us]
    radix = [k + 1 for k in mult]
    nstates = 1
    for x in radix:
        nstates *= x
    wtab = [np.array([comb(k, i) for i in range(k + 1)], dtype=np.int64) for k in mult]
    total = 0
    chunk = 1 << 18
    for start in range(0, nstates, chunk):
        idx = np.arange(start, min(nstates, start + chunk), dtype=np.int64)
        n = len(idx)
        T = np.empty((n, nres), dtype=np.int64); W = np.ones(n, dtype=np.int64)
        rem = idx.copy()
        for j in range(nres):
            dig = rem % radix[j]; rem //= radix[j]
            T[:, j] = 2 * dig - mult[j]; W *= wtab[j][dig]
        v1 = -T.sum(axis=1)
        vals = [v1]
        cnt = np.ones(n, dtype=np.int64)          # v1 always counts (parity r)
        for d in ds:
            a = [(T @ w) % q for w in roots[d]]
            ok = np.ones(n, dtype=bool)
            for x in a[1:]:
                ok &= (x == a[0])
            sym = np.where(a[0] > q // 2, a[0] - q, a[0])      # the value of Q, as a small integer if it is one
            ok &= (np.abs(sym) <= r)
            v = np.where(ok, -sym, 10 ** 6)
            new = ok & ((v - r) % 2 == 0)
            for u in vals:
                new &= (u != v)
            cnt += new
            vals.append(v)
        total += int((W * cnt).sum())
    return Fraction(total, 2 ** r), q


if __name__ == '__main__':
    a = sys.argv[1:]
    for i in range(0, len(a), 2):
        L = int(a[i]); D = []
        for tok in a[i + 1].split(','):
            b, k = (tok.split('^') + ['1'])[:2]
            D.append((int(b), int(k)))
        ks, q = main(L, D)
        print(f"Z_{L} r={sum(k for b, k in D)}: K_same = {ks} = {float(ks):.8f}   (modulo the prime {q})", flush=True)
