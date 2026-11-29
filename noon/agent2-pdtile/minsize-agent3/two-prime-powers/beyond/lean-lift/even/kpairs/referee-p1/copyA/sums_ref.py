# Referee copy A: the sums behind Corollary 3 (ii) and Corollary 4, from the texts' definitions.
# Patterns (root/one §4): a nonempty finite set of odd primes with a rank j_p >= 1 each;
#   G = max_p (1 + (j_p - 1)(p - 1)),  P = largest prime,  N = G + P - 1.
# Base weights (kconst/one §6): two primes or more: 2^-(G-1) * prod 2^-(p-2);
#   prime powers: 2^-(G-1) * 4^-(p-2); pattern 3: 17/128; pattern 5: 257/32768.
# E1 Lemma 3 (ii) / Theorem A (c): 3 at rank 1 with m:  m a power of q: 2^-(G-1) * 4^-(q-1)
#   (257/131072 for {3:1, 5:1}); m with two primes or more: half the base weight.
# Allowance: all patterns with 35 <= N <= 61 at 2^-(N-2) (product formula for the count), and 5.5e-5 for N >= 63.
from fractions import Fraction as Fr
import sys

def primes_upto(n):
    return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]

NMAX = 33
PR = primes_upto(NMAX)

def patterns(nmax):
    """all patterns with N <= nmax, as tuples of (p, j) with p increasing"""
    out = []
    for iP, P in enumerate(PR):
        gmax = nmax - P + 1          # G <= gmax
        if gmax < 1:
            continue
        # ranks of P
        jP = [j for j in range(1, 100) if 1 + (j - 1) * (P - 1) <= gmax]
        smaller = PR[:iP]
        # choices for each smaller prime: absent (0) or rank j with 1+(j-1)(q-1) <= gmax
        def rec(i, cur):
            if i == len(smaller):
                for j in jP:
                    pat = tuple(cur) + ((P, j),)
                    G = max(1 + (jj - 1) * (pp - 1) for pp, jj in pat)
                    if G + P - 1 <= nmax:
                        out.append(pat)
                return
            q = smaller[i]
            rec(i + 1, cur)
            j = 1
            while 1 + (j - 1) * (q - 1) <= gmax:
                rec(i + 1, cur + [(q, j)])
                j += 1
        rec(0, [])
    return out

def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)

def N_of(pat):
    return G_of(pat) + pat[-1][0] - 1

def base_weight(pat):
    G = G_of(pat)
    if len(pat) == 1:
        p, j = pat[0]
        if (p, j) == (3, 1):
            return Fr(17, 128)
        if (p, j) == (5, 1):
            return Fr(257, 32768)
        return Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (p - 2))
    w = Fr(1, 2 ** (G - 1))
    for p, j in pat:
        w *= Fr(1, 2 ** (p - 2))
    return w

def lemma3_weight(pat):
    """pattern with (3,1) and at least one other prime: E1 Lemma 3 (ii) with k >= G"""
    assert pat[0] == (3, 1) and len(pat) >= 2
    G = G_of(pat)
    m = pat[1:]
    if len(m) == 1:
        q, j = m[0]
        if (q, j) == (5, 1):
            return Fr(257, 131072)
        return Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (q - 1))
    return base_weight(pat) / 2

def cnt_formula(N):
    """number of patterns with N(d*) = N, by the product formula of root/one §4"""
    def J(q, g):
        return 1 + (g - 1) // (q - 1)
    def A(P, g):
        if g < 1:
            return 0
        v = J(P, g)
        for q in primes_upto(P - 1):
            v *= 1 + J(q, g)
        return v
    tot = 0
    for P in primes_upto(N):
        g = N - P + 1
        if g < 1:
            continue
        # G takes odd values only... differences in g: patterns with G <= g minus G <= g-1
        tot += A(P, g) - A(P, g - 1)
    return tot

pats = patterns(NMAX)
print("patterns with N <= 33:", len(pats), " without 3:", sum(1 for p in pats if all(q != 3 for q, j in p)),
      " with 3 at rank 1 and another prime:", sum(1 for p in pats if p[0] == (3, 1) and len(p) >= 2))
# check of the list against the product formula, N <= 33
from collections import Counter
cN = Counter(N_of(p) for p in pats)
bad = [N for N in range(3, 34, 2) if cN[N] != cnt_formula(N)]
print("list against product formula for odd N <= 33: mismatches", bad, " cnt:", [cN[N] for N in range(3, 22, 2)])

tail_mid = sum(Fr(cnt_formula(N), 2 ** (N - 2)) for N in range(35, 62, 2))
tail_far = Fr(55, 10 ** 6)
allow = tail_mid + tail_far
print("all patterns 35 <= N <= 61 at 2^-(N-2): %.6e ; with 5.5e-5: %.10e" % (float(tail_mid), float(allow)))

