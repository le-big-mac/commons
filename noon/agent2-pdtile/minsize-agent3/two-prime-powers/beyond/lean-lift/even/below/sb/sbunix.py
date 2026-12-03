# The bound of Theorem 5 (iii) in exact arithmetic: rational numbers, and integer square roots rounded to the safe side.
# For each M0 it prints a rational upper bound U and a rational lower bound L of the real number nu(M0) (the same expression,
# every root rounded up for U and down for L), so that the digits common to both are proved.
# usage: sbunix.py M0 [M0 ...]
import sys
from fractions import Fraction
from math import isqrt
from sblib import pat_G, pat_P, pat_g, pat_phi, pat_s, omega, omega_base, ceil_div

PREC = 10 ** 40
LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
LISTSET = {tuple(sorted(p)) for p in LIST}


def sqrt_up(fr):
    """a rational number >= sqrt(fr), within 2/PREC of it"""
    fr = Fraction(fr)
    return Fraction(isqrt((fr.numerator * PREC * PREC) // fr.denominator) + 1, PREC)


def sqrt_down(fr):
    fr = Fraction(fr)
    return Fraction(isqrt((fr.numerator * PREC * PREC) // fr.denominator), PREC)


def u2_listed(pat, M0):
    """the SQUARE of the uniform term of a listed pattern: the largest, over k >= G and k - 1 + P <= N <= k g, of the least of
    N omega(k)^2,  N 4^(1 - ceil(N phi/g)),  4^-(E-1) (M0 + 1)/(phi M0/g - 2(E-1) + 1/2)  (the third only if its
    denominator is at least 3/2).  All rational."""
    G, P, g, phi, s = pat_G(pat), pat_P(pat), pat_g(pat), pat_phi(pat), pat_s(pat)
    best, where = Fraction(0), None
    k = G
    while True:
        # every larger k: the term is at most 2^-(k-1+s) sqrt((k+s) g/phi)   (proof of Theorem 5 (iii))
        if Fraction(1, 4 ** (k - 1 + s)) * (k + s) * g / phi <= best:
            break
        for N in range(k - 1 + P, k * g + 1):
            r = ceil_div(N * phi, g)
            # every larger N: sqrt(N') 2^(1 - N' phi/g) decreases from N' = g/phi on, and is at most sqrt(N) 2^(1 - floor(N phi/g))
            if N * phi >= g and Fraction(N, 4 ** ((N * phi) // g - 1)) <= best:
                break
            b1 = N * omega(pat, k) ** 2
            b2 = Fraction(N, 4 ** (r - 1))
            E = max(r, k + s)
            den = Fraction(phi * M0, g) - 2 * (E - 1) + Fraction(1, 2)
            v = min(b1, b2)
            which = "I" if v == b1 else "I'"
            if den >= Fraction(3, 2):
                b3 = Fraction(1, 4 ** (E - 1)) * (M0 + 1) / den
                if b3 < v:
                    v, which = b3, "II"
            if v > best:
                best, where = v, (k, N, which)
        k += 1
    return best, where


PRIMES = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]


def patterns_upto(Nmax):
    out = []

    def rec(i, cur):
        if i < 0:
            if cur:
                pat = tuple(sorted(cur))
                if pat_G(pat) + pat_P(pat) - 1 <= Nmax:
                    out.append(pat)
            return
        p = PRIMES[i]
        rec(i - 1, cur)
        j = 1
        while 1 + (j - 1) * (p - 1) + (max([q for q, _ in cur] + [p])) - 1 <= Nmax:
            rec(i - 1, cur + [(p, j)])
            j += 1
    rec(len([p for p in PRIMES if p <= Nmax]) - 1, [])
    return out


def cnt_without3(N):
    """the number of patterns without 3 with N(d*) = N: a rank for the largest prime P and a rank or absence for each prime
    q with 5 <= q < P, every rank j with 1 + (j-1)(q-1) <= g; those with G = g exactly are F(P, g) - F(P, g-1); N = g + P - 1."""
    def J(q, g):
        return 1 + (g - 1) // (q - 1)

    def F(P, g):
        if g < 1:
            return 0
        v = J(P, g)
        for q in PRIMES:
            if q < P:
                v *= 1 + J(q, g)
        return v
    return sum(F(P, N - P + 1) - F(P, N - P) for P in PRIMES if N - P + 1 >= 1)


pats = patterns_upto(33)
assert len(pats) == 1961
byN = {}
for p in pats:
    n_ = pat_G(p) + pat_P(p) - 1
    byN[n_] = byN.get(n_, 0) + 1
for n_ in sorted(byN):
    assert byN[n_] == cnt_without3(n_)
for N in range(3, 34):
    assert cnt_without3(N) == byN.get(N, 0)
print("1,961 patterns without 3 with N <= 33; their number for each N <= 33 is that of the product formula without 3")
# a second list, to N = 41, against the formula
pats41 = patterns_upto(41)
by41 = {}
for p in pats41:
    n_ = pat_G(p) + pat_P(p) - 1
    by41[n_] = by41.get(n_, 0) + 1
for N in range(3, 42):
    assert cnt_without3(N) == by41.get(N, 0), N
print("a list of the %d patterns without 3 with N <= 41: the same numbers as the formula for every N <= 41" % len(pats41))


def parts_common(rt):
    """the three parts that do not depend on M0, with the roots rounded by rt (sqrt_up or sqrt_down)"""
    unl = Fraction(0)
    for p in pats:
        if p in LISTSET:
            continue
        w = omega(p, pat_G(p))
        x = w.denominator.bit_length() - 1
        assert w == Fraction(1, 2 ** x)                    # a power of 1/2, so log2(1/w) = x is an integer
        unl += rt(w * w * (x + 1) * pat_g(p) / pat_phi(p))
    mid = Fraction(0)
    for N in range(35, 62, 2):
        mid += cnt_without3(N) * Fraction(1, 2 ** (N - 2)) * rt(rt(Fraction(N ** 3, 3)))        # sqrt(N) (N/3)^(1/4)
    x = Fraction(5783, 10000)
    T31 = 2 * 32 * x ** 31 * rt(rt(Fraction(63 * 63 * 21)))                                      # 2 sqrt(63) 32 x^31 21^(1/4)
    ratio = x * Fraction(33, 32) * rt(rt(Fraction(65, 63) ** 3))                                 # x (65/63)^(3/4) (33/32)
    tail = T31 / (1 - ratio)
    return unl, mid, tail, T31, ratio


def digits(fr, n=12):
    return "%.*f" % (n, float(fr)) if False else str((fr * 10 ** n).__floor__()).rjust(n + 1, "0")


def show(fr, n=12):
    """the decimal number cut at n places (a lower value)"""
    v = (fr * 10 ** n).__floor__()
    sgn = str(v).rjust(n + 1, "0")
    return sgn[:-n] + "." + sgn[-n:]


def show_up(fr, n=12):
    """the decimal number rounded UP at n places (an upper value)"""
    v = -((-fr * 10 ** n).__floor__())
    sgn = str(v).rjust(n + 1, "0")
    return sgn[:-n] + "." + sgn[-n:]


def cnt_with3(N):
    """root/one's cnt(N): the product formula with the prime 3 kept"""
    P3 = [3] + PRIMES
    def J(q, g):
        return 1 + (g - 1) // (q - 1)
    def F(P, g):
        if g < 1:
            return 0
        v = J(P, g)
        for q in P3:
            if q < P:
                v *= 1 + J(q, g)
        return v
    return sum(F(P, N - P + 1) - F(P, N - P) for P in P3 if N - P + 1 >= 1)


assert [cnt_with3(N) for N in range(3, 22, 2)] == [1, 3, 6, 8, 17, 47, 42, 97, 218, 260]       # the row printed in root/one, section 4


cu = parts_common(sqrt_up)
cd = parts_common(sqrt_down)
print("(every lower value is cut at the digits shown, every upper value is rounded up at them)")
print("unlisted patterns with N <= 33 (%d): between %s and %s" % (len(pats) - len(LIST), show(cd[0]), show_up(cu[0])))
print("patterns with 35 <= N <= 61:          between %s and %s   (%d patterns without 3)" % (show(cd[1]), show_up(cu[1]), sum(cnt_without3(N) for N in range(35, 62, 2))))
print("patterns with N >= 63:                between %s and %s   (T/(1 - q) with T below %s, q below %s)" % (show(cd[2]), show_up(cu[2]), show_up(cu[3], 15), show_up(cu[4], 8)))
for M0 in [int(a) for a in sys.argv[1:]]:
    lu, ld = Fraction(0), Fraction(0)
    det = []
    for p in LIST:
        u2, wh = u2_listed(p, M0)
        lu += sqrt_up(u2)
        ld += sqrt_down(u2)
        det.append((p, sqrt_up(u2), wh))
    U = lu + cu[0] + cu[1] + cu[2]
    L = ld + cd[0] + cd[1] + cd[2]
    assert L <= U and U - L < Fraction(1, 10 ** 30)
    print("M0 = %d: listed patterns between %s and %s" % (M0, show(ld), show_up(lu)))
    for p, v, wh in det[:6]:
        print("      %-22s below %s at (k, N, bound) = %s" % (p, show_up(v, 9), wh))
    print("   nu(%d): %s < nu < %s   (U - L < 1e-30)" % (M0, show(L, 15), show(U + Fraction(1, 10 ** 15), 15)))
    for bound in ("0.032801", "0.032088", "0.031934", "0.03281", "0.035"):
        print("      nu(%d) < %s: %s" % (M0, bound, U < Fraction(bound)))
    if M0 == 100:
        # two numbers of the referees' second looks, formed again
        def mid3(rt):
            return sum(cnt_with3(N) * Fraction(1, 2 ** (N - 2)) * rt(rt(Fraction(N ** 3, 3))) for N in range(35, 62, 2))
        m3u, m3d = mid3(sqrt_up), mid3(sqrt_down)
        print("   with the prime 3 kept in the count (root/one's own cnt(N)) the part 35 <= N <= 61 is between %s and %s, %.3f times the part without 3;"
              % (show(m3d), show_up(m3u), float(m3d / cd[1])))
        print("      nu(100) would then be between %s and %s; below 0.03281: %s; below 0.035: %s"
              % (show(L - cd[1] + m3d, 9), show_up(U - cu[1] + m3u, 9), U - cu[1] + m3u < Fraction("0.03281"), U - cu[1] + m3u < Fraction("0.035")))
        tq = cu[3] / (1 - Fraction(61052, 100000))
        print("   with the rounded quotient 0.61052 in the place of q the fourth part would be below %s and nu(100) below %s (outside the interval above)"
              % (show_up(tq), show_up(U - cu[2] + tq, 12)))
