"""Pattern sums for the E2 text.  Exact fractions.  Written here; the pattern list and the product formula for the
first text's weights follow the definitions of root/one section 4 (G, N = G + P - 1, J(q, g))."""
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
def lemC(pat, G):           # Lemma C form, no parity: 2^-(G-1) prod 2^-(p-2)
    w = half**(G - 1)
    for p, j in pat: w *= Fr(1, 2**(p - 2))
    return w
def base(pat, G):           # the first text's base weight (section 6)
    if len(pat) == 1:
        p, j = pat[0]
        if (p, j) == (3, 1): return Fr(17, 128)
        if (p, j) == (5, 1): return Fr(257, 32768)
        return half**(G - 1) * Fr(1, 4**(p - 2))
    return lemC(pat, G)
def w1c(pat, G):
    d = dict(pat)
    if 3 not in d: return base(pat, G)
    G2 = max(G, 1 + 2 * (d[3] - 1) + 1)
    if len(pat) == 1: return half**(G2 - 1) * Fr(1, 4)
    w = half**(G2 - 1)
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
def old_between(lo, hi):     # sum of 2^-(N-2) over ALL patterns with lo < N <= hi
    s = Fr(0)
    for P in PR:
        for g in range(1, hi - P + 2):
            N = g + P - 1
            if lo < N <= hi: s += Fr(1, 2**(N - 2)) * (Hc(P, g) - Hc(P, g - 1))
    return s
pats = patterns(NP)
mid = old_between(NP, 61); TAIL = Fr(55, 10**6); rest = mid + TAIL
# check of the list against the product formula: number of patterns with N <= NP
cnt_formula = sum(Hc(P, g) - Hc(P, g - 1) for P in PR for g in range(1, NP - P + 2))
print(f"{len(pats)} patterns with N <= {NP} (product formula: {cnt_formula}); weights 2^-(N-2) for {NP} < N <= 61: {float(mid):.3e}; tail N >= 63: 5.5e-05")
def up(x): return f"{float(x) + 5e-7:.6f}"
no3 = [(p, G) for p, G in pats if 3 not in dict(p)]
is3pow = lambda p: len(p) == 1 and p[0][0] == 3
S0 = sum(base(p, G) for p, G in no3) + rest
S1a = sum(base(p, G) for p, G in pats if p != ((3, 1),)) + rest
S1c = sum(w1c(p, G) for p, G in pats) + rest
S1c_not3pow = sum(w1c(p, G) for p, G in pats if not is3pow(p)) + rest
S1c_3pow_listed = sum(w1c(p, G) for p, G in pats if is3pow(p))
L5 = sum(lemC(p, G) for p, G in no3) + rest
R1 = sum(base(p, G) for p, G in pats if dict(p).get(3, 0) == 1 and len(p) >= 2) + rest
R1_exact_half = sum(lemC(p, G) for p, G in no3) / 2
print("sigma0  (shape (0): patterns without 3, base weights)         <", up(S0), S0 - rest, "+ rest")
print("S(1a)   (all patterns but 3, base weights)                    <", up(S1a))
print("S(1c)   (first text's weights of shape (1c))                  <", up(S1c))
print("S(1c), patterns that are not powers of 3                      <", up(S1c_not3pow))
print("   listed powers of 3 in (1c):", S1c_3pow_listed, float(S1c_3pow_listed), " 1/6 - listed =", float(Fr(1, 6) - S1c_3pow_listed))
print("Lambda5 (patterns without 3, Lemma C form, no parity)         <", up(L5), L5 - rest, "+ rest")
print("R1      (patterns {3: rank 1} with other primes, base)        <", up(R1), " (listed part = half of Lambda5's listed part:", R1 - rest == R1_exact_half, ")")
print("largest terms of Lambda5:", sorted(((float(lemC(p, G)), p) for p, G in no3), reverse=True)[:10])
# the assembled bounds
K = Fr(1248953, 10**6)          # Theorem K
KODD = Fr(660888, 10**6)        # K_odd, rounded up (0.66088726...)
sig0 = Fr(14671, 10**6)
assert S0 <= sig0
Sbar = max(L5, half + sig0, K / 4)
print("Sbar = max(Lambda5, 1/2 + sigma0, K/4) =", up(Sbar), [up(L5), up(half + sig0), up(K / 4)])
b7 = Fr(905, 4096)              # largest of beta(7) = 7/32, b(m) for odd 9 <= m <= 25, 1/sqrt(27)
assert b7 > Fr(7, 32) and float(b7) > 27**-0.5
print("--- shape (beta): one of the classes 1, 2 mod 3 empty (shapes (1c), (0))")
even = Fr(17, 192) + S1c_not3pow
print("n1 even      : 17/192 + S(1c) not powers of 3  <", up(even), " K_same <", up(1 + even))
for name, v in [("n1 = 1", Fr(0)), ("n1 = 3", Fr(1, 4) * Sbar), ("n1 = 5", Fr(1, 16) * KODD + Fr(3, 16) * Sbar), ("n1 >= 7", b7 * KODD)]:
    print(f"{name:13s}: sigma0 + {up(v)}  K_same < {up(1 + sig0 + v)}")
