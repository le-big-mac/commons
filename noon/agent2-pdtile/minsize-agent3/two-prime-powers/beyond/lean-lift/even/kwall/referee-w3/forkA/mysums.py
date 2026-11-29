# Referee's own recomputation of the sums behind Lemma U (written from root/one §4 and kconst/one §6, not from
# anybody's code).  Patterns: nonempty finite sets of odd primes with ranks j_p >= 1.
#   G = max_p (1 + (j_p - 1)(p - 1)),  P = largest prime,  N = G + P - 1.
# Weights of shape (1b) (kconst/one §6, §6b):
#   base: two primes or more: 2^-(G-1) * prod_p 2^-(p-2);  prime power p^j: 2^-(G-1) * 4^-(p-2);
#         pattern 3: 17/128;  pattern 5: 257/32768
#   (1b): pattern 9: 17/512;  pattern {3: rank 1, p: rank 1}, p >= 5: 5 * 4^-(p-1)
# List: all patterns with N <= NL (33).  Rest: N from NL+2 to 61 at 2^-(N-2) each (cnt(N) by enumeration of G and
# the product formula, done here independently), and N >= 63: the first text's 5.5e-5.
import sys
from fractions import Fraction as Fr
from itertools import product

NL = int(sys.argv[1]) if len(sys.argv) > 1 else 33


def primes_upto(n):
    return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]


PR = primes_upto(61)


def weight_1b(pat):
    # pat: dict prime -> rank
    G = max(1 + (j - 1) * (p - 1) for p, j in pat.items())
    ps = sorted(pat)
    if len(ps) == 1:
        p = ps[0]
        if p == 3 and pat[3] == 1:
            return Fr(17, 128), G
        if p == 3 and pat[3] == 2:
            return Fr(17, 512), G
        if p == 5 and pat[5] == 1:
            return Fr(257, 32768), G
        return Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (p - 2)), G
    if len(ps) == 2 and ps[0] == 3 and pat[3] == 1 and pat[ps[1]] == 1:
        return Fr(5, 4 ** (ps[1] - 1)), G
    w = Fr(1, 2 ** (G - 1))
    for p in ps:
        w *= Fr(1, 2 ** (p - 2))
    return w, G


def patterns_upto(NL):
    # all patterns with N = G + P - 1 <= NL, by plain enumeration
    out = []
    for iP, P in enumerate(PR):
        if P > NL:
            break
        gmax = NL - P + 1
        smaller = PR[:iP]
        choicesP = [j for j in range(1, 200) if 1 + (j - 1) * (P - 1) <= gmax]
        ch = []
        for q in smaller:
            ch.append([0] + [j for j in range(1, 200) if 1 + (j - 1) * (q - 1) <= gmax])
        for jP in choicesP:
            for js in product(*ch):
                pat = {q: j for q, j in zip(smaller, js) if j > 0}
                pat[P] = jP
                out.append(pat)
    return out


def cnt_exact(N):
    # number of patterns with G + P - 1 = N, by the count "G <= g" differenced (my own implementation)
    def J(q, g):
        return 1 + (g - 1) // (q - 1) if g >= 1 else 0

    def upto(P, g):  # patterns with largest prime P and G <= g
        if g < 1:
            return 0
        n = J(P, g)
        for q in PR:
            if q >= P:
                break
            n *= 1 + J(q, g)
        return n

    tot = 0
    for P in PR:
        if P > N:
            break
        g = N - P + 1
        tot += upto(P, g) - upto(P, g - 1)
    return tot


pats = patterns_upto(NL)
print("patterns with N <=", NL, ":", len(pats))
# check N by the definition for each, and the count by the formula
byN = {}
for pat in pats:
    G = max(1 + (j - 1) * (p - 1) for p, j in pat.items())
    N = G + max(pat) - 1
    assert N <= NL and N % 2 == 1
    byN[N] = byN.get(N, 0) + 1
for N in sorted(byN):
    assert byN[N] == cnt_exact(N), (N, byN[N], cnt_exact(N))
print("cnt(N) by list = by formula for N <=", NL, "; first values:", [byN[N] for N in sorted(byN)][:10])

