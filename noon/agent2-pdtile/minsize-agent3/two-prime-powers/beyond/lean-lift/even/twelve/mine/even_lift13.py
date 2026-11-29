"""agent3, 29 November 2026.  Can the thirteen-element multiset with 1260 bad signings on Z_15015 be lifted to Z_30030
so that the number of bad signings doubles?  A signing is bad on Z_(2L), L odd, iff it or its twist by the parities of
the elements is bad for the reduction modulo L.  Here: the bad set modulo L from the definition (integer slices, every
divisor of L); a search over the 8192 parity patterns for one whose twist of the bad set misses the bad set; and a
count on Z_(2L) of the lifted multiset from the definition, every divisor of 2L, the even ones too, by the same slice
criterion with the prime 2 among the primes (the slices by parity must be equal, as 1 + (-1) = 0)."""
from itertools import product
def primes_of(d):
    out = []; p = 2
    while d > 1:
        if d % p == 0: out.append(p); d //= p
        else: p += 1
    return out
def vanishes(w, ps):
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
def bad_set(B, L):
    P = primes_of(L); assert all(L % (p * p) for p in P)
    subsets = [tuple(p for p, u in zip(P, bits) if u) for bits in product((0, 1), repeat=len(P))]
    res = {S: [tuple(b % p for p in S) for b in B] for S in subsets}
    bad = set()
    for eps in product((1, -1), repeat=len(B)):
        for S, rr in res.items():
            w = {}
            for e, k in zip(eps, rr): w[k] = w.get(k, 0) + e
            if vanishes(w, list(S)): bad.add(eps); break
    return bad
if __name__ == '__main__':
    for B, n, want in (([0, 1, 2, 3, 9], 30, 16), ([0, 3, 9, 12, 32, 141, 202], 210, 56), ([0, 0, 0, 90, 106, 107, 108, 144, 180], 210, 192)):
        c = len(bad_set(B, n)); print('known:', B, 'on Z_%d:' % n, c, '(expected %d)' % want, 'EQUAL' if c == want else 'DIFFERENT')
    B = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]; L = 15015
    bad = bad_set(B, L); print('thirteen on Z_%d:' % L, len(bad), 'bad signings of', 2 ** len(B), flush=True)
    ok = []
    for chi in product((1, -1), repeat=len(B)):
        if not any(tuple(e * c for e, c in zip(eps, chi)) in bad for eps in bad): ok.append(chi)
    print('   parity patterns whose twist of the bad set misses the bad set:', len(ok), 'of', 2 ** len(B), flush=True)
    if ok:
        chi = ok[0]
        B2 = sorted((b if ((b % 2 == 1) == (c == -1)) else b + L) % (2 * L) for b, c in zip(B, chi))
        assert sorted(x % L for x in B2) == sorted(B)
        c2 = len(bad_set(B2, 2 * L))
        print('   example on Z_%d:' % (2 * L), B2, ': bad signings counted from the definition:', c2, 'of', 2 ** len(B), '=', 'twice %d' % len(bad) if c2 == 2 * len(bad) else 'NOT twice')
