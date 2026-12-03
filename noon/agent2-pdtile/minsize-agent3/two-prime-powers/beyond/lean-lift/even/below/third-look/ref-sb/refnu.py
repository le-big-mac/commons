"""The numbers of the proof of Theorem 5 (iii) of sb's text, formed again from its words (not from its programs).
Decimal arithmetic at 60 places for the roots; fractions for everything rational."""
import sys
from fractions import Fraction as F
from math import comb, prod
from decimal import Decimal as D, getcontext

getcontext().prec = 60


def dec(fr):
    return D(fr.numerator) / D(fr.denominator)


def c(r):
    if r == 0:
        return F(1)
    return F(comb(r, r // 2), 2 ** r)


def primes_from(lo, hi):
    return [p for p in range(lo, hi + 1) if p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))]


# ---------- patterns: tuples of (p, j), primes increasing
def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def P_of(pat):
    return max(p for p, j in pat)


def N_of(pat):
    return G_of(pat) + P_of(pat) - 1


def s_of(pat):
    return sum(p - 2 for p, j in pat)


def g_of(pat):
    return prod(p for p, j in pat)


def phi_of(pat):
    return prod(p - 1 for p, j in pat)


def omega(pat, k):
    if len(pat) == 1:
        p, j = pat[0]
        w = F(1, 2 ** (k - 1)) * F(1, 4 ** (p - 2))
        if pat == ((5, 1),):
            w = min(w, F(257, 32768))
        if pat == ((7, 1),):
            w = min(w, F(4097, 8388608))
        return w
    return F(1, 2 ** (k - 1)) * F(1, 2 ** s_of(pat))


LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]


def list_patterns(nmax, lowest=5):
    """every pattern with primes >= lowest and N(d*) <= nmax, one by one (a plain list, no formula)"""
    res = []
    ps = primes_from(lowest, nmax)

    def rec(i, cur):
        if cur:
            pat = tuple(cur)
            if N_of(pat) <= nmax:
                res.append(pat)
        for t in range(i, len(ps)):
            p = ps[t]
            j = 1
            while True:
                cand = cur + [(p, j)]
                # N >= 1 + (j-1)(p-1) + p - 1 for this prime alone
                if 1 + (j - 1) * (p - 1) + p - 1 > nmax:
                    break
                rec(t + 1, cand)
                j += 1

    rec(0, [])
    return res


def J(p, g):
    return 1 + (g - 1) // (p - 1)      # floor; J(p, 0) = 0


def count_le(P, g, lowest):
    """patterns with largest prime P and G <= g"""
    if g < 1:
        return 0
    n = J(P, g)
    for q in primes_from(lowest, P - 1):
        n *= 1 + J(q, g)
    return n


def cnt_formula(N, lowest):
    tot = 0
    for P in primes_from(lowest, N):
        g = N - P + 1
        if g >= 1:
            tot += count_le(P, g, lowest) - count_le(P, g - 1, lowest)
    return tot


print("=== 1. the patterns")
pats41 = list_patterns(41)
byN = {}
for pat in pats41:
    byN[N_of(pat)] = byN.get(N_of(pat), 0) + 1
print("patterns without 3 with N <= 41, listed one by one:", len(pats41))
print("   with N <= 33:", sum(v for n, v in byN.items() if n <= 33))
print("   the list equals the formula (sum over P >= 5 of the difference) at every N <= 41:",
      all(byN.get(N, 0) == cnt_formula(N, 5) for N in range(1, 42)))
print("   every N(d*) odd:", all(n % 2 == 1 for n in byN))
pats33 = [p for p in pats41 if N_of(p) <= 33]
print("   all eighteen listed patterns have N <= 33:", all(N_of(p) <= 33 for p in LIST), "; they are among the list:",
      all(p in set(pats33) for p in LIST), "; N of the eighteen:", [N_of(p) for p in LIST])
base = {p: omega(p, G_of(p)) for p in pats33}
sb = sum(base.values())
sl = sum(base[p] for p in LIST)
print("   sum of the base weights, N <= 33: %.7f ; of the eighteen: %.9f ; rho = (0.014671 - that)/2 = %.9f"
      % (float(sb), float(sl), float((F(14671, 10 ** 6) - sl) / 2)))
pats25_3 = list_patterns(25, lowest=3)
by3 = {}
for pat in pats25_3:
    by3[N_of(pat)] = by3.get(N_of(pat), 0) + 1
print("   with the prime 3: list against formula for N <= 25:", all(by3.get(N, 0) == cnt_formula(N, 3) for N in range(1, 26)),
      "; cnt(N) for N = 3, 5, ..., 21 by the formula:", [cnt_formula(N, 3) for N in range(3, 22, 2)])

