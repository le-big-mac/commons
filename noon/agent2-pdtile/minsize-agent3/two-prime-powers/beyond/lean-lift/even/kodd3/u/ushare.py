# ushare.py -- K_other of a decoration with the exact single structure at every prime of its modulus,
# from Lemma U1: values are v_1 + sum_{p in S} e_p p over the sets S of flat primes with no element shared inside S.
# A decoration is given by its "types": dict {tuple of primes (sorted): number of elements nonzero exactly at these primes},
# with sum over the types containing p equal to p - 1.  Exact integers / fractions.
import itertools, sys
from fractions import Fraction
import numpy as np

def family_types(primes):
    return {(p,): p - 1 for p in primes}

def check_types(primes, types):
    for p in primes:
        assert sum(n for T, n in types.items() if p in T) == p - 1, (p, types)
    return sum(types.values())

def law(primes, types):
    """integer array of shape (3,)*n: 2^r * P(config), digit 0 = not flat, 1 = flat with sign +, 2 = flat with sign -"""
    n = len(primes); r = check_types(primes, types)
    idx = {p: i for i, p in enumerate(primes)}
    tl = [(tuple(idx[p] for p in T), m) for T, m in types.items() if m > 0]
    Q = np.empty((3,) * n, dtype=object)
    for c in itertools.product(range(3), repeat=n):
        touched = 0; ok = True
        for T, m in tl:
            s = {c[i] for i in T if c[i]}
            if len(s) > 1: ok = False; break
            if s: touched += m
        Q[c] = (1 << (r - touched)) if ok else 0
    # Moebius: "not flat" = unconstrained - flat(+) - flat(-)
    for ax in range(n):
        sl0 = [slice(None)] * n; sl1 = list(sl0); sl2 = list(sl0)
        sl0[ax] = 0; sl1[ax] = 1; sl2[ax] = 2
        Q[tuple(sl0)] = Q[tuple(sl0)] - Q[tuple(sl1)] - Q[tuple(sl2)]
    return Q, r

def counts(primes, types, parity=1):
    """N[c] = number of distinct sums over the subsets S of the flat primes with |S| = parity (mod 2), no shared element inside S"""
    n = len(primes)
    idx = {p: i for i, p in enumerate(primes)}
    edges = set()
    for T, m in types.items():
        if m > 0:
            for a, b in itertools.combinations(T, 2): edges.add((idx[a], idx[b]))
    N = np.zeros((3,) * n, dtype=np.int64)
    pr = np.array(primes, dtype=np.int64)
    for k in range(0, n + 1):
        for F in itertools.combinations(range(n), k):
            subs = []
            for j in range(parity, k + 1, 2):
                for S in itertools.combinations(F, j):
                    if any((a, b) in edges for a, b in itertools.combinations(S, 2)): continue
                    subs.append(S)
            if parity == 0 and not subs: subs = [()]
            if not subs: continue
            A = np.zeros((len(subs), n), dtype=np.int64)
            for i, S in enumerate(subs): A[i, list(S)] = 1
            E = np.array(list(itertools.product((1, -1), repeat=k)), dtype=np.int64).reshape(2 ** k, k)  # 2^k x k
            full = np.zeros((E.shape[0], n), dtype=np.int64)
            full[:, list(F)] = E
            sums = (full * pr) @ A.T
            sums.sort(axis=1)
            cnt = 1 + (sums[:, 1:] != sums[:, :-1]).sum(axis=1)
            digits = np.zeros((E.shape[0], n), dtype=np.int64)
            digits[:, list(F)] = np.where(E == 1, 1, 2)
            N[tuple(digits.T)] = cnt
    return N

def K_other(primes, types):
    Q, r = law(primes, types)
    N = counts(primes, types, 1)
    tot = 0
    for c in itertools.product(range(3), repeat=len(primes)):
        if N[c]: tot += int(Q[c]) * int(N[c])
    return Fraction(tot, 1 << r)

def K_same(primes, types):
    Q, r = law(primes, types)
    N = counts(primes, types, 0)
    tot = 0
    for c in itertools.product(range(3), repeat=len(primes)):
        tot += int(Q[c]) * max(int(N[c]), 1)
    return Fraction(tot, 1 << r)

if __name__ == "__main__":
    for primes, want in [([3, 5, 7], Fraction(337, 512)), ([3, 5, 7, 11], Fraction(86549, 131072)),
                         ([3, 5, 11, 13], Fraction(21058579, 33554432)), ([3, 5, 7, 11, 13], Fraction(354788671, 536870912))]:
        k = K_other(primes, family_types(primes))
        print(primes, "family K_other", k, "OK" if k == want else "MISMATCH", " K_same", K_same(primes, family_types(primes)))
