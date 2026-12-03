# The bound of Theorem 5 (iii), uniform in m: nu(M0) with |N'(B)| <= nu(M0) * C(m, m/2) for every even m >= M0.
# usage: sbuni.py M0
# Square roots in floating point; every term is multiplied by UP = 1 + 1e-9 before it is added.
import sys
from fractions import Fraction
from math import sqrt, log2
from sblib import pat_G, pat_P, pat_g, pat_phi, pat_s, omega, omega_base, ceil_div

M0 = int(sys.argv[1])
UP = 1 + 1e-9
LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
LISTSET = {tuple(sorted(p)) for p in LIST}


def u_listed(pat):
    """sup over k >= G, N of min( sqrt(N) omega(pat, k), sqrt(N) 2^(1 - ceil(N phi/g)), II_u ), for every even m >= M0"""
    G, P, g, phi, s = pat_G(pat), pat_P(pat), pat_g(pat), pat_phi(pat), pat_s(pat)
    best, where = 0.0, None
    k = G
    while True:
        if 2.0 ** (-(k - 1 + s)) * sqrt((k + s) * g / phi) * UP <= best:      # every larger k is below best
            break
        for N in range(k - 1 + P, k * g + 1):
            r = ceil_div(N * phi, g)
            b2 = sqrt(N) * 2.0 ** (1 - r)
            if N * phi >= g and sqrt(N) * 2.0 ** (1 - N * phi / g) * UP <= best:   # decreasing in N from here on
                break
            b1 = sqrt(N) * float(omega(pat, k))
            E = max(r, k + s)
            den = phi * M0 / g - 2 * (E - 1) + 0.5
            b3 = 2.0 ** (-(E - 1)) * sqrt((M0 + 1) / den) if den >= 1.5 else float("inf")
            v = min(b1, b2, b3) * UP
            if v > best:
                best, where = v, (k, N, "I" if v == b1 * UP else ("I'" if v == b2 * UP else "II"))
        k += 1
    return best, where


def u_unlisted(pat):
    w = float(omega(pat, pat_G(pat)))
    return w * sqrt((log2(1 / w) + 1) * pat_g(pat) / pat_phi(pat)) * UP


PRIMES = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]


def patterns_upto(Nmax):
    """all patterns without 3 with N(d*) = G + P - 1 <= Nmax, one by one"""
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


def cnt_formula(N):
    """the number of patterns without 3 with N(d*) = N, by the product formula of root/one section 4 (without the prime 3)"""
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
    tot = 0
    for P in PRIMES:
        g = N - P + 1
        if g >= 1:
            tot += F(P, g) - F(P, g - 1)
    return tot


pats = patterns_upto(33)
print("patterns without 3 with N <= 33: %d (P2's text: 1,961)" % len(pats))
sb = sum(omega_base(p) for p in pats)
print("sum of the base weights over them: %.7f (P2's text: 0.0146121)" % float(sb))
byN = {}
for p in pats:
    n_ = pat_G(p) + pat_P(p) - 1
    byN[n_] = byN.get(n_, 0) + 1
for n_ in sorted(byN):
    assert byN[n_] == cnt_formula(n_), (n_, byN[n_], cnt_formula(n_))
print("the count by N agrees with the product formula for every N <= 33")
for p in LIST:
    assert tuple(sorted(p)) in set(pats)

tot_listed = 0.0
print("listed patterns, uniform bound for every even m >= %d (unit C(m, m/2)), with (k, N, which bound):" % M0)
for p in LIST:
    v, wh = u_listed(p)
    tot_listed += v
    print("   %-28s %.6f  %s" % (p, v, wh))
tot_unl = sum(u_unlisted(p) for p in pats if p not in LISTSET)
big = sorted(((u_unlisted(p), p) for p in pats if p not in LISTSET), reverse=True)[:6]
mid = 0.0
midplain = 0.0
for N in range(35, 62, 2):
    cn = cnt_formula(N)
    mid += cn * 2.0 ** (-(N - 2)) * sqrt(N) * (N / 3) ** 0.25 * UP
    midplain += cn * 2.0 ** (-(N - 2))
x = 0.5783
T31 = 2 * sqrt(63) * 32 * x ** 31 * (63 / 3) ** 0.25
ratio = x * (65 / 63) ** 0.75 * (33 / 32)
tail = T31 / (1 - ratio) * UP
print("sum over the listed patterns:              %.6f" % tot_listed)
print("unlisted patterns with N <= 33 (%d):      %.6f   largest: %s" % (len(pats) - len(LIST), tot_unl, [(round(a, 7), b) for a, b in big[:4]]))
print("patterns with 35 <= N <= 61:               %.6f   (their plain weights 2^-(N-2) add up to %.3e; kconst/one: 2.4e-6 with the prime 3)" % (mid, midplain))
print("patterns with N >= 63:                     %.6f   (first term %.3e, quotient %.5f)" % (tail, T31, ratio))
nu = tot_listed + tot_unl + mid + tail
print("nu(%d) = %.6f (with more digits: %.9f)" % (M0, nu, nu))
print("nu <= 0.035:", nu <= 0.035)