S = {"pow3": Fr(0), "absent": Fr(0), "rank1": Fr(0), "rank2": Fr(0), "rank3+": Fr(0)}
C = {k: 0 for k in S}
for pat in pats:
    w, G = weight_1b(pat)
    N = G + max(pat) - 1
    assert w <= Fr(1, 2 ** (N - 2)), pat
    if list(pat) == [3]:
        k = "pow3"
    elif 3 not in pat:
        k = "absent"
    elif pat[3] == 1:
        k = "rank1"
    elif pat[3] == 2:
        k = "rank2"
    else:
        k = "rank3+"
    S[k] += w
    C[k] += 1
for k in S:
    print("  %-7s patterns %6d  sum %.12f" % (k, C[k], float(S[k])))
rest_mid = sum(Fr(cnt_exact(N), 2 ** (N - 2)) for N in range(NL + 2, 62, 2))
rest = rest_mid + Fr(55, 10 ** 6)
print("rest: N from %d to 61 at 2^-(N-2): %.6e ; plus 5.5e-5: %.8e" % (NL + 2, float(rest_mid), float(rest)))
l_all = S["absent"] + S["rank1"] + S["rank2"] + S["rank3+"]
l_1 = S["absent"] + S["rank1"]
l_2 = S["rank2"] + S["rank3+"]
print("list, not powers of 3: %.12f ; with rest %.12f" % (float(l_all), float(l_all + rest)))
print("list, powers of 3: %.12f ; 287/1536 = %.12f ; difference %.3e" % (float(S["pow3"]), 287 / 1536, float(Fr(287, 1536) - S["pow3"])))
print("all patterns, list + rest: %.12f (first text: < 0.267958)" % float(l_all + S["pow3"] + rest))
print("all - 287/1536: %.12f (combination text: 0.0811091)" % float(l_all + S["pow3"] + rest - Fr(287, 1536)))
U1 = l_1 + rest
print("U_1 (rank of 3 at most 1, list + rest) = %.12f" % float(U1))
print("U_1 exact:", U1)
E1_U1 = Fr(45960276633851601411513239512548026393600631, 1088903574147003083082798743781658276659200000)
print("E1's printed exact U_1 = %.12f ; equal to mine: %s ; mine - E1 = %.3e" % (float(E1_U1), U1 == E1_U1, float(U1 - E1_U1)))
print("rank >= 2 and another prime: list %.12f ; with rest %.12f" % (float(l_2), float(l_2 + rest)))
U2_text = Fr(811091, 10 ** 7) - E1_U1 + Fr(574, 10 ** 7)
print("the text's U_2 = 0.0811091 - U_1 + 0.0000574 = %.12f ; minus (rank>=2 list + rest) = %.3e" % (float(U2_text), float(U2_text - l_2 - rest)))
print("U_1 + U_2 (text) = %.10f ; list(not powers of 3) + 2 rest = %.10f ; list + 1 rest = %.10f" % (float(E1_U1 + U2_text), float(l_all + 2 * rest), float(l_all + rest)))
print("U_1 < 0.042208:", U1 < Fr(42208, 10 ** 6), "; U_2(text) < 0.038959:", U2_text < Fr(38959, 10 ** 6))
# U_1* of E1: 3 absent at base weights; 3 at rank 1 with E1's Lemma 3 (ii): 2^-(G-1) 4^-(q-1) (m a power of q;
# 257/131072 for {3:1,5:1}) or half the base weight (two primes or more in m)
s_small = Fr(0)
for pat in pats:
    if 3 in pat and pat[3] == 1 and len(pat) >= 2:
        G = max(1 + (j - 1) * (p - 1) for p, j in pat.items())
        others = [p for p in pat if p != 3]
        if len(others) == 1:
            q = others[0]
            if q == 5 and pat[5] == 1:
                s_small += Fr(257, 131072)
            else:
                s_small += Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (q - 1))
        else:
            w = Fr(1, 2 ** (G - 1))
            for p in pat:
                w *= Fr(1, 2 ** (p - 2))
            s_small += w / 2
U1s = S["absent"] + s_small + rest
E1_U1s = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
print("U_1* : 3 at rank 1 with E1's Lemma 3 (ii), list: %.12f ; U_1* = %.12f ; E1's fraction %.12f ; equal: %s" % (float(s_small), float(U1s), float(E1_U1s), U1s == E1_U1s))
