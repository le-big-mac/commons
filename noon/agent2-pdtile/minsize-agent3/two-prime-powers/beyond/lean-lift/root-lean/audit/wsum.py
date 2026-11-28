# sum_weight_le: the sum over odd t > 1 of (mu t + 5) / 2^(mu t + 1), exact fractions, with a rigorous tail.
# usage: wsum.py U
import sys, math
from fractions import Fraction
from core import mu, factorization

U = int(sys.argv[1]) if len(sys.argv) > 1 else 400


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\0\0"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def a(u):
    """the number of odd t >= 1 with mu t <= 2u: t = prod p^v over odd primes p, (p-1) v <= 2u for each p"""
    r = 1
    for p in primes_upto(2 * u + 1):
        if p > 2:
            r *= 1 + (2 * u) // (p - 1)
    return r


# 1. the count a(u) against a literal list: every odd t up to a bound, mu computed from the factorization.
#    An odd t with mu t <= 2u is at most prod p^(2u/(p-1)); for u <= 3 these are below 3^6*5^1*7 = 25515, so the list is complete.
LIM = 3 ** 6 * 5 * 7 + 1
cntlit = {}
for t in range(1, LIM + 1, 2):
    m_ = mu(t)
    assert m_ % 2 == 0
    cntlit[m_] = cntlit.get(m_, 0) + 1
