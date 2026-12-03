# salib.py -- the bounds of result.md as exact numbers (integers and fractions only).
# Everything here is an UPPER bound that the text proves; nothing is a count of signings.
from fractions import Fraction as F
from math import comb

MMAX = 200


def M(h):
    return comb(h, h // 2)


def c(h):
    """c_h = C(h, floor(h/2)) / 2^h, h >= 1."""
    assert h >= 1
    return F(M(h), 2 ** h)


def bino(n, u):
    """2^n * P_n(u): the number of signings of n signs with sum u."""
    if (n + u) % 2 or abs(u) > n:
        return 0
    return comb(n, (n + u) // 2)


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


# ---------------------------------------------------------------- one cell of a prime power

def cell_tables(p, rmax):
    """For a cell of R elements at a level of p (its p subclasses hold n_0..n_(p-1) elements):
    Xint[R] >= 2^R * P(the p subclass sums are equal to one u != 0)   (cell p-full)
    Aint[R] >= 2^R * P(the cell is flat)                              (any cell of R elements)
    Xint[R] = sum over u != 0 of the largest product of bino(n_y, u) over the compositions of R
    into p positive parts (a sum of maxima, so at least the maximum of the sum)."""
    Xint = [0] * (rmax + 1)
    Full = [0] * (rmax + 1)          # the same with u = 0 included
    for u in range(0, rmax // p + 1):
        # best[j][s]: largest product of bino(n, u) over j parts n >= max(u,1) with sum s
        prev = [bino(s, u) if s >= 1 else 0 for s in range(rmax + 1)]
        for j in range(2, p + 1):
            cur = [0] * (rmax + 1)
            for s in range(j, rmax + 1):
                b = 0
                n0 = u if u >= 1 else 2
                for n in range(n0, s - (j - 1) + 1, 2):
                    x = bino(n, u)
                    if x and prev[s - n]:
                        y = x * prev[s - n]
                        if y > b:
                            b = y
                cur[s] = b
            prev = cur
        for s in range(rmax + 1):
            if u == 0:
                Full[s] += prev[s]
            else:
                Xint[s] += 2 * prev[s]
                Full[s] += 2 * prev[s]
    Aint = [0] * (rmax + 1)
    for R in range(rmax + 1):
        nonfull = M(R) if (R >= 2 and R % 2 == 0) else 0
        Aint[R] = max(nonfull, Full[R])
    return Xint, Aint


def x_exact(p, R):
    """The largest of sum_{u != 0} prod_y bino(n_y, u) over the compositions of R into p positive
    parts (all of one parity, else the sum is 0); returns (value, a list where it is taken)."""
    best = (0, None)
    start = 2 if R % 2 == 0 else 1
    if R % 2 == 0 and p % 2 == 1:
        pars = [2]
    elif R % 2 == 1 and p % 2 == 1:
        pars = [1]
    else:
        pars = [1, 2]

    def rec(parts, left, k, lo):
        nonlocal best
        if k == 1:
            if left >= lo:
                ps = parts + [left]
                tot = 0
                for u in range(2 - ps[0] % 2, ps[0] + 1, 2):
                    t = 1
                    for n in ps:
                        t *= bino(n, u)
                    tot += 2 * t
                if tot > best[0]:
                    best = (tot, tuple(ps))
            return
        n = lo
        while n * k <= left:
            rec(parts + [n], left - n, k - 1, n)
            n += 2

    for lo in pars:
        if (R - p * lo) % 2 == 0 and R >= p * lo:
            rec([], R, p, lo)
    return best


def direct_tables(Xint, Aint, mmax, kmax):
    """D[k][n] >= 2^n * P(all k cells flat, not all values 0) for every way of putting n elements
    (n even) into k cells (text, Lemma S2).  A cell with an odd number of elements is flat only if
    it is p-full with odd subclasses, and then never with value 0.
    Two cases: no odd cell: sum over the cells i of x_i * prod_{c != i} a_c  (table V);
               some odd cell (then at least two, n being even): prod a_c    (table Po, state 2)."""
    Pe = [[0] * (mmax + 1) for _ in range(kmax + 1)]      # even cells only: largest prod a
    V = [[0] * (mmax + 1) for _ in range(kmax + 1)]       # even cells only
    Po = [[[0] * (mmax + 1) for _ in range(kmax + 1)] for _ in range(3)]   # by number of odd cells, capped at 2
    Pe[0][0] = 1
    Po[0][0][0] = 1
    for k in range(1, kmax + 1):
        for n in range(2 * k, mmax + 1):
            bp = 0
            bv = 0
            bo = [0, 0, 0]
            for R in range(2, n - 2 * (k - 1) + 1):
                a = Aint[R]
                if not a:
                    continue
                rest = n - R
                if R % 2 == 0:
                    x = Xint[R]
                    y = a * Pe[k - 1][rest]
                    if y > bp:
                        bp = y
                    if k == 1:
                        if rest == 0 and x > bv:
                            bv = x
                    else:
                        y = x * Pe[k - 1][rest] + a * V[k - 1][rest]
                        if y > bv:
                            bv = y
                    for s in range(3):
                        y = a * Po[s][k - 1][rest]
                        if y > bo[s]:
                            bo[s] = y
                else:
                    for s in range(3):
                        y = a * Po[s][k - 1][rest]
                        t = min(2, s + 1)
                        if y > bo[t]:
                            bo[t] = y
            Pe[k][n] = bp
            V[k][n] = bv
            for s in range(3):
                Po[s][k][n] = bo[s]
    D = [[max(V[k][n], Po[2][k][n]) for n in range(mmax + 1)] for k in range(kmax + 1)]
    return D, V, Po[2]


# ---------------------------------------------------------------- patterns

def patterns_upto(nmax, pmin=5):
    """All patterns (sets of primes >= pmin with ranks >= 1) with N(d*) = G + P - 1 <= nmax,
    as tuples of (prime, rank) in increasing order of the primes."""
    ps = [p for p in primes_upto(nmax) if p >= pmin]
    out = []
    for P in ps:
        gmax = nmax - P + 1
        if gmax < 1:
            continue
        smaller = [q for q in ps if q < P]

        def ranks(q):
            return [j for j in range(1, gmax + 1) if 1 + (j - 1) * (q - 1) <= gmax]

        def rec(i, cur):
            if i == len(smaller):
                for j in ranks(P):
                    out.append(tuple(cur + [(P, j)]))
                return
            rec(i + 1, cur)
            for j in ranks(smaller[i]):
                rec(i + 1, cur + [(smaller[i], j)])

        rec(0, [])
    return out


def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def N_of(pat):
    return G_of(pat) + max(p for p, j in pat) - 1


def Emin(pat, k):
    """The exponent of kconst/one's Lemma C: (k-1) + sum (p-2)."""
    return (k - 1) + sum(p - 2 for p, j in pat)


# ---------------------------------------------------------------- two primes: ranks of sets of places

def cmax(p, q, e):
    """Largest number of connected components of a bipartite graph with e edges between p and q
    vertices (isolated vertices count)."""
    if e == 0:
        return p + q
    best = 0
    for a in range(1, p + 1):
        for b in range(1, q + 1):
            if a * b >= e:
                best = max(best, 1 + (p - a) + (q - b))
    return best


def rho1_table(p, q):
    """rho1[N] <= rk_g(O) for every set O of N places of Z_p x Z_q (N = 1..pq)."""
    g = p * q
    return [None] + [N - (cmax(p, q, g - N) - 1) for N in range(1, g + 1)]


_RK = {}


def rk_table(p, q, kmax, nmax):
    """R[k][N] <= sum of the ranks of k cells with N occupied places in all (None if impossible)."""
    key = (p, q)
    if key in _RK and _RK[key][0] >= kmax and _RK[key][1] >= nmax:
        return _RK[key][2]
    g = p * q
    r1 = rho1_table(p, q)
    INF = 10 ** 9
    R = [[INF] * (nmax + 1) for _ in range(kmax + 1)]
    R[0][0] = 0
    for k in range(1, kmax + 1):
        for N in range(k, min(k * g, nmax) + 1):
            b = INF
            for N1 in range(1, min(g, N - (k - 1)) + 1):
                y = R[k - 1][N - N1]
                if y < INF:
                    y += r1[N1]
                    if y < b:
                        b = y
            R[k][N] = b
    _RK[key] = (kmax, nmax, R)
    return R


def W_alpha(p, q, k):
    """Lemma J (ii) of kpairs/p2: under NS(p, a)."""
    eps = F(1, 2 ** (p - 2))
    return F(p - 1, 2 ** (p - 2)) * F(1, 4 ** (q - 2)) * F(1, 2 ** (k - 1)) * (
        1 + (eps if k >= 2 else 0) + F(k - 1, 2) * (1 + eps))


H6 = F(4097, 8388608)
H7 = F(16385, 134217728)


def W_alpha57(k):
    """Lemma J' of kpairs/p2 (p = 5, q = 7), under NS(5, a)."""
    first = H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0))
    second = F(9, 8) * (k - 1) * H7 * F(2) ** (-(k - 2))
    return F(1, 2) * (first + second)


def W_J(p, q, k):
    if (p, q) == (5, 7):
        w = W_alpha57(k)
        assert w <= W_alpha(5, 7, k)
        return w
    return W_alpha(p, q, k)


def two_prime_term(pat, m, mode, refine=True, rmax=MMAX):
    """Largest of  weight * c_(ceil(m/N))  over the numbers k >= G of cells and the numbers N of
    occupied classes modulo d; weight = 2^-max(Emin(k), R_k(N) - 1), and in mode 'J' the smaller of
    that and the weight of Lemma J / J' with p the smaller prime.  Returns (value, k, N)."""
    (p, jp), (q, jq) = pat
    g = p * q
    G = G_of(pat)
    P = q
    kcap = (m - P) // 2 + 1          # every cell has two elements, one has P
    best = (F(0), None, None)
    if kcap < G:
        return best
    R = rk_table(p, q, kcap, m)
    for k in range(G, kcap + 1):
        e0 = Emin(pat, k)
        if F(1, 2 ** (e0 + 1)) <= best[0]:
            break                      # all further k have weight <= 2^-e0 and c <= 1/2
        byh = {}
        for N in range(max(k, e0 + 1), min(k * g, m) + 1):   # N_occ >= sum of ranks >= Emin + 1
            if R[k][N] >= 10 ** 9:
                continue
            e = max(e0, R[k][N] - 1)
            h = -(-m // N)
            if h not in byh or e < byh[h][0]:
                byh[h] = (e, N)
        bk = (F(0), k, None)
        for h, (e, N) in byh.items():
            w = F(1, 2 ** e)
            if mode == 'J':
                w = min(w, W_J(p, q, k))
            v = w * c(h)
            if v > bk[0]:
                bk = (v, k, N)
        if refine:
            nk = new_term_k(pat, m, k, rmax)
            if nk is not None and nk < bk[0]:
                bk = (nk, k, 'A6')
        if bk[0] > best[0]:
            best = bk
    return best


def many_prime_term(pat, m):
    """Three primes or more: 2^-Emin(G) * c_1 (the modulus has more classes than m)."""
    G = G_of(pat)
    P = max(p for p, j in pat)
    if (m - P) // 2 + 1 < G:
        return F(0)
    return F(1, 2 ** Emin(pat, G)) * c(1)


# ---------------------------------------------------------------- Lemma A6: independent places pay
_BT = {}


def btop_table(p, rmax):
    """BT[R][N] >= prod of c(n) over the s = min(p-1, N) largest of N classes (each >= 1 element)
    that hold R elements in all (N <= R <= rmax); exact fractions."""
    if p in _BT and _BT[p][0] >= rmax:
        return _BT[p][1]
    s = p - 1
    # Bj[t][j][A]: largest product of M(n_i) over j parts >= t with sum A
    Bs = {}
    Ball1 = None
    for t in range(1, rmax // s + 1):
        prev = [M(A) if A >= t else 0 for A in range(rmax + 1)]
        levels = [None, prev]
        for j in range(2, s + 1):
            cur = [0] * (rmax + 1)
            for A in range(j * t, rmax + 1):
                b = 0
                for n in range(t, A - (j - 1) * t + 1):
                    y = M(n) * prev[A - n]
                    if y > b:
                        b = y
                cur[A] = b
            prev = cur
            levels.append(prev)
        Bs[t] = prev
        if t == 1:
            Ball1 = levels
    BT = [[None] * (rmax + 1) for _ in range(rmax + 1)]
    for R in range(1, rmax + 1):
        for N in range(1, R + 1):
            if N < s:
                BT[R][N] = F(Ball1[N][R], 2 ** R)
                continue
            best = F(0)
            for t in range(1, rmax // s + 1):
                A = max(s * t, R - (N - s) * t)
                if A > R - (N - s):
                    break
                v = F(Bs[t][A], 2 ** A)
                if v > best:
                    best = v
            BT[R][N] = best
    _BT[p] = (rmax, BT)
    return BT


def new_term_k(pat, m, k, rmax=MMAX):
    """Lemma A6 with S = the p-1 largest classes of the cell with the most elements (p = 5 or 7 only)."""
    (p, jp), (q, jq) = pat
    if p not in (5, 7):
        return None
    g = p * q
    r1 = rho1_table(p, q)
    BT = btop_table(p, rmax)
    e0 = Emin(pat, k)
    Rs = -(-m // k)
    best = F(0)
    for Ns in range(1, min(g, m - 2 * (k - 1)) + 1):
        s = min(p - 1, Ns)
        ex = max(e0, r1[Ns] + k - 2) + 1 - s
        assert ex >= 0
        v = F(1, 2 ** ex) * BT[max(Ns, Rs)][Ns]
        if v > best:
            best = v
    return best


TAIL = F(574, 10 ** 7)     # given: the patterns with N(d*) > 33 add less than 0.0000574 at 2^-(N-2)
