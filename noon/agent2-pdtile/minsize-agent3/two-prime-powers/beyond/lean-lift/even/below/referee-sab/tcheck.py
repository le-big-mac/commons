# tcheck.py -- referee: T_C and T_J formed again from the STATEMENT of Proposition A7 (text, part 2),
# with BT_p from its definition (no "least sum" shortcut, no pruning over k), the patterns listed by a
# program of mine, the tail formed again from root/one's product formula; then compared with the
# author's salib.two_prime_term and, with the author's Direct tables (not mine to check), U(m) and
# NP*(m) against np-star.tsv.
import sys
from fractions import Fraction as F
from math import comb
from rkcheck import cmax

MMAX = int(sys.argv[1])

def c(h):
    assert h >= 1
    return F(comb(h, h // 2), 2 ** h)

def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % r for r in range(2, int(p ** 0.5) + 1))]

# ---------------- patterns without 3 with N <= 33 (my own list)
def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)

def N_of(pat):
    return G_of(pat) + max(p for p, j in pat) - 1

def patterns(nmax, pmin):
    ps = [p for p in primes_upto(nmax) if p >= pmin]
    out = []
    def rec(i, cur):
        if cur and N_of(cur) > nmax:
            # adding primes or raising ranks never lowers N
            return
        if i == len(ps):
            if cur:
                out.append(tuple(cur))
            return
        rec(i + 1, cur)
        j = 1
        while True:
            nxt = cur + [(ps[i], j)]
            if N_of(nxt) > nmax:
                break
            rec(i + 1, nxt)
            j += 1
    rec(0, [])
    return out

pats = patterns(33, 5)
pp = [x for x in pats if len(x) == 1]
p2 = [x for x in pats if len(x) == 2]
p3 = [x for x in pats if len(x) >= 3]
print('patterns without 3, N <= 33: %d; prime powers %d, two primes %d, three or more %d' % (len(pats), len(pp), len(p2), len(p3)))

# ---------------- the tail: cnt(N) by root/one's product formula (all odd primes, 3 included)
def Jq(q, g):
    return 1 + (g - 1) // (q - 1) if g >= 1 else 0
def Fcount(P, g, pmin=3):
    if g < 1:
        return 0
    v = Jq(P, g)
    for q in primes_upto(P - 1):
        if q >= pmin:
            v *= 1 + Jq(q, g)
    return v
def cnt(N, pmin=3):
    tot = 0
    for P in primes_upto(N):
        if P >= pmin:
            g = N - P + 1
            tot += Fcount(P, g, pmin) - Fcount(P, g - 1, pmin)
    return tot
print('cnt(N), N = 3..21:', [cnt(N) for N in range(3, 22, 2)], '(root/one: 1 3 6 8 17 47 42 97 218 260)')
allpat33 = patterns(33, 3)
for N in range(3, 34, 2):
    assert cnt(N) == sum(1 for x in allpat33 if N_of(x) == N), N
    assert cnt(N, 5) == sum(1 for x in pats if N_of(x) == N), N
print('cnt(N) by the product formula = plain list, N <= 33, with and without the prime 3: asserted; patterns with 3 allowed, N <= 33:', len(allpat33))
t_all = sum(F(cnt(N), 2 ** (N - 2)) for N in range(35, 62, 2))
t_no3 = sum(F(cnt(N, 5), 2 ** (N - 2)) for N in range(35, 62, 2))
print('sum over 35 <= N <= 61 of cnt(N) 2^-(N-2): all patterns %.4e ; without 3: %.4e' % (float(t_all), float(t_no3)))
assert t_all < F(24, 10 ** 7)
# least m at which a pattern without 3 with N > 33 can have a fully live divisor with a bad signing:
# m >= 2(G-1) + P, m even
least = None
for x in patterns(45, 5):
    if N_of(x) > 33:
        need = 2 * (G_of(x) - 1) + max(p for p, j in x)
        need += need % 2
        if least is None or need < least[0]:
            least = (need, x)
