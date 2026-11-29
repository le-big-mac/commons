"""Sums over the patterns without the prime 3 (exact fractions).  The enumeration of patterns and the base weights are
those of the first text's sums3.py (kconst/one), written again here; the joint weights are this text's."""
import sys
from fractions import Fraction as Fr
NP = int(sys.argv[1]) if len(sys.argv) > 1 else 33
def primes_upto(n): return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p**0.5) + 1, 2))]
half = Fr(1, 2)
def patterns(nmax):
    pr = [p for p in primes_upto(nmax) if p != 3]; out = []
    def rec(i, cur):
        if i == len(pr):
            if cur:
                G = max(1 + (j - 1) * (p - 1) for p, j in cur); P = cur[-1][0]
                if G + P - 1 <= nmax: out.append((tuple(cur), G))
            return
        p = pr[i]; rec(i + 1, cur); j = 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= nmax:
            rec(i + 1, cur + [(p, j)]); j += 1
    rec(0, []); return out
def base(pat, G):
    if len(pat) == 1:
        p, j = pat[0]
        if (p, j) == (5, 1): return Fr(257, 32768)
        return half**(G - 1) * Fr(1, 4**(p - 2))
    w = half**(G - 1)
    for p, j in pat: w *= Fr(1, 2**(p - 2))
    return w
PR = primes_upto(61)
def J(q, g): return 1 + (g - 1) // (q - 1)
def Hc(P, g):
    if g < 1: return 0
    v = J(P, g)
    for q in PR:
        if q >= P: break
        v *= 1 + J(q, g)
    return v
def old_between(lo, hi):
    # first text's weights 2^-(N-2) over ALL patterns (with 3 too) with lo < N <= hi: an upper bound for those without 3
    s = Fr(0)
    for P in PR:
        for g in range(1, hi - P + 2):
            N = g + P - 1
            if lo < N <= hi: s += Fr(1, 2**(N - 2)) * (Hc(P, g) - Hc(P, g - 1))
    return s
if __name__ == "__main__":
    pats = patterns(NP)
    mid = old_between(NP, 61); TAIL = Fr(55, 10**6); rest = mid + TAIL
    print(f"{len(pats)} patterns without 3 with N <= {NP}; first text's weights for {NP} < N <= 61 (all patterns): {float(mid):.3e}; tail 5.5e-05")
    tot = sum(base(p, G) for p, G in pats)
    print("base sum over patterns without 3, N <= NP:", tot, float(tot), " with rest:", float(tot + rest))
    pp = sum(base(p, G) for p, G in pats if len(p) == 1)
    print("prime powers:", float(pp), " composite:", float(tot - pp))
    for q in (5, 7, 11, 13, 17):
        s = sum(base(p, G) for p, G in pats if len(p) == 1 and p[0][0] == q); print(" powers of", q, float(s), s)
    two11 = sum(base(p, G) for p, G in pats if len(p) == 2 and p[0][1] == 1 and p[1][1] == 1)
    print("two primes, ranks 1,1:", float(two11))
    with5 = sum(base(p, G) for p, G in pats if dict(p).get(5, 0) >= 1); print("patterns containing 5:", float(with5))
    print("largest terms:")
    for w, p, G in sorted(((base(p, G), p, G) for p, G in pats), reverse=True)[:30]: print("  ", p, "G =", G, w, float(w))
