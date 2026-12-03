# n1lib.py -- the bounds of result.md (role N) as exact numbers.  Integers and fractions only;
# roots are taken at the very end, of rational numbers, and rounded up.
from fractions import Fraction as F
from math import comb, isqrt

SMAX = 860       # the sums of the small classes of a cell are held exactly up to SMAX (>= 6*1002/7)
MTOP = 1000      # Q_e(M), Q_o(M) are formed exactly for even M <= MTOP
M2 = MTOP + 2    # from M2 on: the uniform bound


def Mb(h):
    return comb(h, h // 2)


def c(h):
    return F(Mb(h), 2 ** h)


def conv(A, B):
    """C[s] = max over s1 + s2 = s of A[s1]*B[s2] (entries 0 = not there)."""
    n = len(A)
    C = [0] * n
    ia = [i for i in range(n) if A[i]]
    ib = [i for i in range(n) if B[i]]
    for i in ia:
        Ai = A[i]
        for j in ib:
            if i + j >= n:
                break
            v = Ai * B[j]
            if v > C[i + j]:
                C[i + j] = v
    return C


def root_up(x, w, digits=15):
    """An upper bound for the w-th root (w = 4 or 6 or 2) of the fraction x, with `digits` decimals."""
    sc = 10 ** digits
    # least integer r with (r/sc)^w >= x
    lo, hi = 0, 1
    while F(hi, sc) ** w < x:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if F(mid, sc) ** w < x:
            lo = mid
        else:
            hi = mid
    return F(hi, sc)


class Prime:
    """The tables for the powers of one prime p (5 or 7): w = p - 1 small classes beside the largest."""

    def __init__(self, p):
        self.p = p
        w = p - 1
        self.w = w
        Ie = [0] * (SMAX + 1)     # even n >= 2: sum over u != 0 of C(n,(n+u)/2)^w   (2^(wn) * S_e(n))
        Io = [0] * (SMAX + 1)     # odd n:       sum over u of C(n,(n+u)/2)^w        (2^(wn) * S_o(n))
        for n in range(1, SMAX + 1):
            tot = sum(comb(n, j) ** w for j in range(n + 1))
            if n % 2 == 0:
                Ie[n] = tot - comb(n, n // 2) ** w
            else:
                Io[n] = tot
        self.Ie, self.Io = Ie, Io
        T2e = conv(Ie, Ie)
        T2o = conv(Io, Io)
        Te, To = T2e, T2o
        for _ in range(w // 2 - 1):
            Te = conv(Te, T2e)
            To = conv(To, T2o)
        self.Te = Te              # Te[s] / 2^(ws) = He(s)^w : w even parts >= 2 with sum s
        self.To = To              # To[s] / 2^(ws) = Ho(s)^w : w odd parts with sum s
        self.Too = conv(To, To)   # Too[S] / 2^(wS) = Hoo(S)^w
        assert min(s for s in range(SMAX + 1) if Te[s]) == 2 * w
        assert min(s for s in range(SMAX + 1) if To[s]) == w
        assert min(s for s in range(SMAX + 1) if self.Too[s]) == 2 * w
        self.Mbw = [Mb(h) ** w for h in range(M2 + 1)]
        # the largest S_e(n), S_o(n)
        self.Se = lambda n: F(Ie[n], 2 ** (w * n))
        self.So = lambda n: F(Io[n], 2 ** (w * n))
        self.Semax = max(self.Se(n) for n in range(2, SMAX + 1, 2))
        self.Somax = max(self.So(n) for n in range(1, SMAX + 1, 2))
        assert self.Semax == self.Se(4) and self.Somax == self.So(1) == F(2, 2 ** w)
        # beyond the table: S(n) <= c_n^(w-2) * c_(2n), which does not increase with n
        assert c(SMAX) ** (w - 2) * c(2 * SMAX) < self.Semax
        assert c(SMAX - 1) ** (w - 2) * c(2 * SMAX - 2) < self.Somax
        for n in range(1, SMAX + 1):          # the inequality S(n) <= c_n^(w-2) c_(2n) itself, on the table
            if n % 2 == 0:
                assert self.Se(n) <= c(n) ** (w - 2) * c(2 * n)
            elif n % 50 == 1:
                assert self.So(n) <= c(n) ** (w - 2) * c(2 * n)
        # NQe[M] = 2^(wM) * Q_e(M)^w,  NQo[M] = 2^(wM) * Q_o(M)^w
        self.NQe = {}
        self.NQo = {}
        self.arge = {}
        self.argo = {}
        for M in range(2 * p - 2, MTOP + 1, 2):
            if M >= 2 * p:
                best, arg = 0, None
                s = 2 * w
                while p * s <= w * M:
                    v = Te[s] * self.Mbw[M - s]
                    if v > best:
                        best, arg = v, s
                    s += 2
                self.NQe[M] = best
                self.arge[M] = arg
            best, arg = 0, None
            S = 2 * w
            while p * S <= w * (M + 2):
                h = max(1, M - S)
                v = self.Too[S] * self.Mbw[h]
                e = w * (M - S - h)
                if e < 0:
                    assert v % (2 ** (-e)) == 0
                    v //= 2 ** (-e)
                if v > best:
                    best, arg = v, S
                S += 2
            self.NQo[M] = best
            self.argo[M] = arg
        # the uniform bounds for M >= M2 (w-th powers)
        self.KeMain = max(F(Te[s] * self.Mbw[M2 - s], self.Mbw[M2]) for s in range(2 * w, SMAX + 1, 2))
        self.KoMain = max(F(self.Too[S] * self.Mbw[M2 - S], self.Mbw[M2]) for S in range(2 * w, SMAX + 1, 2))
        nE = SMAX // w + 1
        while nE % 2 or nE * w <= SMAX:
            nE += 1
        nO = (SMAX // 2) // w + 1
        while nO % 2 == 0 or nO * w <= SMAX // 2:
            nO += 1
        self.nE, self.nO = nE, nO
        self.KeTail = self.Semax ** (w - 1) * c(nE) ** (w - 2) * c(2 * nE) * F(p * (M2 - 1), M2 - p) ** (w // 2)
        self.KoTail = self.Somax ** (2 * w - 1) * c(nO) ** (w - 2) * c(2 * nO) * F(p * (M2 - 1), M2 - 2 * w - p) ** (w // 2)
        self.Ke = max(self.KeMain, self.KeTail)
        self.Ko = max(self.KoMain, self.KoTail)

    # ---- q_e(M)^w, q_o(M)^w for M <= MTOP
    def qe(self, M):
        return F(self.NQe[M], self.Mbw[M])

    def qo(self, M):
        return F(self.NQo[M], self.Mbw[M])

    def prepare(self):
        """suffix maxima: sufE[M] = sup over even M' >= M of q_e(M')^w (with the uniform bound from M2 on)."""
        self.sufE = {M2: self.Ke}
        self.sufO = {M2: self.Ko}
        for M in range(MTOP, 2 * self.p - 4, -2):
            self.sufE[M] = max(self.sufE[M + 2], self.qe(M)) if M in self.NQe else self.sufE[M + 2]
            self.sufO[M] = max(self.sufO[M + 2], self.qo(M))

    def qhat_e(self, M1):
        """sup over even M >= M1 of q_e(M)^w."""
        return self.sufE[min(M1, M2)]

    def qhat(self, M1):
        """sup over even M >= M1 of max(q_e(M), q_o(M))^w."""
        return max(self.sufE[min(M1, M2)], self.sufO[min(M1, M2)])

    def K(self, G, m0):
        """K_p(G; m0)^w: for every even m >= m0 and every power of p with k >= G cells,
        n_d <= K * C(m, m/2).  m0 >= 202."""
        assert m0 >= 202 and m0 % 2 == 0 and m0 <= M2
        w = self.w
        cands = []
        if G == 1:
            cands.append(('k=1', self.qhat_e(m0)))
        if G <= 2:
            cands.append(('k=2', F(m0, 2 * (m0 - 1)) ** w * self.qhat(m0 - 2)))
        cands.append(('k>=3, M>=102', F(52, 103) ** (w * (max(G, 3) - 1)) * self.qhat(102)))
        cands.append(('M<=100', F(5, 9) ** (w * ((m0 - 100) // 2)) * self.qhat(2 * self.p - 2)))
        return max(cands, key=lambda t: t[1]), cands

    def D(self, Gs, m):
        """The bound at this m alone (w-th powers), for each G of Gs: the largest over k >= G of
        2^-(k-1) max(Q_e, Q_o)(M) / c_m, M = m - 2(k-1).  Returns {G: (value^w, (k, kind, s))}."""
        w = self.w
        best = {G: (0, None) for G in Gs}
        k = (m - (2 * self.p - 2)) // 2 + 1
        cur = (0, None)
        while k >= 1:
            M = m - 2 * (k - 1)
            for kind, tab in (('e', self.NQe), ('o', self.NQo)):
                if kind == 'o' and k < 2:
                    continue
                if M in tab:
                    v = tab[M] << (w * (k - 1))
                    if v > cur[0]:
                        cur = (v, (k, kind, (self.arge if kind == 'e' else self.argo)[M]))
            if k in best:
                best[k] = cur
            k -= 1
        return {G: (F(best[G][0], self.Mbw[m]), best[G][1]) for G in Gs}


# ------------------------------------------------------------------ patterns (from the definition)

def primes_from5(n):
    return [p for p in range(5, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]


def patterns(nmax):
    """The patterns without 3 with N(d*) = G + P - 1 <= nmax, as tuples of (prime, rank)."""
    ps = primes_from5(nmax)
    out = []
    for P in ps:
        gmax = nmax - P + 1
        if gmax < 1:
            continue
        small = [q for q in ps if q < P]

        def ranks(q):
            return [j for j in range(1, gmax + 1) if 1 + (j - 1) * (q - 1) <= gmax]

        def rec(i, cur):
            if i == len(small):
                for j in ranks(P):
                    out.append(tuple(cur + [(P, j)]))
                return
            rec(i + 1, cur)
            for j in ranks(small[i]):
                rec(i + 1, cur + [(small[i], j)])

        rec(0, [])
    return out


def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def omega(pat, k):
    """sb's Lemma 2: the weight for k cells."""
    if len(pat) == 1:
        p, j = pat[0]
        v = F(1, 2 ** (k - 1) * 4 ** (p - 2))
        if pat == ((5, 1),):
            v = min(v, F(257, 32768))
        if pat == ((7, 1),):
            v = min(v, F(4097, 8388608))
        return v
    return F(1, 2 ** (k - 1 + sum(p - 2 for p, j in pat)))


# the weights of kpairs/p2's Lemma J (ii) and Lemma J', as sa's salib.py has them (not read by me in P2's text)
H6 = F(4097, 8388608)
H7 = F(16385, 134217728)


def W_J(p, q, k):
    if (p, q) == (5, 7):
        first = H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0))
        second = F(9, 8) * (k - 1) * H7 * F(2) ** (-(k - 2))
        return F(1, 2) * (first + second)
    eps = F(1, 2 ** (p - 2))
    return F(p - 1, 2 ** (p - 2)) * F(1, 4 ** (q - 2)) * F(1, 2 ** (k - 1)) * (
        1 + (eps if k >= 2 else 0) + F(k - 1, 2) * (1 + eps))


def u_listed(pat, M0, withJ=False):
    """sb's Theorem 5 (iii), listed patterns: the SQUARE of u(d*; M0) = the largest over k >= G and
    k - 1 + P <= N <= k g of the least of  sqrt(N) omega,  sqrt(N) 2^(1 - ceil(N phi/g)),  and (if
    phi M0/g - 2(E-1) >= 1)  2^-(E-1) sqrt((M0+1)/(phi M0/g - 2(E-1) + 1/2)),  E = max(ceil(N phi/g), k + s).
    withJ: also sqrt(N) W(k) (two primes, the smaller one 5 or 7 with NSB)."""
    g = 1
    ph = 1
    for p, j in pat:
        g *= p
        ph *= p - 1
    G = G_of(pat)
    P = max(p for p, j in pat)
    s = sum(p - 2 for p, j in pat)
    best, arg = F(0), None
    k = G
    while True:
        wk = omega(pat, k)
        if k > G and k * g * wk * wk <= best:
            break
        wj = W_J(pat[0][0], pat[1][0], k) if withJ else None
        for N in range(k - 1 + P, k * g + 1):
            e = -((-N * ph) // g)
            t = N * wk * wk
            kind = 'weight'
            t2 = F(N, 4 ** (e - 1))
            if t2 < t:
                t, kind = t2, 'rank'
            E = max(e, k + s)
            x = F(ph * M0, g) - 2 * (E - 1)
            if x >= 1:
                t3 = F(1, 4 ** (E - 1)) * (M0 + 1) / (x + F(1, 2))
                if t3 < t:
                    t, kind = t3, 'merged'
            if withJ:
                t4 = N * wj * wj
                if t4 < t:
                    t, kind = t4, 'J'
            if t > best:
                best, arg = t, (k, N, kind)
        k += 1
    return best, arg


LISTED = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)),
          ((11, 1),), ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),),
          ((5, 3), (7, 1)), ((13, 1),), ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]

# sb's three sums for the patterns outside its list (its sbunix.out), rounded up here
LUMP_SB = (F(278170, 10 ** 9), F(2514, 10 ** 9), F(118213, 10 ** 9))
