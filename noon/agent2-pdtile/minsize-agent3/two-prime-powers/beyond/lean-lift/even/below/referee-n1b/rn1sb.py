# Referee n1b: sb's terms formed again from the words of sb's final text (Lemma 2, Lemma 3, Theorem 5 (iii) and its proof),
# and the weights W(k) as sa's salib.py has them (lines of W_alpha, W_alpha57).  Exact fractions; roots rounded up.
from fractions import Fraction as F
from math import ceil
import rn1lib as L

LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
POWERS = [((5, 1),), ((5, 2),), ((5, 3),), ((5, 4),), ((7, 1),), ((7, 2),)]
ATT = {((5, 1),): [((5, 1), (7, 1)), ((5, 1), (11, 1)), ((5, 1), (7, 2)), ((5, 1), (13, 1))],
       ((5, 2),): [((5, 2), (7, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))],
       ((5, 3),): [((5, 3), (7, 1))],
       ((7, 1),): [((7, 1), (11, 1))],
       ((5, 4),): [], ((7, 2),): []}


def name(pat):
    return "{" + ",".join(str(p ** j) for p, j in pat) + "}"


def data(pat):
    g = 1
    phi = 1
    s = 0
    G = 1
    for p, j in pat:
        g *= p
        phi *= p - 1
        s += p - 2
        G = max(G, 1 + (j - 1) * (p - 1))
    P = max(p for p, j in pat)
    return g, phi, s, G, P


def omega(pat, k):
    g, phi, s, G, P = data(pat)
    if len(pat) == 1:
        p, j = pat[0]
        v = F(1, 2 ** (k - 1)) * F(1, 4 ** (p - 2))
        if pat == ((5, 1),):
            v = min(v, F(257, 32768))
        if pat == ((7, 1),):
            v = min(v, F(4097, 8388608))
        return v
    return F(1, 2 ** (k - 1)) * F(1, 2 ** s)


def W_alpha(p, q, k):
    eps = F(1, 2 ** (p - 2))
    return F(p - 1, 2 ** (p - 2)) * F(1, 4 ** (q - 2)) * F(1, 2 ** (k - 1)) * (
        1 + (eps if k >= 2 else 0) + F(k - 1, 2) * (1 + eps))


H6 = F(4097, 8388608)
H7 = F(16385, 134217728)


def W_alpha57(k):
    first = H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0))
    second = F(9, 8) * (k - 1) * H7 * F(2) ** (-(k - 2))
    return F(1, 2) * (first + second)


def W(pat, k):
    (p, _), (q, _) = sorted(pat)[:2]
    assert len(pat) == 2 and p < q
    if (p, q) == (5, 7):
        return W_alpha57(k)
    return W_alpha(p, q, k)


def u_sq(pat, M0, withW=False):
    """square of u(d*; M0): the largest over (k, N) of the least of the three (four with W) numbers; returns (value, k, N, which)"""
    g, phi, s, G, P = data(pat)
    best = (F(0), None, None, None)
    k = G
    while True:
        om = omega(pat, k)
        # every N <= k g: first number <= sqrt(k g) om, which falls with k (k >= 1); stop when below the best
        if k * g * om * om < best[0] and k > G:
            break
        wk = W(pat, k) if withW else None
        for N in range(k - 1 + P, k * g + 1):
            ex = -((-N * phi) // g)  # ceil(N phi / g)
            a = N * om * om
            b = N * F(1, 4 ** (ex - 1)) if ex >= 1 else N * F(4 ** (1 - ex))
            cand = [(a, "I"), (b, "II")]
            E = max(ex, k + s)
            den = F(phi * M0, g) - 2 * (E - 1)
            if den >= 1:
                c = F(1, 4 ** (E - 1)) * F(M0 + 1) / (den + F(1, 2))
                cand.append((c, "III"))
            if withW:
                cand.append((N * wk * wk, "W"))
            v, wh = min(cand)
            if v > best[0]:
                best = (v, k, N, wh)
        k += 1
    return best


def patterns_upto(Nmax):
    """all patterns without 3 with N(d*) = G + P - 1 <= Nmax, as tuples of (p, j)"""
    primes = [q for q in range(5, Nmax + 1) if all(q % r for r in range(2, int(q ** 0.5) + 1))]
    out = []

    def rec(i, cur):
        if i == len(primes):
            if cur:
                g, phi, s, G, P = data(tuple(cur))
                if G + P - 1 <= Nmax:
                    out.append(tuple(cur))
            return
        rec(i + 1, cur)
        p = primes[i]
        j = 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= Nmax:
            cur.append((p, j))
            # prune: G + P - 1 with what is there
            g, phi, s, G, P = data(tuple(cur))
            if G + P - 1 <= Nmax:
                rec(i + 1, cur)
            cur.pop()
            j += 1

    rec(0, [])
    return out


def cnt_formula(N):
    """number of patterns without 3 with N(d*) = N by the product formula with the prime 3 left out"""
    primes = [q for q in range(5, N + 1) if all(q % r for r in range(2, int(q ** 0.5) + 1))]

    def J(P, g):
        return 1 + (g - 1) // (P - 1) if g >= 1 else 0

    def Fn(P, g):
        if g < 1:
            return 0
        v = J(P, g)
        for q in primes:
            if q < P:
                v *= 1 + J(q, g)
        return v

    tot = 0
    for P in primes:
        g = N - P + 1
        if g >= 1:
            tot += Fn(P, g) - Fn(P, g - 1)
    return tot


def other_sums(D=30):
    """the three sums for the patterns outside the list, each as an integer r with r/10^D an upper bound"""
    pats = patterns_upto(33)
    inlist = set(LIST)
    n_all = len(pats)
    outside = [x for x in pats if x not in inlist]
    s1 = 0
    for pat in outside:
        g, phi, s, G, P = data(pat)
        w = omega(pat, G)
        assert w.numerator == 1
        lg = w.denominator.bit_length() - 1
        assert 2 ** lg == w.denominator
        s1 += L.root_up(w * w * (lg + 1) * F(g, phi), 2, D)
    s2 = 0
    npat = 0
    for N in range(35, 62, 2):
        c = cnt_formula(N)
        npat += c
        s2 += L.root_up(F(c) ** 4 * F(1, 2 ** (4 * (N - 2))) * N * N * F(N, 3), 4, D)
    # N >= 63: T/(1-q), T = 64 * 0.5783^31 * (63^2*21)^(1/4), q = 0.5783 * (65/63)^(3/4) * (33/32)
    x = F(5783, 10000)
    r1 = F(L.root_up(F(63 * 63 * 21), 4, D), 10 ** D)
    r2 = F(L.root_up(F(65, 63) ** 3, 4, D), 10 ** D)
    T = 64 * x ** 31 * r1
    q = x * r2 * F(33, 32)
    v = T / (1 - q)
    s3 = -((-v.numerator * 10 ** D) // v.denominator)
    return n_all, len(outside), s1, npat, s2, s3, T, q
