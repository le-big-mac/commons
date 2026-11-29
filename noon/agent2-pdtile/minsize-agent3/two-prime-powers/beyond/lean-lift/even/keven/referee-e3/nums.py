# Referee's recomputation of the numbers of the text, in exact fractions, from the statements.
from fractions import Fraction as F
from decimal import Decimal, getcontext
import itertools, math
getcontext().prec = 40
def dec(x, n=24): return str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(10) ** -n))

PR = [5, 7, 11, 13, 17, 19, 23]
pi = {q: F(1, 2 ** (q - 2)) for q in PR}
sg = {q: F(1, 4 ** (q - 2)) for q in PR}
def kappa(p): return 2 * F(1, 4 ** (p - 1)) / (1 - F(1, 2 ** (p - 1)))
print("kappa_3, kappa_5, kappa_7 =", kappa(3), kappa(5), kappa(7))

def subsets(P):
    for r in range(len(P) + 1):
        for c in itertools.combinations(P, r):
            yield frozenset(c)
def prob(N, P):
    x = F(1)
    for q in P: x *= pi[q] if q in N else 1 - pi[q]
    return x
def sigma(P): return sum((sg[q] for q in P), F(0))

# ---- Theorem G: the fixed point, subsets by increasing size
def fixed(PRIMES):
    Kf = {}; Hf = {}
    for P in sorted(subsets(PRIMES), key=len):
        pP = prob(P, P)
        hs = F(5, 8) + sigma(P) / 2 + F(3, 8) * sum(prob(N, P) * Hf[N] for N in subsets(sorted(P)) if N != P)
        Hf[P] = hs / (1 - F(3, 8) * pP)
        ks = F(3, 4) + F(5, 8) * sigma(P) + sum(prob(N, P) * (Kf[N] / 4 + Hf[N] / 8) for N in subsets(sorted(P)) if N != P) + pP * Hf[P] / 8
        Kf[P] = ks / (1 - pP / 4)
    return Kf, Hf
def step(Kp, Hp, PRIMES):
    Kn = {}; Hn = {}
    for P in subsets(PRIMES):
        Kn[P] = F(3, 4) + F(5, 8) * sigma(P) + sum(prob(N, P) * (Kp[N] / 4 + Hp[N] / 8) for N in subsets(sorted(P)))
        Hn[P] = F(5, 8) + sigma(P) / 2 + F(3, 8) * sum(prob(N, P) * Hp[N] for N in subsets(sorted(P)))
    return Kn, Hn

Kf, Hf = fixed(PR)
fs = frozenset
print("K(empty) =", Kf[fs()], " H(empty) =", Hf[fs()])
print("K({5}) =", Kf[fs([5])], dec(Kf[fs([5])], 18), " H({5}) =", Hf[fs([5])])
print("K({7}) =", dec(Kf[fs([7])], 12))
print("K({5,7}) =", Kf[fs([5, 7])], dec(Kf[fs([5, 7])], 18))
print("K({5,7,11}) =", dec(Kf[fs([5, 7, 11])], 18))
Kall = Kf[fs(PR)]
print("K(primes<=23) =", dec(Kall, 24))
tail_sigma = F(16, 15) * F(1, 4 ** 27)
print("tail (29/30)(16/15)4^-27 =", dec(F(29, 30) * tail_sigma, 24), " upper end =", dec(Kall + F(29, 30) * tail_sigma, 24))
# one-prime closed forms of the text
for q in (5, 7):
    p_, s_ = pi[q], sg[q]
    Hq = 1 + (s_ / 2) / (1 - 3 * p_ / 8); Kq = F(7, 6) + ((p_ / 8) * (Hq - 1) + F(5, 8) * s_) / (1 - p_ / 4)
    print(f"closed form q={q}: H agrees {Hq == Hf[fs([q])]}, K agrees {Kq == Kf[fs([q])]}")
# K_n by iteration from K_0 = H_0 = 1 (finite depths, for the members evaluated)
Kn = {P: F(1) for P in subsets(PR[:3])}; Hn = dict(Kn)
Kdepth = {0: (Kn, Hn)}
for n in range(1, 5):
    Kn, Hn = step(Kn, Hn, PR[:3]); Kdepth[n] = (Kn, Hn)
for n in (1, 2, 3):
    for P in ([5], [7], [11], [5, 7]):
        print(f"K_{n}({P}) = {Kdepth[n][0][fs(P)]}  H_{n}({P}) = {Kdepth[n][1][fs(P)]}")
# monotone in n (check on all subsets of 5,7,11 for n<=4)
print("K_n, H_n increasing in n (n<=4, subsets of {5,7,11}):",
      all(Kdepth[n][0][P] >= Kdepth[n - 1][0][P] and Kdepth[n][1][P] >= Kdepth[n - 1][1][P] for n in range(1, 5) for P in Kdepth[0][0]))