print('least even m with 2(G-1)+P <= m among the patterns without 3 with N > 33 (N <= 45 listed):', least)

# ---------------- T_C, T_J from the statement
def rho1(p, q, N):
    return N - (cmax(p, q, p * q - N) - 1)

_F = {}
def ftab(smax, rmax):
    """f[j][A][t] = largest product of c over j numbers >= 1, the smallest equal to t, with sum A"""
    key = (smax, rmax)
    if key in _F:
        return _F[key]
    f = [None, [[None] * (rmax + 2) for _ in range(rmax + 1)]]
    for A in range(1, rmax + 1):
        f[1][A][A] = c(A)
    for j in range(2, smax + 1):
        prev = f[j - 1]
        cur = [[None] * (rmax + 2) for _ in range(rmax + 1)]
        for A in range(j, rmax + 1):
            for t in range(1, A // j + 1):
                best = None
                for t2 in range(t, A - t + 1):
                    v = prev[A - t][t2]
                    if v is not None and (best is None or v > best):
                        best = v
                if best is not None:
                    cur[A][t] = c(t) * best
        f.append(cur)
    _F[key] = f
    return f

_BT = {}
def BT(p, R, N, rmax):
    key = (p, R, N)
    if key in _BT:
        return _BT[key]
    s = min(p - 1, N)
    f = ftab(p - 1, rmax)[s]
    best = None
    for A in range(s, R + 1):
        rest = R - A
        for t in range(1, A // s + 1):
            v = f[A][t]
            if v is None:
                continue
            if N == s:
                ok = (rest == 0)
            else:
                ok = (N - s <= rest <= (N - s) * t)
            if ok and (best is None or v > best):
                best = v
    _BT[key] = best
    return best

def W_alpha(p, q, k):
    eps = F(1, 2 ** (p - 2))
    return F(p - 1) * F(1, 2 ** (p - 2)) * F(1, 4 ** (q - 2)) * F(1, 2 ** (k - 1)) * (1 + (eps if k >= 2 else 0) + F(k - 1) * (1 + eps) / 2)
H6 = 2 * F(1, 4) ** 6 + 2 * F(1, 16) ** 6
H7 = 2 * F(1, 4) ** 7 + 2 * F(1, 16) ** 7
assert H6 == F(4097, 8388608) and H7 == F(16385, 134217728)
def W_alpha57(k):
    return F(1, 2) * (H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0)) + F(9, 8) * (k - 1) * H7 * F(2) ** (-(k - 2)))

