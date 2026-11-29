"""Sums over patterns in shape (1b), by family.  Method and weights of the first text's sums3.py (rewritten here):
a plain list of the patterns with N = G + P - 1 <= NP; the patterns with NP < N <= 61 at the first text's weight
2^-(N-2) by its product formula; N >= 63: its tail 5.5e-5.  Exact fractions; decimals rounded up."""
import sys, math
from fractions import Fraction as Fr
NP = int(sys.argv[1]) if len(sys.argv) > 1 else 33
def primes_upto(n): return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p**0.5) + 1, 2))]
half = Fr(1, 2)
def patterns(nmax):
    pr = primes_upto(nmax); out = []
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
        if (p, j) == (3, 1): return Fr(17, 128)
        if (p, j) == (5, 1): return Fr(257, 32768)
        return half**(G - 1) * Fr(1, 4**(p - 2))
    w = half**(G - 1)
    for p, j in pat: w *= Fr(1, 2**(p - 2))
    return w
def w1b(pat, G, c3p=None):
    """c3p: the weight of the patterns {3: rank 1, p: rank 1} is c3p(p) (default: Lemma P', 5 * 4^-(p-1))"""
    if pat == ((3, 2),): return Fr(17, 512)
    if len(pat) == 2 and pat[0] == (3, 1) and pat[1][1] == 1:
        p = pat[1][0]; return min(base(pat, G), c3p(p) if c3p else 5 * Fr(1, 4**(p - 1)))
    return base(pat, G)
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
    s = Fr(0)
    for P in PR:
        for g in range(1, hi - P + 2):
            N = g + P - 1
            if lo < N <= hi: s += Fr(1, 2**(N - 2)) * (Hc(P, g) - Hc(P, g - 1))
    return s
def up(x, k=6): return math.ceil(float(x) * 10**k + 1e-9) / 10**k
pats = patterns(NP); mid = old_between(NP, 61); TAIL = Fr(55, 10**6); rest = mid + TAIL
is3pow = lambda p: len(p) == 1 and p[0][0] == 3
rk3 = lambda p: dict(p).get(3, 0)
print(f"{len(pats)} patterns with N <= {NP}; rest (N > {NP}, all patterns, first text's weights and tail) < {up(rest, 7)}")
full = sum(w1b(p, G) for p, G in pats) + rest
print(f"shape (1b), all patterns: < {up(full)} (first text: 0.267958); powers of 3 in the list: {float(sum(w1b(p, G) for p, G in pats if is3pow(p))):.6f}; 287/1536 = {float(Fr(287, 1536)):.6f}")
non3 = [(p, G) for p, G in pats if not is3pow(p)]
print(f"not powers of 3, in the list: {float(sum(w1b(p, G) for p, G in non3)):.6f};  with rest: < {up(sum(w1b(p, G) for p, G in non3) + rest)};  full - 287/1536 = {float(full - Fr(287, 1536)):.7f}")
print("\nby the set of primes (list only):")
fam = {}
for p, G in non3:
    key = tuple(q for q, j in p); fam[key] = fam.get(key, 0) + w1b(p, G)
for key, v in sorted(fam.items(), key=lambda kv: -kv[1])[:14]: print(f"   {str(key):16s} {float(v):.6f}")
print("by the rank of 3 (list only):")
for lab, f in (("3 absent", lambda p: rk3(p) == 0), ("rank 1", lambda p: rk3(p) == 1), ("rank 2", lambda p: rk3(p) == 2), ("rank >= 3", lambda p: rk3(p) >= 3)):
    print(f"   {lab:10s} {float(sum(w1b(p, G) for p, G in non3 if f(p))):.6f}")
print("largest terms:", [(str(p), str(w1b(p, G))) for p, G in sorted(non3, key=lambda t: -w1b(*t))[:16]])
print("\nU_1 := sum over the patterns that are not powers of 3 and have rank of 3 at most 1, shape (1b) weights, with rest:")
variants = [("Lemma P' (5*4^-(p-1) = 20*4^-p)", None), ("15 at 3/256 (first text 7b, n_1 = n_2 = 2), other p as Lemma P'", lambda p: Fr(3, 256) if p == 5 else 5 * Fr(1, 4**(p - 1))),
            ("8 * 4^-p", lambda p: 8 * Fr(1, 4**p)), ("6 * 4^-p", lambda p: 6 * Fr(1, 4**p)), ("4 * 4^-p  (statement (M) for p = 5)", lambda p: 4 * Fr(1, 4**p)), ("3 * 4^-p", lambda p: 3 * Fr(1, 4**p)), ("2 * 4^-p  (Proposition O's value)", lambda p: 2 * Fr(1, 4**p))]
for lab, c in variants:
    U1 = sum(w1b(p, G, c) for p, G in non3 if rk3(p) <= 1) + rest
    print(f"   {lab:66s} U_1 < {up(U1)}   1 + 1/8 + U_1 + 0.248953/4 < {up(Fr(9, 8) + U1 + Fr(248953, 4 * 10**6))}   fours: 1 + 17/128 + U_1 + (9/64) 0.248953 < {up(1 + Fr(17, 128) + U1 + Fr(9, 64) * Fr(248953, 10**6))}  (4,2): {up(1 + Fr(1, 8) + U1 + Fr(3, 16) * Fr(248953, 10**6))}")
    print(f"   {'':66s} exact U_1 = {U1}" if c is None else "", end="\n" if c is None else "")
