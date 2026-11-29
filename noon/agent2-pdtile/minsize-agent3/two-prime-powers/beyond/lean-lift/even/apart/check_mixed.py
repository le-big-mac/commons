"""agent3, 29 November 2026.  An independent count, from the definition, of the bad signings of a whole multiset
on a squarefree odd modulus: a signed multiset vanishes at a primitive d-th root of unity if and only if, for a
prime p dividing d, the p slices (by residue modulo p) are equal as elements of Z[zeta_(d/p)], that is, each
difference of two slices vanishes at a primitive (d/p)-th root (1, zeta_p, ..., zeta_p^(p-2) are a basis over
Q(zeta_(d/p)) when p does not divide d/p).  Integer weights, no floating point, nothing shared with eng.py/eng2.py."""
import sys
from itertools import product
def primes_of(d):
    out = []; p = 3
    while d > 1:
        if d % p == 0: out.append(p); d //= p
        else: p += 2
    return out
def vanishes(w, ps):
    # w: dict residue-tuple (one residue per prime of ps) -> integer weight
    if not ps: return sum(w.values()) == 0
    p = ps[0]; sl = [dict() for _ in range(p)]
    for key, c in w.items():
        if c: s = sl[key[0]]; s[key[1:]] = s.get(key[1:], 0) + c
    base = sl[0]
    for t in range(1, p):
        diff = dict(base)
        for k, c in sl[t].items(): diff[k] = diff.get(k, 0) - c
        if not vanishes(diff, ps[1:]): return False
    return True
def count_bad(B, L):
    P = primes_of(L); assert all(L % (p * p) for p in P)
    subsets = [[p for p, u in zip(P, bits) if u] for bits in product((0, 1), repeat=len(P))]
    res = {tuple(S): [tuple(b % p for p in S) for b in B] for S in map(tuple, subsets)}
    bad = 0; m = len(B)
    for mask in range(1 << (m - 1)):          # first sign +; a signing and its negative are bad together
        eps = [1] + [1 if mask >> i & 1 else -1 for i in range(m - 1)]
        for S, rr in res.items():
            w = {}
            for e, k in zip(eps, rr): w[k] = w.get(k, 0) + e
            if vanishes(w, list(S)): bad += 2; break
    return bad
if __name__ == '__main__':
    from mixed import mixed
    which, heavy = sys.argv[1], int(sys.argv[2])
    cases = {'full_a': dict(zero11=(0, 1)), 'u357': dict(zero11=(), with11=False, with13=False)}
    D, L = mixed(**cases[which]); B = [0] * heavy + D
    print(which, 'heavy', heavy, 'm =', len(B), 'L =', L, 'bad signings:', count_bad(B, L), 'of', 2 ** len(B))