print()
print("=== 2. the second part: unlisted patterns with N <= 33")
unl = [p for p in pats33 if p not in set(LIST)]
tot2 = D(0)
allpow2 = True
for p in unl:
    w = base[p]
    if w.numerator != 1 or (w.denominator & (w.denominator - 1)) != 0:
        allpow2 = False
    x = w.denominator.bit_length() - 1          # log2(1/w)
    tot2 += dec(w) * (D(x + 1) * D(g_of(p)) / D(phi_of(p))).sqrt()
print("unlisted:", len(unl), "; every weight a power of 2:", allpow2, "; sum of w*sqrt((log2(1/w)+1) g/phi) =", str(tot2)[:22])
# is the bound of the text right for each?  sup over real N of sqrt(N) min(w, 2^(1 - N phi/g)), by a fine scan, for a sample
import math
worst = 0.0
for p in unl[::37]:
    w = float(base[p]); a = phi_of(p) / g_of(p)
    bound = w * math.sqrt((math.log2(1 / w) + 1) / a)
    best = max(math.sqrt(n) * min(w, 2 ** (1 - n * a)) for n in [i / 50 for i in range(1, 50 * 400)])
    worst = max(worst, best / bound)
print("   scan of sup_N sqrt(N) min(w, 2^(1-N phi/g)) against the closed form, a sample of", len(unl[::37]), "patterns: largest quotient %.6f" % worst)

print()
print("=== 3. the third part: 35 <= N <= 61")


def term35(N):
    return D(N).sqrt() * (D(N) / D(3)).sqrt().sqrt() / (D(2) ** (N - 2))


cn = {N: cnt_formula(N, 5) for N in range(35, 62, 2)}
tot3 = sum(D(cn[N]) * term35(N) for N in cn)
print("patterns without 3 with 35 <= N <= 61 by the formula:", sum(cn.values()), "; the part:", str(tot3)[:22])
cn3 = {N: cnt_formula(N, 3) for N in range(35, 62, 2)}
tot3w = sum(D(cn3[N]) * term35(N) for N in cn3)
print("   with the prime 3 kept in the count:", str(tot3w)[:22], "; quotient %.4f" % float(tot3w / tot3))
# the steps of the bound for N >= 35: w <= 2^-(N-2) for every listed pattern with N <= 41, and g/phi <= sqrt(P/3)
ok1 = all(omega(p, G_of(p)) <= F(1, 2 ** (N_of(p) - 2)) for p in pats41)
ok2 = all(F(g_of(p), phi_of(p)) ** 2 <= F(P_of(p), 3) for p in pats41)
print("   on the 11840 listed patterns: w <= 2^-(N-2):", ok1, "; (g/phi)^2 <= P/3:", ok2)
# is the third part an upper bound of the true sum of sup-bounds over the patterns 35 <= N <= 41 of my list?
true35 = D(0)
for p in pats41:
    if N_of(p) >= 35:
        w = base.get(p) or omega(p, G_of(p))
        x = w.denominator.bit_length() - 1
        true35 += dec(w) * (D(x + 1) * D(g_of(p)) / D(phi_of(p))).sqrt()
part3541 = sum(D(cn[N]) * term35(N) for N in (35, 37, 39, 41))
print("   N = 35..41: sum of the closed forms pattern by pattern %.3e <= the count times the cruder term %.3e: %s"
      % (float(true35), float(part3541), true35 <= part3541))

print()
print("=== 4. the fourth part: N >= 63")
x = D("0.5783")
T1 = 2 * D(63).sqrt() * 32 * x ** 31 * D(21).sqrt().sqrt()
T2 = 64 * x ** 31 * D(63 * 63 * 21).sqrt().sqrt()
q = x * (D(65) / D(63)).sqrt() * (D(65) / D(63)).sqrt().sqrt() * D(33) / D(32)
tot4 = T1 / (1 - q)
print("T (first form) =", str(T1)[:24], "; T (second form) =", str(T2)[:24], "; equal to 50 places:", abs(T1 - T2) < D(10) ** -50)
print("   T < 4.6042e-5:", T1 < D("4.6042e-5"), "; q =", str(q)[:18], "; q < 0.610516:", q < D("0.610516"), "; q < 0.61052:", q < D("0.61052"))
print("   T/(1 - q) =", str(tot4)[:22])
tot4r = T1 / (1 - D("0.61052"))
print("   with 0.61052 in the place of q: T/(1 - 0.61052) =", str(tot4r)[:22])
tot4rr = D("4.604e-5") / (1 - D("0.61052"))
print("   with both rounded numbers (4.604e-5 and 0.61052):", str(tot4rr)[:22])


def tterm(u):
    return 2 * D(2 * u + 1).sqrt() * (u + 1) * x ** u * (D(2 * u + 1) / D(3)).sqrt().sqrt()