# the tail inequality checked on the fixed point for all pairs P' subset P
ok = True
for P in subsets(PR):
    for Pp in subsets(sorted(P)):
        tau = sigma(P) - sigma(Pp)
        if not (0 <= Kf[P] - Kf[Pp] <= F(29, 30) * tau and 0 <= Hf[P] - Hf[Pp] <= F(4, 5) * tau): ok = False
print("0 <= K(P)-K(P') <= (29/30) tau and 0 <= H(P)-H(P') <= (4/5) tau for all P' in P (fixed point, primes<=23):", ok)

# ---- Theorem F
def a(q): return F(1, 2 ** (3 * q - 5)) / (1 - F(1, 2 ** (q - 1)))
assert all(a(q) == pi[q] * kappa(q) for q in PR)
sig23 = sigma(PR)
LF_lo = F(3, 4) + F(5, 8) * sig23 + F(5, 12) * (1 + a(5)) * (1 + a(7)) * (1 + a(11))
LF_hi = F(3, 4) + F(5, 8) * (sig23 + tail_sigma) + F(5, 12) * (1 + a(5)) * (1 + a(7)) * (1 + a(11))
prod23 = F(1)
for q in PR: prod23 *= 1 + a(q)
UF_hi = F(3, 4) + F(5, 8) * (sig23 + tail_sigma) + F(5, 12) * prod23 * (1 + F(1, 2 ** 81))
UF_lo = F(3, 4) + F(5, 8) * sig23 + F(5, 12) * prod23
print("L_F in [", dec(LF_lo, 20), ",", dec(LF_hi, 20), "]")
print("U_F in [", dec(UF_lo, 20), ",", dec(UF_hi, 20), "]   U_F - L_F <", dec(UF_hi - LF_lo, 20))
# is prod_{q>23}(1+a_q) < 1 + 2^-81 ?  a_29 = 2^-82/(1-2^-28); sum_{q>=29} a_q < a_29 * (1 + 2^-6 + ...) ; exp bound
a29 = F(1, 2 ** 82) / (1 - F(1, 2 ** 28))
print("a_29 * 1.02 < 2^-81:", a29 * F(102, 100) < F(1, 2 ** 81), " (sum over q>=29 of a_q <= a_29(1 + 2^-6/(1-2^-6)) and prod <= exp(sum))")
print("a_13 =", dec(a(13), 20), " (5/12) a_13 =", dec(F(5, 12) * a(13), 20))
print("F, 5 alone, limit:", F(7, 6) + F(5, 512) + F(5, 12) / 960, dec(F(7, 6) + F(5, 512) + F(5, 12) / 960, 10))
LF57 = F(3, 4) + F(5, 8) * (sg[5] + sg[7]) + F(5, 12) * (1 + a(5)) * (1 + a(7))
print("F, 5 and 7, limit:", dec(LF57, 10))
third = 1 + F(1, 6) + F(1, 128) * (1 + F(3, 64) / (1 - F(1, 16))) + F(1, 512) + F(4097, 8388608) + F(1, 8192)
print("third text's formula:", dec(third, 10), "  F(5,7) - it =", dec(LF57 - third, 10),
      " text's expression:", dec(a(5) / 24 + F(5, 12) * a(7) + F(5, 12) * a(5) * a(7) - F(1, 2 ** 23), 10))
print("(1/24)a_5 =", a(5) / 24, " (5/12)a_7 =", dec(F(5, 12) * a(7), 10))
print("record 9876481/8388608 =", dec(F(9876481, 8388608), 10))
print("sup G - L_F =", dec(Kall - LF_lo, 10))

def F_value(k, mq):
    # Theorem F's formula in its equality case, for a member with depths mq (dict q -> m_q)
    P = sorted(mq)
    c = (1 - F(1, 4 ** (k - 1))) / 6
    pr = F(1)
    s = F(0)
    for q in P:
        h = kappa(q) * (1 - F(1, 2 ** ((q - 1) * (mq[q] - 1))))
        pr *= 1 + F(1, 2 ** (q - 2)) * h
        s += F(1, 4 ** (q - 2))
    return F(3, 4) + F(5, 8) * s + ((1 + c) / 4 + F(1, 8)) * pr
print("F(1;5)", F_value(1, {5: 1}), "F(2;5)", F_value(2, {5: 1}), "F(2;5^2)", F_value(2, {5: 2}), "F(3;5^2)", F_value(3, {5: 2}),
      "F(1;7)", F_value(1, {7: 1}), "F(1;5,7)", F_value(1, {5: 1, 7: 1}), "F(2;5,7)", F_value(2, {5: 1, 7: 1}),
      "F(1;7^2)", F_value(1, {7: 2}), "F(1;11)", F_value(1, {11: 1}))