no3 = [p for p in pats if all(q != 3 for q, j in p)]
S_no3 = sum(base_weight(p) for p in no3)
print("listed patterns without 3, base weights: %.12f" % float(S_no3))
print("  with the allowance: %.12f   (first text: < 0.014671)" % float(S_no3 + allow))

pp = [p for p in no3 if len(p) == 1]
print("listed prime-power patterns without 3:", len(pp), " primes:", sorted(set(p[0][0] for p in pp)))
pp_Q = [p for p in pp if 5 <= p[0][0] <= 31]
w24 = sum(base_weight(p) for p in pp_Q)
print("  of the primes 5..31:", len(pp_Q), " by prime:", dict(Counter(p[0][0] for p in pp_Q)))
print("  their weights: %.12f = %s" % (float(w24), w24))
w5 = sum(base_weight(p) for p in pp_Q if p[0][0] == 5)
print("  of 5 alone: %s = %.12f" % (w5, float(w5)))
comp = sum(base_weight(p) for p in no3 if len(p) >= 2)
print("listed patterns without 3 with two primes or more: %d, weights %.12f" % (sum(1 for p in no3 if len(p) >= 2), float(comp)))
big = sorted(((base_weight(p), p) for p in no3 if len(p) >= 2), reverse=True)[:4]
print("  largest:", [(str(w), p) for w, p in big])

def kappa(q):
    return Fr(2, 2 ** (q - 1) * (2 ** (q - 1) - 1))
Q = [q for q in primes_upto(31) if q >= 5]
sk = sum(kappa(q) for q in Q)
print("primes 5..31:", Q, " sum of kappa_q: %.12f" % float(sk), " kappa_5 =", kappa(5), " kappa_7 =", kappa(7))
allq = [q for q in primes_upto(200) if q >= 5]
print("sum of kappa_q over primes 5..199: %.13f ; product of (1+kappa_q): %.13f" %
      (float(sum(kappa(q) for q in allq)), float(__import__('math').prod(1 + kappa(q) for q in allq))))
delta = w24 - sk
print("delta = w24 - sum kappa = %.13f" % float(delta))
print("delta exact:", delta)
b3 = comp + sk + allow
print("Corollary 3 (ii): composites + kappas + allowance = %.12f ; with 0.0000574: %.12f" % (float(b3), float(comp + sk + Fr(574, 10 ** 7))))
print("  0.014671 - delta = %.12f  (< 0.013622: %s)" % (float(Fr(14671, 10 ** 6) - delta), Fr(14671, 10 ** 6) - delta < Fr(13622, 10 ** 6)))
# per-prime comparison: listed weights against kappa_q
for q in Q:
    wq = sum(base_weight(p) for p in pp_Q if p[0][0] == q)
    print("    q=%2d listed weights %.3e  kappa %.3e  listed >= kappa: %s" % (q, float(wq), float(kappa(q)), wq >= kappa(q)))

# E1's U_1*
r1 = [p for p in pats if p[0] == (3, 1) and len(p) >= 2]
S_r1 = sum(lemma3_weight(p) for p in r1)
print("3 at rank 1 with another prime, Lemma 3 (ii) weights: %.12f" % float(S_r1))
U1 = S_no3 + S_r1 + allow
print("U_1* = %.15f   (E1: 0.0183225 rounded up; 0.018322497...)" % float(U1))
E1frac = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
print("  equal to the exact fraction printed in E1's sums_small.out:", U1 == E1frac)
U1ss = U1 - delta
print("U_1** = U_1* - delta = %.15f  (< 0.0172731: %s);  with the rounded 0.0183225: %.12f (< 0.0172731: %s)" %
      (float(U1ss), U1ss < Fr(172731, 10 ** 7), float(Fr(183225, 10 ** 7) - delta), Fr(183225, 10 ** 7) - delta < Fr(172731, 10 ** 7)))
kp = Fr(4, 3) * (Fr(1, 8) + U1)
kss = Fr(4, 3) * (Fr(1, 8) + U1ss)
print("kappa_p(wall) = (4/3)(1/8+U_1*) = %.15f ; kappa** = (4/3)(1/8+U_1**) = %.15f (< 0.189698: %s)" %
      (float(kp), float(kss), kss < Fr(189698, 10 ** 6)))
kss2 = Fr(4, 3) * (Fr(1, 8) + Fr(183225, 10 ** 7) - delta)
print("  with the rounded U_1*: %.12f (< 0.189698: %s)" % (float(kss2), kss2 < Fr(189698, 10 ** 6)))
print("  fixed point check: 1/8 + U_1** + kappa**/4 - kappa** =", Fr(1, 8) + U1ss + kss / 4 - kss)
# other small rows with the new constant, for information
c = {2: Fr(1, 2), 4: Fr(3, 8)}
print("  rows (2,4),(4,4) at kappa** with E1's constant U_1*: %.7f, %.7f" %
      (float(Fr(1, 8) + U1 + c[2] * c[4] * kss), float(Fr(17, 128) + U1 + c[4] * c[4] * kss)))