quo = [tterm(u + 1) / tterm(u) for u in range(31, 400)]
print("   the quotient of consecutive terms falls with u (u = 31..399):", all(quo[i + 1] < quo[i] for i in range(len(quo) - 1)),
      "; quotient at 31 equals q:", abs(quo[0] - q) < D(10) ** -50)
s400 = sum(tterm(u) for u in range(31, 2000))
print("   the plain sum of the terms u = 31..1999 with x = 0.5783: %s <= T/(1-q): %s" % (str(s400)[:18], s400 <= tot4))
# the same sum when the terms are the pattern-count terms: sum over N>=63 of count * 2^-(N-2) sqrt(N) (N/3)^(1/4), N <= 99, without 3
tail_true = sum(D(cnt_formula(N, 5)) * term35(N) for N in range(63, 100, 2))
tail_with3 = sum(D(cnt_formula(N, 3)) * term35(N) for N in range(63, 100, 2))
print("   for comparison, the count (without 3) times the term for N = 63..99: %.3e ; with 3: %.3e" % (float(tail_true), float(tail_with3)))
print("   root/one's bound cnt(N) 2^-(N-2) <= 2 (u+1) x^u with x = 0.5783 and the formula's cnt with 3, N = 63..199:",
      all(D(cnt_formula(N, 3)) / D(2) ** (N - 2) <= 2 * D((N - 1) // 2 + 1) * x ** ((N - 1) // 2) for N in range(63, 200, 2)))
print("   the same for N = 3..61 (where the text does not use it):",
      [N for N in range(3, 62, 2) if not D(cnt_formula(N, 3)) / D(2) ** (N - 2) <= 2 * D((N - 1) // 2 + 1) * x ** ((N - 1) // 2)])

print()
print("=== 5. the first part: the listed patterns, and nu")


def u_listed(pat, M0):
    """largest over (k, N) of the least of the three; squares compared as fractions"""
    g, ph, s, P, G = g_of(pat), phi_of(pat), s_of(pat), P_of(pat), G_of(pat)
    best = F(0)
    arg = None
    k = G
    while True:
        w = omega(pat, k)
        if k * g * w * w < best:        # sqrt(N) w <= sqrt(k g) w, and this falls with k
            break
        for N in range(k - 1 + P, k * g + 1):
            cl = -((-N * ph) // g)       # ceil(N phi / g)
            sec = F(N) * F(4) ** (1 - cl)
            if F(N) * F(4) ** (1 - (N * ph) // g) * 4 < best:
                break                   # every later N has a second number below the best (N 4^(-N phi/g) falls for N >= 2)
            a = F(N) * w * w
            v = min(a, sec)
            E = max(cl, k + s)
            den = F(ph * M0, g) - 2 * (E - 1)
            if den >= 1:
                third = F(1, 4 ** (E - 1)) * F(M0 + 1) / (den + F(1, 2))
                which = "I" if a <= sec and a <= third else ("I'" if sec <= third else "II")
                v = min(v, third)
            else:
                which = "I" if a <= sec else "I'"
            if v > best:
                best, arg = v, (k, N, which)
        k += 1
    return best, arg


for M0 in (100, 400, 2000):
    tot1 = D(0)
    lines = []
    for pat in LIST:
        b, arg = u_listed(pat, M0)
        r = dec(b).sqrt()
        tot1 += r
        lines.append((pat, str(r)[:12], arg))
    nu = tot1 + tot2 + tot3 + tot4
    print("M0 = %d: listed patterns %s ; nu = %s" % (M0, str(tot1)[:18], str(nu)[:22]))
    for pat, r, arg in lines[:6]:
        print("      ", pat, r, arg)
    if M0 == 100:
        print("       which bound is the least at the largest, all eighteen:", [a[2] for _, _, a in lines])
        print("   nu(100) with the prime 3 in the third part:", str(tot1 + tot2 + tot3w + tot4)[:16],
              "; with 0.61052 in the place of q:", str(tot1 + tot2 + tot3 + tot4r)[:18],
              "; with both rounded numbers:", str(tot1 + tot2 + tot3 + tot4rr)[:18])
        print("   0.03281 - nu(100) =", str(D("0.03281") - nu)[:16])
print()
print("=== 6. what N takes: the three sums rounded up")
for name, val, taken in (("unlisted N <= 33", tot2, "0.000278170"), ("35 <= N <= 61", tot3, "0.000002514"), ("N >= 63", tot4, "0.000118213")):
    print("   %-18s %s < %s: %s" % (name, str(val)[:18], taken, val < D(taken)))
print("   their sum:", str(tot2 + tot3 + tot4)[:16], "; N's lambda 0.000398897 is above it:", tot2 + tot3 + tot4 < D("0.000398897"),
      "; 0.000278170 + 0.000002514 + 0.000118213 =", D("0.000278170") + D("0.000002514") + D("0.000118213"))