print("   n1 odd without K_odd: 1/8 + S(1c) not powers of 3: K_same <", up(1 + Fr(1, 8) + S1c_not3pow))
print("--- type OO (both classes occupied, both odd)")
c0 = sig0 + R1
print("sigma0 + R1 <", up(c0))
for name, v in [("(1, any)", Fr(0)), ("(3,3)", Fr(1, 16) * (K - half)), ("(3,5)", Fr(3, 64) * K), ("(5,5)", Fr(13, 256) * K),
                ("(3 or 5, >=7)", Fr(1, 4) * b7 * K), ("(>=7,>=7)", b7 * b7 * K)]:
    print(f"{name:14s}: + {up(v)}  K_same < {up(1 + c0 + v)}")
print("--- type mixed (both occupied, n1 odd, n2 even)")
for name, v in [("n1 = 1", Fr(0)), ("n1 = 3", Fr(1, 8) * Sbar), ("n1 = 5", half * (Fr(1, 16) * KODD + Fr(3, 16) * Sbar)), ("n1 >= 7", half * b7 * KODD)]:
    print(f"{name:14s}: + {up(v)}  K_same < {up(1 + c0 + v)}")
print("record of the family (third text): 9876481/8388608 =", float(Fr(9876481, 8388608)))
# without K_odd: K_other <= 1/2 (powers of 3, third text, Corollary 2) + Lemma C for every pattern that is not a power of 3
KT = half + sum(lemC(p, G) for p, G in pats if not is3pow(p)) + rest
print("--- without K_odd: K_other <= Ktilde = 1/2 + sum over the patterns that are not powers of 3 (Lemma C form) <", up(KT))
for name, v in [("beta, n1 = 5", sig0 + Fr(1, 16) * KT + Fr(3, 16) * Sbar), ("beta, n1 >= 7", sig0 + b7 * KT),
                ("mixed, n1 = 5", c0 + half * (Fr(1, 16) * KT + Fr(3, 16) * Sbar)), ("mixed, n1 >= 7", c0 + half * b7 * KT)]:
    print(f"{name:14s}: K_same < {up(1 + v)}")
print("--- pairs and fours in shape (beta): sigma0 + c_n (K - 1):", up(sig0 + (K - 1) / 2), up(sig0 + 3 * (K - 1) / 8))
# Lemma 7: K_other <= kappa1 = Lambda5 + Sbar, by induction; the induction step needs the maximum below to be Sbar
k1 = F1 = L5 + Sbar
branches = {"beta even: k1/2": k1 / 2, "beta odd: K/4": K / 4, "EE: Lambda5 + k1/4": L5 + k1 / 4, "mixed: Lambda5 + K/8": L5 + K / 8,
            "OO (1,1): 1/2 + sigma0": half + sig0, "OO both >= 3: 3/8 + sigma0 + k1/16": Fr(3, 8) + sig0 + k1 / 16}
print("--- Lemma 7: kappa1 = Lambda5 + Sbar <", up(k1), "; branches of the induction step:", {k: up(v) for k, v in branches.items()}, " max is Sbar:", max(branches.values()) == Sbar)
for name, v in [("beta, n1 = 5", sig0 + Fr(1, 16) * k1 + Fr(3, 16) * Sbar), ("beta, n1 >= 7", sig0 + b7 * k1),
                ("mixed, n1 = 5", c0 + half * (Fr(1, 16) * k1 + Fr(3, 16) * Sbar)), ("mixed, n1 >= 7", c0 + half * b7 * k1)]:
    print(f"with kappa1 in place of K_odd: {name:14s}: K_same < {up(1 + v)}")
