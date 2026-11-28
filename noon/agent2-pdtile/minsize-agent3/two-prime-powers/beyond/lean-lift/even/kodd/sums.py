"""Sums over patterns for the bound on K_other.  Exact fractions; every printed 'upper' is a rigorous upper bound,
every 'lower' a rigorous lower bound (see the comments).  Written from the definitions; differs from the first text's
sums3.py and the night text's bound.py in that it does not list patterns and does not use the night text's tail:
it uses the product formula for the patterns with G <= g and summation by parts, with its own tail.

pattern: finite nonempty set of odd primes with ranks j_p >= 1; G = max_p (1 + (j_p-1)(p-1)) (odd);
weight of Lemma C: w(d*) = 2^-(G-1) * prod_p 2^-(p-2).
For a set Q of primes:  F_Q(g) = sum over patterns on Q with G <= g of prod_p 2^-(p-2)
                               = prod_{p in Q} (1 + J(p,g) 2^-(p-2)) - 1,   J(p,g) = 1 + floor((g-1)/(p-1)).
T_Q := sum over patterns on Q of w = sum_{g odd} 2^-(g-1) (F_Q(g) - F_Q(g-2)) = sum_{g odd >= 1} (3/4) 2^-(g-1) F_Q(g).
Truncations (both make the result LARGER, so the result is an upper bound):
 primes > PMAX: J(p,g) <= g, sum_{odd n >= PMAX+2} 2^-(n-2) = (4/3) 2^-PMAX, prod(1+a_i) <= exp(sum a_i) <= 1 + 2 sum a_i
               when sum a_i <= 1:   F_Q(g)+1 <= (F_{Q,<=PMAX}(g)+1) * (1 + (8/3) g 2^-PMAX).
 g > G0:       (F(g+2)+1)/(F(g)+1) <= prod_p (1 + 2^-(p-2)) < 7/4  (J grows by at most 1 when g grows by 2), so
               sum_{g > G0, odd} (3/4) 2^-(g-1) F(g) <= (3/4) 2^-(G0-1) (F(G0)+1) * (7/16)/(1-7/16).
"""
from fractions import Fraction as Fr
import sys
PMAX = 199; G0 = 301
def primes_upto(n): return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p**0.5) + 1))]
PR = primes_upto(PMAX)
def w(p): return Fr(1, 2**(p - 2))
def J(p, g): return 1 + (g - 1) // (p - 1)
def Fplus1_trunc(Q, g):
    x = Fr(1)
    for p in Q: x *= 1 + J(p, g) * w(p)
    return x
def T_upper(Q):
    """upper bound for the sum of Lemma C's weights over all patterns whose primes lie in Q u {primes > PMAX}"""
    tot = Fr(0)
    for g in range(1, G0 + 1, 2):
        F = Fplus1_trunc(Q, g) * (1 + Fr(8, 3) * g / 2**PMAX) - 1
        tot += Fr(3, 4) / 2**(g - 1) * F
    FG = Fplus1_trunc(Q, G0) * (1 + Fr(8, 3) * G0 / 2**PMAX)
    tail = Fr(3, 4) / 2**(G0 - 1) * FG * Fr(7, 9)
    return tot + tail, tail
def T_lower(Q, gmax=61):
    """lower bound: patterns on Q (primes <= PMAX) with G <= gmax, exact"""
    tot = Fr(0); prev = Fr(0)
    for g in range(1, gmax + 1, 2):
        F = Fplus1_trunc(Q, g) - 1
        tot += (F - prev) / 2**(g - 1); prev = F
    return tot