# ---- Theorem H: base K0(S) = (7/6) prod_{q in S cap {5,7,11}} (1+kappa_q), H0(S) = prod (1+kappa_q)
def hybrid(PRIMES, nmax, chains=(5, 7, 11), c3=F(1, 6), hq=None):
    K0 = {}; H0 = {}
    for S in subsets(PRIMES):
        pr = F(1)
        for q in S:
            if q in chains: pr *= 1 + (kappa(q) if hq is None else hq[q])
        K0[S] = (1 + c3) * pr; H0[S] = pr
    out = [(K0, H0)]
    for n in range(1, nmax + 1):
        out.append(step(out[-1][0], out[-1][1], PRIMES))
    return out
hy = hybrid(PR, 8)
for n in range(0, 9):
    print(f"hybrid n={n}: {dec(hy[n][0][fs(PR)], 22)}")
best = hy[4][0][fs(PR)]
print("n=4 minus upper end of sup G:", dec(best - (Kall + F(29, 30) * tail_sigma), 22))
print("is n=4 the largest n (0..8):", max(range(9), key=lambda n: hy[n][0][fs(PR)]))
h5 = hybrid([5], 8)
for n in range(0, 9):
    print(f"hybrid {{5}} n={n}: {h5[n][0][fs([5])]} = {dec(h5[n][0][fs([5])], 18)}")
print("7108114271/6039797760 =", dec(F(7108114271, 6039797760), 18), " minus K({5}):", dec(F(7108114271, 6039797760) - Kf[fs([5])], 18))
# a finite member of the hybrid: n=2 over {5}, one layer of the chain of 3 and one of 5: base (9/8)(129/128), 129/128
hf = hybrid([5], 2, c3=F(1, 8), hq={5: kappa(5) * (1 - F(1, 2 ** 4))})
print("hybrid n=2 over {5}, k'=1, m'=1:", hf[2][0][fs([5])], " n=1:", hf[1][0][fs([5])], " base:", hf[0][0][fs([5])], hf[0][1][fs([5])])
# variants (referee's own tries): chains for ALL primes of P in the base is not computed here (coincidences);
# switch level per prime is tried in tries.py
# sqrt(2/pi) * K
import decimal
two_over_pi = Decimal(2) / Decimal("3.14159265358979323846264338327950288419716939937510")
print("sqrt(2/pi)*1.1774991551864 =", (two_over_pi.sqrt() * Decimal("1.1774991551864")).quantize(Decimal(10) ** -12))

# ---- Corollary R2
def coro(PRIMES, extra_sigma=F(0), b1=F(1248953, 10 ** 6), b0=F(1014671, 10 ** 6), tailP=F(1)):
    s = sigma(PRIMES) + extra_sigma
    P0 = F(1)
    for q in PRIMES: P0 *= 1 - pi[q]
    P0 *= tailP
    return F(3, 4) + F(5, 8) * s + F(5, 12) * P0 + (1 - P0) * (b1 / 4 + b0 / 8), s, P0
# all primes: sigma < sig23 + tail ; P_empty > prod_{q<=23}(1-pi_q) * (1 - sum_{q>23} pi_q), sum_{q>23} pi_q < 2^-27 * 4/3
tailP = 1 - F(4, 3) * F(1, 2 ** 27)
val, s, P0 = coro(PR, tail_sigma, tailP=tailP)
print("R2 all primes: sigma <", dec(s, 12), " P_empty >", dec(P0, 12), " bound", dec(val, 10))
print("R2 {5}:", dec(coro([5])[0], 10), "  with 1.248953 twice, all primes:", dec(coro(PR, tail_sigma, b0=F(1248953, 10 ** 6), tailP=tailP)[0], 10),
      "  {5} with 1.248953 twice:", dec(coro([5], b0=F(1248953, 10 ** 6))[0], 10))
# §7 numbers
print("(7/6)kappa_5 =", dec(F(7, 6) * kappa(5), 9), " K({5})-7/6 =", dec(Kf[fs([5])] - F(7, 6), 9),
      " (7/6)kappa_7 =", dec(F(7, 6) * kappa(7), 10), " K({7})-7/6 =", dec(Kf[fs([7])] - F(7, 6), 10))
print("K({5})-7/6-5/512 =", dec(Kf[fs([5])] - F(7, 6) - F(5, 512), 9), " 37/64 of it:", dec(F(37, 64) * (Kf[fs([5])] - F(7, 6) - F(5, 512)), 9))
print("9539/8192 == 1+1/8+1/32+(7/8)/128+(11/16)/512:", F(9539, 8192) == 1 + F(1, 8) + F(1, 32) + F(7, 8) / 128 + F(11, 16) / 512)
print("G-structure 3 layers of 3 over 2 of 5 (text's expression):", F(3, 4) + F(5, 512) + F(1, 4) * (F(1, 8) * F(597, 512) + F(7, 8) * F(37, 32)) + F(1, 8) * (F(1, 8) * F(129, 128) + F(7, 8)))
print("227/1048576 == 2/16^4 - (37/64)(1/8)[(1/4)(5/512)+(1/8)(1/128)]:", F(227, 1048576), F(2, 16 ** 4) - F(37, 64) * F(1, 8) * (F(1, 4) * F(5, 512) + F(1, 8) * F(1, 128)))
