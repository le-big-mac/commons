"""The numbers of Road A, in exact fractions; every 'upper' is a rigorous upper bound and every 'lower' a rigorous lower bound.
f_p = 2^-(p-2).  Patterns: finite nonempty sets of primes >= 5 with ranks j_p >= 1; G = max_p (1 + (j_p - 1)(p - 1)) (odd);
omega = 2^-(G-1) prod f_p.  J(q, g) = 1 + floor((g-1)/(q-1)) = number of ranks of q with 1 + (j-1)(q-1) <= g.
For a family of patterns let N(g) = sum of prod f_p over its members with G <= g.  Then sum of omega = sum_(g odd) 2^-(g-1) (N(g) - N(g-2))
= sum_(g odd >= 1) (3/4) 2^-(g-1) N(g)   (summation by parts; N(g) 2^-g -> 0).
Truncations, both upward:
 (i) primes > PMAX: J <= g and sum_(odd n >= PMAX+2) 2^-(n-2) = (4/3) 2^-PMAX, so prod_(q > PMAX)(1 + J f_q) <= exp(g (4/3) 2^-PMAX) <= 1 + (8/3) g 2^-PMAX;
 (ii) g > G0: with c(g) <= g and F(g)+1 = prod_q (1 + J(q,g) f_q): F(g+2)+1 <= (F(g)+1) prod_q (1+f_q) < (7/4)(F(g)+1), so the terms
      t(g) = (3/4) 2^-(g-1) g (F(g)+1) satisfy t(g+2) <= (1/4)((g+2)/g)(7/4) t(g) < t(g)/2 for g >= G0, and the tail is < t(G0)."""