def T(pat, m, mode, rmax):
    (p, jp), (q, jq) = pat
    assert p < q
    g = p * q
    G = G_of(pat)
    kcap = (m - q) // 2 + 1
    if kcap < G:
        return F(0)
    r1 = [None] + [rho1(p, q, N) for N in range(1, g + 1)]
    INF = 10 ** 9
    Rk = [[INF] * (m + 1) for _ in range(kcap + 1)]
    Rk[0][0] = 0
    for k in range(1, kcap + 1):
        for N in range(k, min(k * g, m) + 1):
            Rk[k][N] = min([Rk[k - 1][N - N1] + r1[N1] for N1 in range(1, min(g, N) + 1) if Rk[k - 1][N - N1] < INF] or [INF])
    best = F(0)
    for k in range(G, kcap + 1):
        e0 = (k - 1) + (p - 2) + (q - 2)
        old = F(0)
        for N in range(max(k, e0 + 1), min(k * g, m) + 1):
            if Rk[k][N] >= INF:
                continue
            w = F(1, 2 ** max(e0, Rk[k][N] - 1))
            if mode == 'J':
                w = min(w, W_alpha57(k) if (p, q) == (5, 7) else W_alpha(p, q, k))
            old = max(old, w * c(-(-m // N)))
        val = old
        if p in (5, 7):
            new = F(0)
            for Ns in range(1, min(g, m - 2 * (k - 1)) + 1):
                s = min(p - 1, Ns)
                ex = max(e0, r1[Ns] + k - 2) + 1 - s
                b = BT(p, max(Ns, -(-m // k)), Ns, rmax)
                new = max(new, F(1, 2 ** ex) * b)
            val = min(old, new)
        best = max(best, val)
    return best

mine = {}
for m in range(10, MMAX + 1, 2):
    for x in p2:
        if N_of(x) <= m:
            mine[(x, m, 'C')] = T(x, m, 'C', MMAX)
            mine[(x, m, 'J')] = T(x, m, 'J', MMAX)
print('my T_C, T_J formed for %d triples (pattern, m, mode), m = 10..%d' % (len(mine), MMAX), flush=True)

# ---------------- only now the author's functions
sys.path.insert(0, '/home/agent3/lean/lift-check/even/below/sa')
import salib
assert sorted(salib.patterns_upto(33)) == sorted(pats)
diff = 0
for (x, m, mode), v in mine.items():
    a = salib.two_prime_term(x, m, mode, True, MMAX)[0]
    if a != v:
        diff += 1
        if diff <= 10:
            print('DIFFERENT', x, m, mode, float(v), float(a))
print('my T against salib.two_prime_term: %d triples, different: %d' % (len(mine), diff))
# BT against the author's table
bd = 0
nb = 0
for p in (5, 7):
    tab = salib.btop_table(p, MMAX)
    for R in range(1, MMAX + 1):
        for N in range(1, R + 1):
            nb += 1
            if tab[R][N] != BT(p, R, N, MMAX):
                bd += 1
                if bd <= 5:
                    print('BT DIFFERENT', p, R, N, tab[R][N], BT(p, R, N, MMAX))
print('BT_p(R, N) from the definition against the author\'s table, p = 5, 7, N <= R <= %d: %d pairs, different: %d' % (MMAX, nb, bd))

# ---------------- U(m): my patterns, my T, my three-prime term and tail; Direct from the author's tables
primes = sorted(set(p for (p, j), in pp))
D = {}
for p in primes:
    Xint, Aint = salib.cell_tables(p, MMAX)
    if p == 5:
        ex = [0] * (MMAX + 1)
        for R in range(5, MMAX + 1):
            ex[R] = salib.x_exact(5, R)[0]
        Xint = ex
    D[p] = salib.direct_tables(Xint, Aint, MMAX, MMAX // 2)[0]
tsv = {}
for line in open('/home/agent3/lean/lift-check/even/below/sa/np-star.tsv'):
    a = line.rstrip('\n').split('\t')
    if a[0].isdigit():
        tsv[int(a[0])] = int(a[1])
nd = 0
for m in range(10, MMAX + 1, 2):
    tot = F(0)
    for (p, j), in pp:
        if N_of(((p, j),)) > m:
            continue
        G = 1 + (j - 1) * (p - 1)
        direct = F(max([D[p][k][m] for k in range(G, m // 2 + 1)] or [0]), 2 ** m)
        att = [x for x in p2 if x[0] == (p, j) and N_of(x) <= m]
        sC = sum((mine[(x, m, 'C')] for x in att), F(0))
        sJ = sum((mine[(x, m, 'J')] for x in att), F(0))
        tot += max(sC, direct + sJ)
    for x in p3:
        if N_of(x) <= m:
            G = G_of(x); P = max(p for p, j in x)
            if G <= (m - P) // 2 + 1:
                tot += F(1, 2 ** ((G - 1) + sum(p - 2 for p, j in x) + 1))
    if m >= 36:
        tot += F(287, 10 ** 7)
    npstar = 2 * (tot * 2 ** (m - 1)).__floor__()
    if npstar != tsv[m]:
        nd += 1
        print('NP* DIFFERENT at', m, npstar, tsv[m])
    if m in (26, 36, 40, MMAX):
        print('m = %d: NP* = %d (np-star.tsv: %d)' % (m, npstar, tsv[m]))
print('NP*(m) formed again (two-prime terms, patterns, three primes, tail mine; Direct the author\'s) against np-star.tsv, even m = 10..%d: different at %d' % (MMAX, nd))
