# The referee's own core: the patterns prime to 3, from the words of R's part 1 and Statement 3.
# A pattern: a nonempty set of primes >= 5 with a rank j_p >= 1 each.  q the largest prime,
# s = max (j_p - 1)(p - 1), kappa = s + q - 1, kappa+ = kappa (one prime) or kappa + 1 (two or more),
# need = q + 2 s, and q + 1 if two or more primes and s = 0.
from fractions import Fraction
from math import comb


def primes_from5(n):
    sv = bytearray([1]) * (n + 1)
    out = []
    for i in range(2, n + 1):
        if sv[i]:
            if i >= 5:
                out.append(i)
            for j in range(i * i, n + 1, i):
                sv[j] = 0
    return out


def values(pattern):
    """pattern: list of (p, j).  Returns s, kappa, kappa+, need, by the definitions."""
    q = max(p for p, j in pattern)
    s = max((j - 1) * (p - 1) for p, j in pattern)
    kap = s + q - 1
    multi = len(pattern) >= 2
    kplus = kap + 1 if multi else kap
    need = q + 2 * s
    if multi and s == 0:
        need = q + 1
    return s, kap, kplus, need


def M(r):
    return comb(r, r // 2)


def cstar(i):
    return Fraction(M(i), 2 ** i) if i >= 1 else Fraction(1, 2)


def T3(k, m):
    return Fraction(1, 2 ** (k - 1)) * cstar(m - 2 * k + 2)


def tally_dp(primes, smax_of):
    """Counts by (q, s, one prime / more) without listing: D[a] = the number of sets (the empty one
    included) of ranked primes below q whose largest (j-1)(p-1) is exactly a (0 for the empty set).
    Yields (q, s, one, multi): the numbers of patterns with largest prime q and s(e) = s exactly,
    with one prime and with two or more.  smax_of(q): the largest s wanted for q (must not rise with q)."""
    if not primes:
        return
    S = smax_of(primes[0])
    D = [0] * (S + 1)
    D[0] = 1
    for q in primes:
        smax = smax_of(q)
        if smax < 0:
            break
        assert smax <= S
        S = smax
        cum = 0
        newD = [0] * (S + 1)
        for s in range(0, S + 1):
            nq = s // (q - 1) + 1          # ranks of q with (j-1)(q-1) <= s
            hit = (s % (q - 1) == 0)       # a rank of q with (j-1)(q-1) = s
            cnt = D[s] * nq + (cum if hit else 0)
            one = 1 if hit else 0          # the empty set of smaller primes with that rank
            yield q, s, one, cnt - one
            newD[s] = D[s] * (nq + 1) + (cum if hit else 0)
            cum += D[s]
        D = newD


def keys_of(q, s, multi):
    """(kappa+, need) of a pattern with largest prime q, s(e) = s, one prime (multi False) or more."""
    if not multi:
        return s + q - 1, q + 2 * s
    return s + q, (q + 2 * s if s >= 1 else q + 1)