from fractions import Fraction as Fr
PMAX = 199; G0 = 301
def primes_from5(n): return [p for p in range(5, n + 1) if all(p % q for q in range(2, int(p**0.5) + 1))]
PR = primes_from5(PMAX)
def f(p): return Fr(1, 2**(p - 2))
def J(q, g): return 1 + (g - 1) // (q - 1)
def up(x, nd=10):
    s = 10**nd; n = -((-x.numerator * s) // x.denominator); return f"{Fr(n, s):.{nd}f}" if False else ("%d.%0*d" % (n // s, nd, n % s))
def dn(x, nd=10):
    s = 10**nd; n = (x.numerator * s) // x.denominator; return "%d.%0*d" % (n // s, nd, n % s)
big = 1 + Fr(8, 3) / 2**PMAX            # factor for the primes above PMAX at g = 1
def bigg(g): return 1 + Fr(8, 3) * g / 2**PMAX
def Fp1(g, skip=None):                  # prod over the primes 5..PMAX (without `skip`) of (1 + J f)
    x = Fr(1)
    for q in PR:
        if q != skip: x *= 1 + J(q, g) * f(q)
    return x
def tail(): return Fr(3, 4) / 2**(G0 - 1) * G0 * Fp1(G0) * bigg(G0)

# A_5
A5_lo = sum(f(p) for p in PR); A5_up = A5_lo + Fr(4, 3) / 2**PMAX
# prod (1 + f_p), p >= 5
P_lo = Fp1(1); P_up = P_lo * big
# corr_S = (1/2) sum_(p<q) f_p f_q
corr_lo = sum(f(PR[a]) * f(PR[b]) for a in range(len(PR)) for b in range(a + 1, len(PR))) / 2
corr_up = (A5_up**2 - sum(f(p)**2 for p in PR)) / 4      # sum_(p<q) f_p f_q <= ((sum f)^2 - sum_(p <= PMAX) f^2)/2, and corr_S is half of it
# S_0 = sum of omega over all patterns on the primes >= 5; prime powers; C_0
S0_up = sum(Fr(3, 4) / 2**(g - 1) * (Fp1(g) * bigg(g) - 1) for g in range(1, G0 + 1, 2)) + tail()
pp_lo = sum(f(p) / (1 - Fr(1, 2**(p - 1))) for p in PR)
C0_up = S0_up - pp_lo
# all-rank-1 patterns with two primes or more: prod(1+f) - 1 - A_5
R1_up = P_up - 1 - A5_lo
print("A_5: lower", dn(A5_lo, 12), "upper", up(A5_up, 12))
print("prod_(p>=5)(1+f_p): lower", dn(P_lo, 12), "upper", up(P_up, 12))
print("corr_S: lower", dn(corr_lo, 12), "upper", up(corr_up, 12))
print("C_0 (patterns with two primes or more, no 3): upper", up(C0_up, 12))
print("  of which all ranks 1: upper", up(R1_up, 12), "; some rank >= 2: upper", up(C0_up - (P_lo - 1 - A5_up), 12))
thA = Fr(1, 2) + A5_up + C0_up - corr_lo
print("Theorem A alone (H removed): 1/2 + A_5 + C_0 - corr_S, upper:", up(thA, 10), " < 0.661314:", thA < Fr(661314, 10**6))
thB = Fr(1, 2) + P_up - 1 - corr_lo
thB_lo = Fr(1, 2) + P_lo - 1 - corr_up
print("Theorem B: 1/2 + prod(1+f_p) - 1 - corr_S: upper", up(thB, 13), " lower", dn(thB_lo, 13),
      " < 0.6608872972:", thB < Fr(6608872972, 10**10), " < 0.6608873:", thB < Fr(6608873, 10**7), " < 0.6609:", thB < Fr(6609, 10**4))
fam = Fr(6608872609, 10**10)
print("  minus 0.6608872609 (the family's ten primes, as the text gives it, rounded down): upper", up(thB - fam, 12))
# Omega_p / f_p, uniformly in p:  U = sum_g (3/4) 2^-(g-1) floor((g-1)/4) (F_all(g) - 0)   [J(p,g) - 1 <= floor((g-1)/4); the other primes: all primes >= 5]
U_up = sum(Fr(3, 4) / 2**(g - 1) * ((g - 1) // 4) * (Fp1(g) * bigg(g) - 1) for g in range(1, G0 + 1, 2)) + tail()
print("U (upper bound for Omega_p / f_p, every p >= 5): upper", up(U_up, 10), "; 137/240 + U < 1:", Fr(137, 240) + U_up < 1,
      "; 137/240 + U upper", up(Fr(137, 240) + U_up, 6))
for p in (5, 7, 11, 13, 17):
    Om = sum(Fr(3, 4) / 2**(g - 1) * (J(p, g) - 1) * f(p) * (Fp1(g, skip=p) * bigg(g) - 1) for g in range(1, G0 + 1, 2)) + tail() * f(p)
    print(f"  Omega_{p}: upper {up(Om, 12)} = {float(Om / f(p)):.6f} f_p;  (103/240) f_p = {float(Fr(103, 240) * f(p)):.6f}")
# plain list of the patterns for a check of the formula: primes <= 23, G <= 21, p = 5 at rank >= 2 with at least one more prime
def brute(p, maxq=23, gmax=21):
    ps = [q for q in primes_from5(maxq)]; tot = Fr(0); cnt = 0
    def rec(i, G, wt, np_, rkp):
        nonlocal tot, cnt
        if i == len(ps):
            if np_ >= 2 and rkp >= 2: tot += wt / 2**(G - 1); cnt += 1
            return
        q = ps[i]; rec(i + 1, G, wt, np_, rkp)
        j = 1
        while 1 + (j - 1) * (q - 1) <= gmax:
            rec(i + 1, max(G, 1 + (j - 1) * (q - 1)), wt * f(q), np_ + 1, j if q == p else rkp); j += 1
    rec(0, 1, Fr(1), 0, 0)
    return tot, cnt
for p in (5, 7):
    tot, cnt = brute(p)
    ps = primes_from5(23)
    form = Fr(0); prev = Fr(0)
    for g in range(1, 22, 2):
        x = Fr(1)
        for q in ps:
            if q != p: x *= 1 + J(q, g) * f(q)
        N = (J(p, g) - 1) * f(p) * (x - 1)
        form += (N - prev) / 2**(g - 1); prev = N
    print(f"  check, p = {p}: plain list of {cnt} patterns (primes <= 23, G <= 21): {float(tot):.12f}; formula with the same limits: {float(form):.12f}; equal: {tot == form}")
# the three constants of the case analysis
print("137/240 =", float(Fr(137, 240)), "; 1/2 + 1/15 + 1/240 =", Fr(1, 2) + Fr(1, 15) + Fr(1, 240), "; 27/64 + 1/15 + 1/240 =", Fr(27, 64) + Fr(1, 15) + Fr(1, 240),
      "; 2/15 =", Fr(2, 15))
for p in (5, 7, 11, 13):
    h = Fr(1, 2) * f(p)**2 / (2**(p - 1) - 1); q = Fr(1, 2**(p - 1) - 1)
    print(f"  p = {p}: h_p/f_p = {h / f(p)}, 1/(2^(p-1)-1) = {q}, (3/4)^(p-2) = {Fr(3, 4)**(p - 2)}, c1: {float(Fr(1, 2) + q + h / f(p)):.6f}, c3: {float(Fr(3, 4)**(p - 2) + q + h / f(p)):.6f}, b: {float(2 * q):.6f}")
# the bound for a given set of primes: SQ(P) = 1/2 + prod_(p in P)(1+f_p) - 1 - (1/2) sum_(p<q in P) f_p f_q
def SQ(P):
    x = Fr(1)
    for p in P: x *= 1 + f(p)
    return Fr(1, 2) + x - 1 - sum(f(P[a]) * f(P[b]) for a in range(len(P)) for b in range(a + 1, len(P))) / 2
for P in ([5], [5, 7], [5, 7, 11], [5, 7, 11, 13], [5, 7, 13], [5, 11, 13]):
    print(f"SQ({P}) = {SQ(P)} = {float(SQ(P)):.10f}")
print("SQ([5,7]) == 337/512:", SQ([5, 7]) == Fr(337, 512), "; SQ([5,7,11]) == 86549/131072:", SQ([5, 7, 11]) == Fr(86549, 131072),
      "; SQ([5,7,11,13]) - 354788671/536870912 =", float(SQ([5, 7, 11, 13]) - Fr(354788671, 536870912)))
# the family's value for the ten primes 3..31, the fraction of the text's below.out
famx = Fr(7196425005526471895016542702466003915371, 10889035741470030830827987437816582766592)
print("family, ten primes:", dn(famx, 13), "; Theorem B upper minus it: upper", up(thB - famx, 13))
gap = thB - famx
print("stability: primes p with f_p/4 > gap:", [p for p in PR if f(p) / 4 > gap], "; with (1 - 137/240 - U) f_p > gap:",
      [p for p in PR if (1 - Fr(137, 240) - U_up) * f(p) > gap], "; 1 - 137/240 - U lower:", dn(1 - Fr(137, 240) - U_up, 6))
print("SQ(all) - SQ(all without p) >= f_p: checked for p <= 31:",
      all(SQ([q for q in PR if q <= 61]) - SQ([q for q in PR if q <= 61 and q != p]) >= f(p) for p in PR if p <= 31))
print("other shapes (the text's Theorem 2), the largest: (OO) 0.656564 < 337/512 =", float(Fr(337, 512)))
# sqrt(2/pi) enclosure, checked by squaring with an enclosure of pi (3.14159265358979 < pi < 3.14159265358980)
s_lo = Fr(797884560802, 10**12); s_hi = Fr(797884560803, 10**12); pi_lo = Fr(314159265358979, 10**14); pi_hi = Fr(314159265358980, 10**14)
print("sqrt(2/pi) in (0.797884560802, 0.797884560803):", s_lo**2 * pi_hi < 2 < s_hi**2 * pi_lo,
      "; limit of beta(m) sqrt(m), odd m: lower", dn(s_lo * famx, 10), "upper", up(s_hi * thB, 10))
# what is left between SQ and the family: the patterns with all ranks 1 and an even number >= 4 of primes, at half weight
M_lo = Fr(1)
for q in PR: M_lo *= 1 - f(q)
M_lo *= (1 - Fr(4, 3) / 2**PMAX)          # prod(1 - a_i) >= 1 - sum a_i
M_up = Fr(1)
for q in PR: M_up *= 1 - f(q)
e2_lo = 2 * corr_lo; e2_up = 2 * corr_up
ev_up = ((P_up + M_up) / 2 - 1 - e2_lo) / 2; ev_lo = ((P_lo + M_lo) / 2 - 1 - e2_up) / 2
print("half the weight of the patterns with all ranks 1 and an even number >= 4 of primes: lower", dn(ev_lo, 13), "upper", up(ev_up, 13))
nocoin_up = (3 * P_up - M_lo) / 4; nocoin_lo = (3 * P_lo - M_up) / 4
print("the family without coincidences, (3 prod(1+f) - prod(1-f))/4: lower", dn(nocoin_lo, 13), "upper", up(nocoin_up, 13),
      "; SQ minus it: upper", up(thB - nocoin_lo, 13))