def up(x, nd=6):   # decimal rounded up
    s = 10**nd; n = -((-x.numerator * s) // x.denominator); return f"{n/s:.{nd}f}"
def dn(x, nd=6):
    s = 10**nd; n = (x.numerator * s) // x.denominator; return f"{n/s:.{nd}f}"
def brute(maxp=31, gmax=25):
    """plain list of the patterns with primes <= maxp and G <= gmax (a check of the product formula)"""
    ps = primes_upto(maxp); tot = Fr(0); cnt = 0; tot_no3 = Fr(0)
    def rec(i, G, wt, has3, nonempty):
        nonlocal tot, cnt, tot_no3
        if i == len(ps):
            if nonempty:
                tot += wt / 2**(G - 1); cnt += 1
                if not has3: tot_no3 += wt / 2**(G - 1)
            return
        p = ps[i]
        rec(i + 1, G, wt, has3, nonempty)
        j = 1
        while 1 + (j - 1) * (p - 1) <= gmax:
            rec(i + 1, max(G, 1 + (j - 1) * (p - 1)), wt * w(p), has3 or p == 3, True); j += 1
    rec(0, 1, Fr(1), False, False)
    return tot, tot_no3, cnt
if __name__ == '__main__':
    print(f"PMAX = {PMAX}, G0 = {G0}; primes used exactly: {len(PR)} odd primes up to {PR[-1]}")
    Tall, tail = T_upper(PR)
    print("tail allowance for g > G0 (all patterns):", float(tail))
    print("T_all  (all patterns), upper:", up(Tall, 9), " lower (G<=61, primes<=PMAX):", dn(T_lower(PR), 9))
    Tp = Tall - Fr(2, 3)
    print("T'     (patterns that are not powers of 3) = T_all - 2/3, upper:", up(Tp, 9))
    Q5 = [p for p in PR if p >= 5]
    S0, tail0 = T_upper(Q5)
    print("S0     (patterns without the prime 3), upper:", up(S0, 9), " lower:", dn(T_lower(Q5), 9))
    # prime powers without 3, Lemma C weights: sum_j 2^-(j-1)(p-1) 2^-(p-2) = w_p / (1 - 2^-(p-1))
    pp_lower = sum(w(p) / (1 - Fr(1, 2**(p - 1))) for p in Q5)
    print("       of which prime powers p^j, p >= 5 (lower, primes <= PMAX):", dn(pp_lower, 9),
          "; composite patterns without 3, upper:", up(S0 - pp_lower, 9))
    # the half-weights of shape (M0): patterns that contain 3, at least one more prime, and have G = 1
    prod5_lower = Fr(1)
    for p in Q5: prod5_lower *= 1 + w(p)
    corrM0_lower = Fr(1, 4) * (prod5_lower - 1)
    print("corr_M0 = (1/4)(prod_{p>=5}(1+2^-(p-2)) - 1), lower:", dn(corrM0_lower, 9))
    # the first text's shape (0) for K_same on moduli prime to 3, recomputed with its weights:
    # composites: Lemma C; prime powers p^j: 2^-(G-1) 4^-(p-2); pattern 5: 257/32768
    pp_same_upper = sum(Fr(1, 4**(p - 2)) / (1 - Fr(1, 2**(p - 1))) for p in Q5) + Fr(4, 3) * Fr(2, 4**(PMAX)) \
                    - Fr(1, 64) + Fr(257, 32768)
    same0 = (S0 - pp_lower) + pp_same_upper
    print("first text's sum for K_same without the prime 3, recomputed (upper):", up(same0, 9), " (its number: 0.014671)")
    b = brute()
    print(f"plain list, primes <= 31, G <= 25: {b[2]} patterns, sum {float(b[0]):.9f}, without 3: {float(b[1]):.9f}")
    print("same by the product formula:", float(T_lower(primes_upto(31), 25)), float(T_lower([p for p in primes_upto(31) if p >= 5], 25)))
    print()
    KS0 = Fr(1014671, 10**6)   # first text, Theorem 2 (0): K_same < 1.014671 when 3 does not divide L
    shapes = {
     "(N)   3 does not divide L":                         S0,
     "(S11) n1 = n2 = 1: S0 + (1/2)*1.014671":             S0 + KS0 / 2,
     "(S11) with my recomputation of the first text's sum": S0 + (1 + same0) / 2,
     "(S1n) one class with 1, the other odd >= 3: 3/8 + T'": Fr(3, 8) + Tp,
     "(OO)  both odd >= 3: 53/144 + T'":                   Fr(53, 144) + Tp,
     "(M0)  odd >= 3 and empty: 7/18 + T' - corr_M0":      Fr(7, 18) + Tp - corrM0_lower,
     "(M2)  odd and even >= 2: 7/36 + T'":                 Fr(7, 36) + Tp,
     "(E0)  even >= 2 and empty: 1/4 + T'":                Fr(1, 4) + Tp,
     "(EE)  both even >= 2: 1/8 + T'":                     Fr(1, 8) + Tp,
     "(plain) 1/2 + T' (no shapes)":                       Fr(1, 2) + Tp,
    }
    for k, v in shapes.items(): print(f"{k:58s} < {up(v, 6)}")
    # ---- with Lemma Q (K_other <= 2^-(p-2) on powers of a prime p >= 5): prime powers leave the pattern sums ----
    print()
    A5 = sum(w(p) for p in Q5) + Fr(4, 3) / 2**PMAX            # upper bound for sum_{p >= 5} 2^-(p-2)
    pp_all_lower = Fr(2, 3) + pp_lower                          # prime powers of all odd primes <= PMAX, Lemma C weights
    C_all = Tall - pp_all_lower                                 # patterns with two primes or more, upper
    C0 = S0 - pp_lower                                          # the same without the prime 3, upper
    print("A5    = sum_{p>=5} 2^-(p-2), upper:", up(A5, 9))
    print("C_all = patterns with two primes or more, Lemma C weights, upper:", up(C_all, 9))
    print("C0    = the same without the prime 3, upper:", up(C0, 9))
    H = sum(Fr(1, 2) / 4**(p - 2) / (2**(p - 1) - 1) for p in Q5) + Fr(16, 15) / 4**PMAX   # upper bound for sum_{p>=5} h_p
    print("H     = sum_{p>=5} (1/2) 4^-(p-2) / (2^(p-1) - 1), upper:", up(H, 9))
    # Lemma Y: the patterns p*q (ranks 1, 1; p, q >= 5) get half their weight in shape (S11)
    corrS_lower = Fr(1, 2) * sum(w(p) * w(q) for i, p in enumerate(Q5) for q in Q5[i + 1:])
    print("corr_S = (1/2) sum_{5 <= p < q} 2^-(p-2) 2^-(q-2), lower:", dn(corrS_lower, 9))
    final = {
     "(N)   3 does not divide L: A5 + C0":                          A5 + C0,
     "(S11) n1 = n2 = 1: 1/2 + A5 + H + C0 - corr_S":               Fr(1, 2) + A5 + H + C0 - corrS_lower,
     "(S1n) 1 and odd >= 3: 3/8 + A5 + C0 + S0/2":                  Fr(3, 8) + A5 + C0 + S0 / 2,
     "(OO)  both odd >= 3: 53/144 + A5 + C_all":                    Fr(53, 144) + A5 + C_all,
     "(M0)  odd and empty: 7/18 + A5 + C_all - corr_M0":            Fr(7, 18) + A5 + C_all - corrM0_lower,
     "(M2)  odd and even >= 2: 7/36 + A5 + C_all":                  Fr(7, 36) + A5 + C_all,
     "(E0)  even >= 2 and empty: 1/4 + A5 + C_all":                 Fr(1, 4) + A5 + C_all,
     "(EE)  both even >= 2: 1/8 + A5 + C_all":                      Fr(1, 8) + A5 + C_all,
    }
    for k, v in final.items(): print(f"{k:62s} < {up(v, 6)}")
    X = max(final.values())
    print("X = the largest =", up(X, 6), " (9 places:", up(X, 9), ")")
    # sqrt(2/pi) < 0.797884561 (0.797884561^2 > 2/pi, checked with 3.141592654 > pi)
    assert Fr(797884561, 10**9)**2 > Fr(2) / Fr(3141592654, 10**9)
    print("sqrt(2/pi) * X <", up(Fr(797884561, 10**9) * X, 6))
    print("not used in X, for comparison: (S11) without Lemma Y <", up(Fr(1, 2) + A5 + H + C0, 6),
          "; (S11) in its first form, A5 + C0 + (1/2)*1.014671 <", up(A5 + C0 + KS0 / 2, 6),
          "; (S1n) by (1.3) <", up(Fr(3, 8) + A5 + C_all, 6),
          "; (M0) without its correction <", up(Fr(7, 18) + A5 + C_all, 6), "; no shapes, 1/2 + T' <", up(Fr(1, 2) + Tp, 6))
    print("room of (M0) below X:", dn(X - (Fr(7, 18) + A5 + C_all - corrM0_lower), 6), "; of (OO):", dn(X - (Fr(53, 144) + A5 + C_all), 6))
    import json
    json.dump({"A5": up(A5, 9), "C_all": up(C_all, 9), "C0": up(C0, 9), "corrM0": dn(corrM0_lower, 9), "H": up(H, 9),
               "corrS": dn(corrS_lower, 9), "X": up(X, 6), "Tprime": up(Tp, 9), "S0": up(S0, 9)},
              open(__file__.replace("sums.py", "bounds.json"), "w"))
