"""Sums over patterns for the four shapes of section 6b.  Exact fractions.
Plain list of all patterns with N(d*) = G + P - 1 <= NP; the patterns with NP < N <= 61 are bounded by the first
text's weight 2^-(N-2) (summed exactly by its product formula) and those with N >= 63 by its tail 5.5e-5.
Weights (G = max_p (1 + (j_p - 1)(p - 1)), G3 = 1 + 2 (j_3 - 1)):
  base:  composite 2^-(G-1) prod 2^-(p-2);  p^j: 2^-(G-1) 4^-(p-2);  pattern 3: 17/128;  pattern 5: 257/32768 (Lemma E5)
  (1b)   first live level of 3 with one cell, not silent (n_1, n_2 >= 2 even after division):
         pattern 9: 17/512 (Lemma E9);  patterns {3: rank 1, p: rank 1}, p >= 5: 5 * 4^-(p-1) (Lemma P')
  (1c)   first live level of 3 with k3 >= 2 cells: every pattern containing 3 has at least max(G, G3 + 1) cells;
         pattern 3: 1/8
  (1a)   first live level silent: pattern 3 removed;   (0) no live level of 3: patterns without 3."""
import sys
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
def base(pat, G, e5=True):
    if len(pat) == 1:
        p, j = pat[0]
        if (p, j) == (3, 1): return Fr(17, 128)
        if (p, j) == (5, 1) and e5: return Fr(257, 32768)
        return half**(G - 1) * Fr(1, 4**(p - 2))
    w = half**(G - 1)
    for p, j in pat: w *= Fr(1, 2**(p - 2))
    return w
def w1b(pat, G):
    if pat == ((3, 2),): return Fr(17, 512)
    if len(pat) == 2 and pat[0] == (3, 1) and pat[1][1] == 1: return min(base(pat, G), 5 * Fr(1, 4**(pat[1][0] - 1)))
    return base(pat, G)
def w1c(pat, G):
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    G2 = max(G, 1 + 2 * (d[3] - 1) + 1)
    if len(pat) == 1: return half**(G2 - 1) * Fr(1, 4)
    w = half**(G2 - 1)
    for p, j in pat: w *= Fr(1, 2**(p - 2))
    return w
# first text's weights for NP < N <= 61, by its product formula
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
pats = patterns(NP)
mid = old_between(NP, 61); TAIL = Fr(55, 10**6); rest = mid + TAIL
print(f"{len(pats)} patterns with N <= {NP}; first text's weights for {NP} < N <= 61: {float(mid):.3e}; tail N >= 63: 5.5e-05")
S = {}
S['all, as in Theorem 1 (pattern 5 at 1/64)'] = sum(base(p, G, e5=False) for p, G in pats) + rest
S['all, pattern 5 at 257/32768'] = sum(base(p, G) for p, G in pats) + rest
S['(0)  no live level of 3'] = sum(base(p, G) for p, G in pats if 3 not in dict(p)) + rest
S['(1a) first live level of 3 silent'] = sum(base(p, G) for p, G in pats if p != ((3, 1),)) + rest
S['(1b) one cell at the first live level of 3, not silent'] = sum(w1b(p, G) for p, G in pats) + rest
S['(1c) two cells or more at the first live level of 3'] = sum(w1c(p, G) for p, G in pats) + rest
S['rank of 3 at most 1 (pattern 5 at 257/32768)'] = sum(base(p, G) for p, G in pats if dict(p).get(3, 0) <= 1) + rest
for k, v in S.items(): print(f"{k:62s} < {float(v) + 5e-7:.6f}    1 + sum < {1 + float(v) + 5e-7:.6f}")
print("sqrt(pi/2) - 1 = 0.253314")
print("largest terms in (1b):", sorted(((float(w1b(p, G)), p) for p, G in pats), reverse=True)[:14])
print("largest terms in (1c):", sorted(((float(w1c(p, G)), p) for p, G in pats), reverse=True)[:14])