for u in range(0, 4):
    lit = sum(v for k, v in cntlit.items() if k <= 2 * u)
    big = 1
    for p in primes_upto(2 * u + 1):
        if p > 2:
            big *= p ** ((2 * u) // (p - 1))
    assert big <= LIM
    print("u", u, "a(u) by the product:", a(u), " by the list of all odd t <=", LIM, ":", lit, "(largest such t:", big, ")")
    assert lit == a(u)
# a second literal check, by generating the t themselves for u <= 6 and computing mu of each
def gen(u):
    ts = [1]
    for p in primes_upto(2 * u + 1):
        if p > 2:
            ts = [t * p ** v for t in ts for v in range(0, (2 * u) // (p - 1) + 1)]
    return ts
for u in range(0, 7):
    ts = gen(u)
    assert len(set(ts)) == len(ts) == a(u) and all(mu(t) <= 2 * u and t % 2 == 1 for t in ts)
    # and nothing is missed: an odd t with mu t <= 2u has only primes <= 2u+1 with v <= 2u/(p-1) (definition of mu)
print("a(1..12) =", [a(u) for u in range(1, 13)])


def w(u):
    return Fraction(2 * u + 5, 2 * 4 ** u)


# 2. exact partial sums S(U) = sum over all odd t > 1 with mu t <= 2U
S = Fraction(0)
S_sharp = 0.0   # with the weight 2*sqrt(mu+1)/2^mu that the one-divisor bound gives before the tangent step
S_plain = Fraction(0)  # sum of (1/2)^mu, for comparison with the unweighted sum of SignSum
prev = a(0)
marks = {}
au = {}
for u in range(1, U + 1):
    cur = a(u)
    au[u] = cur
    layer = cur - prev
    S += layer * w(u)
    S_plain += Fraction(layer, 4 ** u)
    S_sharp += layer * 2 * math.sqrt(2 * u + 1) / 4.0 ** u if u < 500 else 0.0
    prev = cur
    if u in (1, 2, 3, 5, 10, 19, 20, 30, 50, 100, 200, U):
        marks[u] = S
print("partial sums over ALL odd t > 1 with mu t <= 2U (exact, shown to 15 places):")
for u, v in marks.items():
    print("  U =", u, " S =", f"{float(v):.15f}", " number of t:", au[u] - 1 if u in au else None)
print("  S(1), S(2), S(3), S(5), S(19) as fractions:", marks.get(1), marks.get(2), marks.get(3), marks.get(5), marks.get(19))

# 3. a rigorous tail, proved here and not taken from the Lean file:
#    a(u) <= (1+u) * (1+u/2) * 16^floor(u/3).
#    Proof.  The odd primes <= 2u+1 are 3 and odd numbers q = 2j+1 not divisible by 3, i.e. j = 1 or j <= u, j = 0 or 2 mod 3.
#    Each factor 1 + floor(2u/(q-1)) = 1 + floor(u/j) <= 1 + u/j, and all factors are >= 1, so
#    a(u) <= (1+u) * prod_{j = 3i <= u} (1 + u/j) * prod_{j = 3i+2 <= u, i >= 0} (1 + u/j).
#    In the last product j = 2 gives 1 + u/2 and j = 3i+2 (i >= 1) gives at most 1 + u/(3i).  With v = floor(u/3), u <= 3v+2:
#    prod_{i=1}^{v} (1 + u/(3i)) <= prod_{i=1}^{v} (i + v + 1)/i = C(2v+1, v) <= 4^v.  Hence the claim.
#    It is also checked here for every u <= U.
for u in range(1, U + 1):
    assert au[u] * 2 <= (1 + u) * (2 + u) * 16 ** (u // 3), u
#    Tail: sum_{u > U} (a(u) - a(u-1)) w(u) <= sum_{u > U} a(u) w(u) <= sum_{u>U} g(u),
#    g(u) = (1+u)(1+u/2)(2u+5)/2 * 16^floor(u/3) / 4^u.   For u >= U >= 60: g(u+3)/g(u) <= (16/64) * (1+3/U)^3 < 0.29,
#    so sum_{u > U} g(u) <= (g(U+1) + g(U+2) + g(U+3)) / (1 - 0.29).
def g(u):
    return Fraction((1 + u) * (2 + u) * (2 * u + 5), 4) * Fraction(16 ** (u // 3), 4 ** u)
assert U >= 60 and Fraction(1, 4) * Fraction(U + 3, U) ** 3 < Fraction(29, 100)
tail = (g(U + 1) + g(U + 2) + g(U + 3)) / (1 - Fraction(29, 100))
print("rigorous tail bound beyond U =", U, ":", f"{float(tail):.3e}")
print("so the supremum (the sum over all odd t > 1) lies in [", f"{float(S):.15f}", ",", f"{float(S + tail):.15f}", "]")
print("is 5 a bound:", S + tail <= 5, "; room:", float(5 - S - tail))
# with smaller U, by the same tail (needs U >= 60); and how early the truth is known
for U0 in (60, 100):
    if U0 <= U:
        t0 = (g(U0 + 1) + g(U0 + 2) + g(U0 + 3)) / (1 - Fraction(29, 100))
        print("  U0 =", U0, ": S(U0) + tail =", f"{float(marks.get(U0, sum((au[u] - (au[u-1] if u > 1 else 1)) * w(u) for u in range(1, U0 + 1))) + t0):.12f}")
print("for comparison (floating point): the sum of the sharper weight 2*sqrt(mu+1)/2^mu over all odd t > 1 is about", round(S_sharp, 6))
print("for comparison (exact partial sum, U =", U, "): the unweighted sum of (1/2)^mu over odd t > 1 is", f"{float(S_plain):.12f}")
# the brief's numbers
Ww = lambda U0: sum(Fraction(au[u] - (au[u - 1] if u > 1 else 1)) * w(u) for u in range(1, U0 + 1))
print("brief 4's values: Ww 1 =", Ww(1), " Ww 2 =", Ww(2), " Ww 3 =", Ww(3), " Ww 5 =", Ww(5), " Ww 19 =", Ww(19), "=", float(Ww(19)))
F = lambda u: (Fraction(5 * u, 2) + 15) * Fraction(5, 7) ** u
print("brief 4's F 19 =", float(F(19)), " Ww 19 + F 19 =", float(Ww(19) + F(19)))
print("identity F(u-1) - F(u) = (2u+5)/2*(5/7)^u for 1 <= u <= 300:", all(F(u - 1) - F(u) == Fraction(2 * u + 5, 2) * Fraction(5, 7) ** u for u in range(1, 301)))
print("a(u)/4^u <= (5/7)^u for 0 <= u <=", U, ":", all(Fraction(au.get(u, 1), 4 ** u) <= Fraction(5, 7) ** u for u in range(0, U + 1)))
print("w non-increasing:", all(w(u + 1) <= w(u) for u in range(0, 300)), "; weight at mu = 0 (t = 1, excluded):", Fraction(5, 2))
# what the weight is for the first t
for t in (3, 5, 7, 9, 15, 21, 27, 45, 105):
    print("  t", t, "mu", mu(t), "weight", Fraction(mu(t) + 5, 2 ** (mu(t) + 1)))
