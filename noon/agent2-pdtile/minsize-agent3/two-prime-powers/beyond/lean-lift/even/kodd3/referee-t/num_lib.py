# Referee's own library for the NUMBERS of the text under review (kodd3/t/result.md).
# Written from the text's definitions and Road C's Statement C1; exact integers and fractions only.
from fractions import Fraction as Fr
from itertools import combinations, product


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def odd_primes_upto(n):
    return [p for p in primes_upto(n) if p >= 3]


def f(p):
    return Fr(1, 2 ** (p - 2))


def XY(Q):
    X = Fr(1)
    Y = Fr(1)
    for p in Q:
        X *= 1 + f(p)
        Y *= 1 - f(p)
    return X, Y


def NC_prod(Q):
    X, Y = XY(Q)
    return (3 * X - Y) / 4


def NC_sets(Q):
    """1/2 + sum over odd-sized T of prod f + (1/2) sum over nonempty even-sized T of prod f, by listing T."""
    Q = list(Q)
    tot = Fr(1, 2)
    for k in range(1, len(Q) + 1):
        for T in combinations(Q, k):
            w = Fr(1)
            for p in T:
                w *= f(p)
            tot += w if k % 2 else w / 2
    return tot


def SQ_sets(Q):
    """Road C's U(Q) = 1/2 + prod(1+f) - 1 - (1/2) sum over pairs of f_p f_q."""
    Q = list(Q)
    X, _ = XY(Q)
    pairs = sum((f(p) * f(q) for p, q in combinations(Q, 2)), Fr(0))
    return Fr(1, 2) + X - 1 - pairs / 2


def K_formula(Q):
    """C1 (a): K_Q = (1/2) sum over nonempty F of P_Q(F) sigma(F); sigma(F) = number of different subset sums of F
    (all subsets, the empty one included).  Integers over the common denominator 2^(sum (p-2))."""
    Q = sorted(Q)
    E = sum(p - 2 for p in Q)
    w = [2 ** (p - 2) - 1 for p in Q]
    n = len(Q)
    total = 0
    stack = [(0, 1, 1, False)]
    while stack:
        i, mask, weight, nonempty = stack.pop()
        if i == n:
            if nonempty:
                total += weight * mask.bit_count()
            continue
        p = Q[i]
        stack.append((i + 1, mask, weight * w[i], nonempty))
        stack.append((i + 1, mask | (mask << p), weight, True))
    return Fr(total, 2 * 2 ** E)


def K_listing(Q):
    """From the description of the family, without sigma: flat set F with probability prod_{F} f prod_{not F}(1-f),
    signs e uniform; values v_1 + sum_{p in T} e_p p, T subset of F; count the DIFFERENT sums over the T of odd size
    (v_1 = r mod 2 and every p is odd, so these are the values of the other parity)."""
    Q = sorted(Q)
    tot = Fr(0)
    for k in range(0, len(Q) + 1):
        for F in combinations(Q, k):
            PF = Fr(1)
            for p in Q:
                PF *= f(p) if p in F else 1 - f(p)
            cnt = 0
            for e in product((1, -1), repeat=k):
                sums = set()
                for j in range(1, k + 1, 2):
                    for idx in combinations(range(k), j):
                        sums.add(sum(e[i] * F[i] for i in idx))
                cnt += len(sums)
            tot += PF * Fr(cnt, 2 ** k)
    return tot


def sigma(F):
    mask = 1
    for p in F:
        mask |= mask << p
    return mask.bit_count()


def dec(x, digits=30):
    """floor of a nonnegative fraction to `digits` decimals, as a string (exact)."""
    neg = x < 0
    if neg:
        x = -x
    n = (x.numerator * 10 ** digits) // x.denominator
    s = str(n).rjust(digits + 1, '0')
    return ('-' if neg else '') + s[:-digits] + '.' + s[-digits:]


def sci(x, digits=10):
    """scientific notation of a fraction, truncated toward zero (exact truncation)."""
    if x == 0:
        return '0'
    neg = x < 0
    if neg:
        x = -x
    e = 0
    while x >= 10:
        x /= 10
        e += 1
    while x < 1:
        x *= 10
        e -= 1
    n = (x.numerator * 10 ** digits) // x.denominator
    s = str(n)
    return ('-' if neg else '') + s[0] + '.' + s[1:] + 'e%+d' % e
