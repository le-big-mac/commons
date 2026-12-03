# refcheck_c.py -- referee n1a: sb's three sums for the patterns outside its list formed again from the words of
# sb's proof of Theorem 5 (iii); sa's two terms that are constant in the unit 2^m; the size named in part 0, item 2 (a).
# Floating point.  Usage: refcheck_c.py
import math
from math import sqrt, log2, log, lgamma, exp
from itertools import product


def primes(lo, hi):
    return [q for q in range(lo, hi + 1) if all(q % r for r in range(2, int(q ** 0.5) + 1))]


LISTED = {frozenset(x) for x in [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)),
          ((11, 1),), ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),),
          ((5, 3), (7, 1)), ((13, 1),), ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]}
assert len(LISTED) == 18

# (1) every pattern without 3 with N = G + P - 1 <= 33, by a walk over the primes from the largest down
pats = []
PR = primes(5, 33)


def walk(i, cur):
    # cur: list of (p, j); i: index into PR of the next prime to decide (ascending)
    if i == len(PR):
        if cur:
            G = max(1 + (j - 1) * (p - 1) for p, j in cur)
            P = max(p for p, j in cur)
            if G + P - 1 <= 33:
                pats.append(tuple(cur))
        return
    p = PR[i]
    walk(i + 1, cur)
    j = 1
    while 1 + (j - 1) * (p - 1) + p - 1 <= 33:      # with this prime alone N would already be this
        walk(i + 1, cur + [(p, j)])
        j += 1


walk(0, [])
print('patterns without 3 with N <= 33:', len(pats), '; of them outside the list:', sum(1 for x in pats if frozenset(x) not in LISTED))
tot = 0.0
three = 0.0
nthree = 0
for pat in pats:
    G = max(1 + (j - 1) * (p - 1) for p, j in pat)
    s = sum(p - 2 for p, j in pat)
    if len(pat) >= 3:
        three += 2.0 ** (-((G - 1) + s) - 1)       # sa's term 2^(-E_min(G) - 1)
        nthree += 1
    if frozenset(pat) in LISTED:
        continue
    g = 1
    ph = 1
    for p, j in pat:
        g *= p
        ph *= p - 1
    if len(pat) == 1:
        w = 2.0 ** (-(G - 1)) * 4.0 ** (-(pat[0][0] - 2))
    else:
        w = 2.0 ** (-(G - 1) - s)
    tot += w * sqrt((log2(1 / w) + 1) * g / ph)
print('sum over the patterns outside the list with N <= 33 of w*sqrt((log2(1/w)+1) g/phi): %.12f   (sbunix.out: between 0.000278169464 and 0.000278169465)' % tot)

# (2) 35 <= N <= 61: the number of patterns without 3 by the product formula, each at 2^-(N-2) sqrt(N) (N/3)^(1/4)
def J(q, g):
    return 1 + (g - 1) // (q - 1)


def Fcount(P, g):
    if g < 1:
        return 0
    v = J(P, g)
    for q in primes(5, P - 1):
        v *= 1 + J(q, g)
    return v


def cnt(N):
    return sum(Fcount(P, N - P + 1) - Fcount(P, N - P) for P in primes(5, N) if N - P + 1 >= 1)


assert sum(cnt(N) for N in range(1, 34)) == len(pats), (sum(cnt(N) for N in range(1, 34)), len(pats))
part2 = 0.0
n2 = 0
for N in range(35, 62, 2):
    c = cnt(N)
    n2 += c
    part2 += c * 2.0 ** (-(N - 2)) * sqrt(N) * (N / 3) ** 0.25
print('patterns without 3 with 35 <= N <= 61 (odd N): %d; their sum: %.12f   (sbunix.out: 768966 patterns, between 0.000002513192 and 0.000002513193)' % (n2, part2))
print('   (patterns with even N between 34 and 62: %d)' % sum(cnt(N) for N in range(34, 63, 2)))

# (3) N >= 63: T/(1 - q)
T = 64 * 0.5783 ** 31 * (63 ** 2 * 21) ** 0.25
q = 0.5783 * (65 / 63) ** 0.75 * (33 / 32)
print('N >= 63: T = %.15g, q = %.10f, T/(1-q) = %.12f   (sbunix.out: between 0.000118212650 and 0.000118212651)' % (T, q, T / (1 - q)))
lam = 0.000278170 + 0.000002514 + 0.000118213
print('the text\'s lambda = %.9f; the three parts as formed here add up to %.12f' % (lam, tot + part2 + T / (1 - q)))

# (4) sa's two terms that are constant in the unit 2^m
print('\nsa\'s term for three primes or more, N <= 33, all patterns present: %d patterns, sum of 2^(-E_min(G)-1) = %.10f  (its table at 200: 0.0000055)' % (nthree, three))


def lc(r):
    return lgamma(r + 1) - 2 * lgamma(r // 2 + 1) - r * log(2.0)


const = three + 0.0000287
for m in (200, 1000, 10000, 40000, 250000):
    print('   m = %7d: (three primes + tail)/c_m = %.6f  (with the rounded 0.0000055: %.6f)' % (m, const / exp(lc(m)), (0.0000055 + 0.0000287) / exp(lc(m))))
# where sa's sum would pass 0.02 "if nothing else moved": the other terms kept at their share of C(200, 100)
c200 = exp(lc(200))
other = 0.01169 - 0.0000342 / c200
m = 200
while other + 0.0000342 / exp(lc(m)) < 0.02:
    m += 200
print('   the other terms of U(200)/c_200 = 0.01169 - %.6f = %.6f; with them fixed the sum passes 0.02 at the multiple of 200: m = %d' % (0.0000342 / c200, other, m))
m = 200
while 0.0000342 / exp(lc(m)) < 0.02 - 0.01169:
    m += 200
print('   (the author\'s loop: the two terms alone above 0.02 - 0.01169: m = %d)' % m)
