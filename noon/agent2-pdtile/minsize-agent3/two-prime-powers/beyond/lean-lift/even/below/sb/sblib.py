# Shared tools of author sb (2 December 2026).  Written here from the definitions; nothing imported from other folders.
from fractions import Fraction
from math import comb, gcd


def c(n):
    """c_n = C(n, floor(n/2)) / 2^n, with c_0 = 1."""
    return Fraction(comb(n, n // 2), 2 ** n)


def prime_factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def ceil_div(a, b):
    return -((-a) // b)


# ---------------------------------------------------------------- weights
# a pattern is a tuple of (prime, rank) pairs, primes >= 5 here
def pat_G(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def pat_P(pat):
    return max(p for p, j in pat)


def pat_g(pat):
    g = 1
    for p, j in pat:
        g *= p
    return g


def pat_phi(pat):
    f = 1
    for p, j in pat:
        f *= p - 1
    return f


def pat_s(pat):
    return sum(p - 2 for p, j in pat)


def omega(pat, k):
    """The weight taken for P(N_d): Lemma E0 (prime powers), E5 (pattern 5), E7 (pattern 7), Lemma C (two primes or more)."""
    if len(pat) == 1:
        p, j = pat[0]
        w = Fraction(1, 2 ** (k - 1) * 4 ** (p - 2))
        if (p, j) == (5, 1):
            w = min(w, Fraction(257, 32768))
        if (p, j) == (7, 1):
            w = min(w, Fraction(4097, 8388608))
        return w
    return Fraction(1, 2 ** (k - 1 + pat_s(pat)))


def omega_base(pat):
    """The base weight of kconst/one section 6 (pattern 5 at 257/32768, pattern 7 at 4^-5), at k = G."""
    G = pat_G(pat)
    if len(pat) == 1:
        p, j = pat[0]
        if (p, j) == (5, 1):
            return Fraction(257, 32768)
        return Fraction(1, 2 ** (G - 1) * 4 ** (p - 2))
    return Fraction(1, 2 ** (G - 1 + pat_s(pat)))


def three_bounds(m, pat, k, N, h=None):
    """The three bounds for (number of signings bad at d and at no proper divisor)/2^m, for a fully live d of pattern pat
    with k cells and N occupied classes modulo d.  h: the size of the largest class if known, else ceil(m/N)."""
    g, phi, s = pat_g(pat), pat_phi(pat), pat_s(pat)
    if h is None:
        h = max(1, ceil_div(m, N))
    r = ceil_div(N * phi, g)                # the total rank is at least this
    b1 = c(h) * omega(pat, k)
    b2 = c(h) * Fraction(1, 2 ** (r - 1))
    E = max(r, k + s)
    A = ceil_div(phi * m, g)
    b3 = Fraction(1, 2 ** (E - 1)) * c(max(1, A - 2 * (E - 1)))
    return b1, b2, b3


def T(m, pat, skip_k1=False):
    """max over k >= G and N in [k-1+P, k*g] of the least of the three bounds; with where it is attained."""
    G, P, g, phi = pat_G(pat), pat_P(pat), pat_g(pat), pat_phi(pat)
    best, where = Fraction(0), None
    k = G
    while True:
        if omega(pat, k) / 2 <= best:       # every larger k is below best: bound 1 with c_h <= 1/2
            break
        if not (skip_k1 and k == 1):
            for N in range(k - 1 + P, k * g + 1):
                r = ceil_div(N * phi, g)
                if Fraction(1, 2 ** r) <= best:     # bound 2 with c_h <= 1/2, decreasing in N
                    break
                v = min(three_bounds(m, pat, k, N))
                if v > best:
                    best, where = v, (k, N)
        k += 1
    return best, where
