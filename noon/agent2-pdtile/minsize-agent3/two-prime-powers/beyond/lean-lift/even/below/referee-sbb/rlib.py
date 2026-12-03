# Referee's own library: the bounds of Lemmas 2, 3, 4 and the numbers of Theorem 5 of the text sb,
# written from the words of the text (result.as-returned.md), in exact fractions.
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache


@lru_cache(maxsize=None)
def c(r):
    if r == 0:
        return Fr(1)
    return Fr(comb(r, r // 2), 2 ** r)


def ceildiv(a, b):
    return -((-a) // b)


# a pattern is a tuple of (prime, rank)
LIST18 = [
    ((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)),
    ((11, 1),), ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),),
    ((5, 3), (7, 1)), ((13, 1),), ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2)),
]
assert len(LIST18) == 18 and len(set(LIST18)) == 18


def Gof(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def Pof(pat):
    return max(p for p, j in pat)


def sof(pat):
    return sum(p - 2 for p, j in pat)


def gof(pat):
    g = 1
    for p, j in pat:
        g *= p
    return g


def phiof(pat):
    f = 1
    for p, j in pat:
        f *= p - 1
    return f


def Nof(pat):
    return Gof(pat) + Pof(pat) - 1


def omega(pat, k, e7=True):
    """the weight of Lemma 2"""
    if len(pat) == 1:
        p, j = pat[0]
        w = Fr(1, 2 ** (k - 1)) * Fr(1, 4 ** (p - 2))
        if pat == ((5, 1),):
            w = min(w, Fr(257, 32768))
        if pat == ((7, 1),) and e7:
            w = min(w, Fr(4097, 8388608))
        return w
    return Fr(1, 2 ** (k - 1)) * Fr(1, 2 ** sof(pat))


def half_pow(e):
    """2^(-e) for any integer e"""
    return Fr(1, 2 ** e) if e >= 0 else Fr(2 ** (-e))


def three(m, pat, k, N, hsize=None):
    """the three numbers of t(m; d*, k, N): Lemma 2 with c_(ceil(m/N)), Lemma 3 (c), Lemma 3 (d).
    hsize: the true h_d in the place of ceil(m/N) (for the counts)."""
    g, f, s = gof(pat), phiof(pat), sof(pat)
    h = ceildiv(m, N) if hsize is None else hsize
    cls = ceildiv(N * f, g)
    b1 = c(h) * omega(pat, k)
    b2 = c(h) * half_pow(cls - 1)
    E = max(cls, k + s)
    A = ceildiv(f * m, g)
    b3 = half_pow(E - 1) * c(max(1, A - 2 * (E - 1)))
    return b1, b2, b3


NSTOP = True


def Tmax(m, pat, kmin=None, konly=None, e7=True):
    """max over k >= G and k-1+P <= N <= k g of the least of the three; returns (value, (k, N)).
    The N loop stops at max(m, k-1+P): for N >= m the first number is constant and the two others do not increase.
    The k loop stops when omega(d*, k)/2 is below the largest found (every later value is at most that)."""
    G, P, g = Gof(pat), Pof(pat), gof(pat)
    best, arg = Fr(-1), None
    k = G if kmin is None else max(G, kmin)
    if konly is not None:
        assert konly >= G
        k = konly
    while True:
        if konly is None and best >= 0 and omega(pat, k, e7) / 2 < best:
            break
        lo = k - 1 + P
        hi = min(k * g, max(m, lo))
        for N in range(lo, hi + 1):
            if NSTOP and best >= 0 and half_pow(ceildiv(N * phiof(pat), g)) < best:
                break   # every later N has t <= c_h 2^(1-cls) <= 2^(-cls) < best (cls does not decrease with N)
            b1, b2, b3 = three(m, pat, k, N)
            if not e7 and pat == ((7, 1),):
                b1 = c(ceildiv(m, N)) * omega(pat, k, False)
            t = min(b1, b2, b3)
            if t > best:
                best, arg = t, (k, N)
        if konly is not None:
            break
        k += 1
    return best, arg


# ---------- Lemma 4 ----------

def parts(total, nparts, smallest=1, step=1, largest=None):
    """non-increasing lists of nparts integers >= smallest, all congruent to smallest modulo step, with the given sum"""
    if nparts == 0:
        if total == 0:
            yield ()
        return
    top = total - smallest * (nparts - 1)
    if largest is not None:
        top = min(top, largest)
    x = top
    # bring x to the right residue
    while x >= smallest and (x - smallest) % step != 0:
        x -= 1
    while x >= smallest and x * nparts >= total:
        for rest in parts(total - x, nparts - 1, smallest, step, x):
            yield (x,) + rest
        x -= step


def prodsum(sizes, zero_too):
    """sum over w (w != 0 unless zero_too) of the product over the sizes of C(n, (n+w)/2); 0 unless one parity"""
    par = sizes[0] % 2
    if any(n % 2 != par for n in sizes):
        return 0
    lo = min(sizes)
    tot = 0
    for w in range(-lo, lo + 1):
        if (w - par) % 2 != 0:
            continue
        if w == 0 and not zero_too:
            continue
        pr = 1
        for n in sizes:
            pr *= comb(n, (n + w) // 2)
        tot += pr
    return tot


@lru_cache(maxsize=None)
def F5(m):
    """(value, list): the largest sum over w != 0 of the product of five binomial coefficients, five even sizes >= 2"""
    best, arg = -1, None
    for sizes in parts(m, 5, 2, 2):
        v = prodsum(sizes, False)
        if v > best:
            best, arg = v, sizes
    return best, arg


@lru_cache(maxsize=None)
def Ghat(z):
    """max of c_h * sum_{w != 0} prod_{y=1..4} P_{n_y}(w) over even h >= n_1 >= ... >= n_4 >= 2, sum z"""
    best, arg = Fr(-1), None
    for sizes in parts(z, 5, 2, 2):
        h, rest = sizes[0], sizes[1:]
        v = c(h) * Fr(prodsum(rest, False), 2 ** sum(rest))
        if v > best:
            best, arg = v, sizes
    return best, arg


def PhiA(m, k):
    return Fr(1, 2 ** (k + 5)) * c(max(1, ceildiv(4 * m, 5) - 2 * (k + 5)))


def PhiC(m, k):
    return c(ceildiv(m, 5 * k)) * (k - 1) * half_pow(k - 2) * Fr(257, 131072)


def C0(m, k):
    best = Fr(0)
    for z in range(10, m - 2 * (k - 1) + 1, 2):
        v = Ghat(z)[0] * half_pow(k - 2) * c(max(1, ceildiv(4 * (m - z), 5) - 2 * (k - 2)))
        if v > best:
            best = v
    return best


def L4b(m, k):
    return max(PhiA(m, k), C0(m, k) + PhiC(m, k))


@lru_cache(maxsize=None)
def cell_front(a):
    """for a full cell of a elements (five classes >= 1): the Pareto-largest pairs (B, D) of integers,
    B = prod C(n, n/2) (0 unless all even), D = A - B, A = sum over u of prod C(n, (n+u)/2); in the unit 2^(-a)"""
    pts = {}
    for sizes in parts(a, 5, 1, 1):
        par = sizes[0] % 2
        if any(n % 2 != par for n in sizes):
            continue
        A = prodsum(sizes, True)
        B = 1
        if par == 0:
            for n in sizes:
                B *= comb(n, n // 2)
        else:
            B = 0
        key = (B, A - B)
        if key not in pts:
            pts[key] = sizes
    items = sorted(pts.items(), key=lambda kv: (-kv[0][0], -kv[0][1]))
    front, bestD = [], -1
    for (B, D), sizes in items:
        if D > bestD:
            front.append((B, D, sizes))
            bestD = D
    return front


@lru_cache(maxsize=None)
def notfull_best(b):
    """largest B = prod C(n, n/2) over lists of 1 to 4 classes >= 1 with b elements (0 unless all even); unit 2^(-b)"""
    best, arg = 0, None
    if b % 2 == 1:
        return 0, None
    for q in range(1, 5):
        for sizes in parts(b, q, 2, 2):
            B = 1
            for n in sizes:
                B *= comb(n, n // 2)
            if B > best:
                best, arg = B, sizes
    return best, arg


@lru_cache(maxsize=None)
def F2(m):
    """exact: the largest A1 A2 - B1 B2 over the lists of class sizes of two cells, m elements together,
    1 to 5 classes each, five in at least one.  Returns (Fraction, the two lists)."""
    best, arg = -1, None
    for a in range(5, m):
        b = m - a
        fa = cell_front(a)
        # the other cell not full
        Bn, sz = notfull_best(b)
        if Bn > 0:
            for (B, D, sizes) in fa:
                v = D * Bn
                if v > best:
                    best, arg = v, (sizes, sz)
        # both full
        if b >= 5 and a <= b:
            fb = cell_front(b)
            for (B1, D1, s1) in fa:
                for (B2, D2, s2) in fb:
                    v = B1 * D2 + D1 * B2 + D1 * D2
                    if v > best:
                        best, arg = v, (s1, s2)
    return Fr(best, 2 ** m), arg


def five_star(m):
    """the term of the pattern 5 in tau*: (value, where)"""
    pat = ((5, 1),)
    f5, sizes = F5(m)
    best, arg = Fr(f5, 2 ** m), (1, 'F5', sizes)
    k = 2
    while True:
        if omega(pat, k) / 2 < best:
            break
        tN, a = Tmax(m, pat, konly=k)
        cand = [(tN, 'general'), (L4b(m, k), '4b')]
        if k == 2:
            cand.append((F2(m)[0], 'F2'))
        v, which = min(cand)
        if v > best:
            best, arg = v, (k, which, a)
        k += 1
    return best, arg


def base_weight(pat, seven_e7=False):
    return omega(pat, Gof(pat), e7=seven_e7)


RHO = (Fr(14671, 10 ** 6) - sum(base_weight(p) for p in LIST18)) / 2


def tau(m):
    terms = [(pat,) + Tmax(m, pat) for pat in LIST18]
    return sum(t[1] for t in terms) + RHO, terms


def tau_star(m, terms=None):
    if terms is None:
        terms = tau(m)[1]
    five = five_star(m)
    tot = sum(t[1] for t in terms if t[0] != ((5, 1),)) + five[0] + RHO
    return tot, five
