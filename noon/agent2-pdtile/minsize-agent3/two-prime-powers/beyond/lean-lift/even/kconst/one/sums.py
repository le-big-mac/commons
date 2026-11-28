"""Pattern sums with the new weights.  Exact fractions.
A pattern is a nonempty finite set of odd primes with a rank j_p >= 1 each.
G = max_p (1 + (j_p-1)(p-1)), P = largest prime, N = G + P - 1 (first text).
old weight (first text, composite): 2^-(N-2) = 2^-(G-1) * 2^-(P-2)
new weight (composite): 2^-(G-1) * prod_p 2^-(p-2)
prime powers, same parity: 2^-(G-1) * 4^-(p-2)   (pattern 3: 17/128)
Sums are taken over the patterns with N <= NMAX exactly (by the product formula, and for small N also by a plain list);
the patterns with N > NMAX are bounded by the first text's tail."""
import sys
from fractions import Fraction as Fr
from itertools import product
def primes_upto(n):
    return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p**0.5) + 1, 2))]
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 61
PR = primes_upto(NMAX)
def J(q, g): return 1 + (g - 1) // (q - 1)          # ranks of q allowed when G <= g
def H(P, g, wt):
    """sum over patterns with largest prime P and G <= g of prod_p wt(p)"""
    if g < 1: return Fr(0)
    v = J(P, g) * wt(P)
    for q in PR:
        if q >= P: break
        v *= 1 + J(q, g) * wt(q)
    return v
def total(wt, cellw, nmax):
    """sum over all patterns with N = G+P-1 <= nmax of cellw^(G-1) * prod wt(p)"""
    s = Fr(0)
    for P in PR:
        for g in range(1, nmax - P + 2):
            if P + g - 1 > nmax: break
            s += cellw**(g - 1) * (H(P, g, wt) - H(P, g - 1, wt))
    return s
half = Fr(1, 2)
wnew = lambda p: Fr(1, 2**(p - 2))
# all patterns, new composite weight
allnew = total(wnew, half, NMAX)
# prime powers p^j: G = 1+(j-1)(p-1); N = j(p-1)+1 <= NMAX
pp_plain = Fr(0); pp_even = Fr(0); pp_list = []
for p in PR:
    j = 1
    while j * (p - 1) + 1 <= NMAX:
        G = 1 + (j - 1) * (p - 1)
        w1 = half**(G - 1) * wnew(p); w2 = half**(G - 1) * wnew(p)**2
        if p == 3 and j == 1: w2 = Fr(17, 128)
        pp_plain += w1; pp_even += w2
        if w2 > Fr(1, 5000): pp_list.append((p, j, w2))
        j += 1
comp_new = allnew - pp_plain
# old composite weight: 2^-(G-1) 2^-(P-2): count patterns with largest prime P and G = g
one = lambda p: Fr(1)
old_all = Fr(0)
for P in PR:
    for g in range(1, NMAX - P + 2):
        old_all += half**(g - 1) * half**(P - 2) * (H(P, g, one) - H(P, g - 1, one))
comp_old = old_all - pp_plain
TAIL = Fr(55, 10**6)          # first text, section 4: patterns with N >= 63 have total old weight < 5.5e-5
print(f"NMAX = {NMAX}")
print(f"old: all patterns N<=NMAX, weight 2^-(N-2): {float(old_all):.6f}  (first text: Sigma_1 in (1.191896, 1.191951))")
print(f"prime powers, weight 2^-(N-2): {float(pp_plain):.6f} (first text 0.834228); with parity: {float(pp_even):.6f} (first text 0.350996 - (1/4-17/128) = {0.350996-0.25+17/128:.6f})")
print(f"composites, old weight: {float(comp_old):.6f}")
print(f"composites, new weight: {float(comp_new):.6f}")
print(f"Sigma_new := prime powers with parity + composites new + tail = {float(pp_even + comp_new + TAIL):.6f}")
print(f"  minus the pattern 3 (17/128): {float(pp_even + comp_new + TAIL - Fr(17,128)):.6f}   sqrt(pi/2)-1 = 0.253314")
print("largest prime power terms:", [(p, j, str(w)) for p, j, w in pp_list])
# plain list of composite patterns with small exponent, for sight and as a check of the formula
def plain(nmax):
    pr = primes_upto(nmax); out = []
    def rec(i, cur):
        if i == len(pr):
            if len(cur) >= 1:
                G = max(1 + (j - 1) * (p - 1) for p, j in cur); P = max(p for p, j in cur)
                if G + P - 1 <= nmax: out.append((tuple(cur), G, P))
            return
        p = pr[i]
        rec(i + 1, cur)
        j = 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= nmax:
            rec(i + 1, cur + [(p, j)]); j += 1
    rec(0, [])
    return out
nm = min(NMAX, 19)
pl = plain(nm)
s_new = sum(half**(G - 1) * (Fr(1) if False else 1) * Fr(1, 2**sum(p - 2 for p, j in pat)) for pat, G, P in pl)
print(f"plain list N<={nm}: {len(pl)} patterns, new-weight sum {float(s_new):.9f}; formula {float(total(wnew, half, nm)):.9f}")
comps = sorted(((half**(G - 1) * Fr(1, 2**sum(p - 2 for p, j in pat)), pat) for pat, G, P in pl if len(pat) > 1), reverse=True)
print("largest composite terms (new weight):")
for w, pat in comps[:24]:
    print("   ", " * ".join(f"{p}^{j}" for p, j in pat), str(w), f"{float(w):.5f}")
