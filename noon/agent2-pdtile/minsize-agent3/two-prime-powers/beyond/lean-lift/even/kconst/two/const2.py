"""The first text's sum over patterns, restricted to patterns WITHOUT the prime 3 (moduli prime to 3), exact for N <= 61.
A pattern: a nonempty finite set of odd primes with a rank j_p >= 1 each; G = max (1 + (j_p - 1)(p - 1)), P its largest
prime, N = G + P - 1.  Patterns with largest prime P and G <= g: J(P, g) * prod over the allowed primes q < P of
(1 + J(q, g)), J(q, g) = 1 + floor((g - 1)/(q - 1)).  Weight: 2^-(N-2) for a pattern with two primes or more,
2^-(N-2) * 2^-(p-2) for a prime power (17/128 for the pattern 3).  usage: const2.py"""
from fractions import Fraction as Fr
def isprime(n): return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))
def J(q, g): return 1 + (g - 1) // (q - 1) if g >= 1 else 0
def table(minprime, NMAX=61):
    primes = [p for p in range(minprime, NMAX + 1) if p % 2 and isprime(p)]
    cnt = {}; sum_pp = Fr(0); sum_comp = Fr(0)
    for P in primes:
        smaller = [q for q in primes if q < P]
        def A(g):      # all patterns, and the prime powers among them, with largest prime P and G <= g
            if g < 1: return 0, 0
            a = J(P, g)
            for q in smaller: a *= 1 + J(q, g)
            return a, J(P, g)
        for g in range(1, NMAX - P + 2):
            N = g + P - 1
            a1, p1 = A(g); a0, p0 = A(g - 1)
            allp = a1 - a0; pp = p1 - p0; comp = allp - pp
            cnt[N] = cnt.get(N, 0) + allp
            sum_comp += comp * Fr(1, 2 ** (N - 2))
            if pp:
                w = Fr(17, 128) if (P == 3 and g == 1) else Fr(1, 2 ** (N - 2)) * Fr(1, 2 ** (P - 2))
                sum_pp += pp * w
    return cnt, sum_pp, sum_comp
cnt, pp, comp = table(3)
print("with the prime 3: cnt(N) for N = 3, 5, ..., 21:", [cnt.get(N, 0) for N in range(3, 22, 2)], " (first text: 1 3 6 8 17 47 42 97 218 260)")
print(f"   prime powers (with parity) {float(pp):.6f}, two primes or more {float(comp):.6f}, sum {float(pp + comp):.6f}  (first text: 0.2338, 0.357, Sigma_even < 0.591532)")
cnt, pp, comp = table(5)
tail = Fr(55, 10 ** 6)
print(f"without the prime 3 (N <= 61): prime powers {float(pp):.8f}, two primes or more {float(comp):.8f}; with the first text's tail 5.5e-5: K_same <= {float(1 + pp + comp + tail):.6f}")

# Theorem E: moduli not divisible by 9.  Patterns without 3 as above; patterns 3*m (3 of rank 1, m without 3):
#   m = p (rank 1): 2^-(p-1) (Lemma C2, or the first text with two cells or more);  m = p^j, j >= 2: 2^-(j(p-1)-1);
#   m with two primes or more: 2^-(N(m)-2).  Patterns with N > 61 (of both kinds): the first text's tail 5.5e-5.
primes5 = [p for p in range(5, 62) if p % 2 and isprime(p)]
s3p = sum(Fr(1, 2 ** (p - 1)) for p in primes5)
s3pj = sum(Fr(1, 2 ** (j * (p - 1) - 1)) for p in primes5 for j in range(2, 40) if j * (p - 1) + 1 <= 61)
total = pp + comp + s3p + s3pj + comp + tail
print(f"moduli not divisible by 9, without the pattern 3: {float(pp):.6f} + {float(comp):.6f} + 3p: {float(s3p):.6f} + 3p^j: {float(s3pj):.6f} + 3*composite: {float(comp):.6f} + tail = {float(total):.6f};  K_same <= {float(1 + total):.6f}")
print(f"   with the pattern 3 (17/128): K_same <= {float(1 + total + Fr(17, 128)):.6f}")

# Theorem F: all odd moduli.  The first text's sum (N <= 61) with the terms of the patterns with two primes or more and
# all ranks 1 (N = P, the largest prime; 2^pi'(P) - 1 of them, weight 2^-(P-2)) halved.
cnt3, pp3, comp3 = table(3)
allp = [p for p in range(3, 62) if p % 2 and isprime(p)]
S = sum((2 ** i - 1) * Fr(1, 2 ** (P - 2)) for i, P in enumerate(allp))
tot = pp3 + comp3 - S / 2 + tail
print(f"all moduli: first text's sum {float(pp3 + comp3):.6f}; patterns with all ranks 1 and two primes or more: {float(S):.6f}; halved: K_same <= 1 + {float(tot):.6f} = {float(1 + tot):.6f};  sqrt(2/pi) times it: {float(1 + tot) * (2 / 3.141592653589793) ** 0.5:.5f}")
