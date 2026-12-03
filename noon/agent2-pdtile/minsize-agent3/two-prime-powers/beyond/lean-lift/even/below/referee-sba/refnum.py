# Referee sba: the numbers of Theorem 5, recomputed from the statements with a program of my own.
# Exact fractions / integers except part (E) (nu), which is floating point with an allowance.
import sys
from fractions import Fraction as Fr
from math import comb, sqrt, log2
from functools import lru_cache

MAXM = int(sys.argv[1]) if len(sys.argv) > 1 else 100
MAXK = int(sys.argv[2]) if len(sys.argv) > 2 else 60      # exact k-cell maxima up to this m


@lru_cache(maxsize=None)
def c(n):
    if n <= 0:
        return Fr(1)
    return Fr(comb(n, n // 2), 2 ** n)


def cdiv(a, b):
    return -((-a) // b)


LIST = [[(5, 1)], [(7, 1)], [(5, 2)], [(5, 1), (7, 1)], [(5, 3)], [(5, 2), (7, 1)], [(5, 1), (11, 1)], [(11, 1)],
        [(7, 2)], [(5, 1), (7, 2)], [(5, 1), (13, 1)], [(7, 1), (11, 1)], [(5, 4)], [(5, 3), (7, 1)], [(13, 1)],
        [(5, 1), (7, 1), (11, 1)], [(5, 2), (11, 1)], [(5, 2), (7, 2)]]
assert len(LIST) == 18


def inv(pat):
    G = max(1 + (j - 1) * (p - 1) for p, j in pat)
    P = max(p for p, j in pat)
    g = 1
    ph = 1
    s = 0
    for p, j in pat:
        g *= p
        ph *= p - 1
        s += p - 2
    return G, P, g, ph, s


def weight(pat, k):
    G, P, g, ph, s = inv(pat)
    if len(pat) == 1:
        p, j = pat[0]
        v = Fr(1, 2 ** (k - 1) * 4 ** (p - 2))
        if pat == [(5, 1)]:
            v = min(v, Fr(257, 32768))
        if pat == [(7, 1)]:
            v = min(v, Fr(4097, 8388608))
        return v
    return Fr(1, 2 ** (k - 1 + s))


def base(pat):
    """kconst/one section 6: base weight (pattern 5 at 257/32768; pattern 7 at 4^-5)"""
    G, P, g, ph, s = inv(pat)
    if pat == [(5, 1)]:
        return Fr(257, 32768)
    if len(pat) == 1:
        return Fr(1, 2 ** (G - 1) * 4 ** (pat[0][0] - 2))
    return Fr(1, 2 ** (G - 1 + s))


def three(m, pat, k, N):
    G, P, g, ph, s = inv(pat)
    h = cdiv(m, N)
    r = cdiv(N * ph, g)
    b1 = c(h) * weight(pat, k)
    b2 = c(h) * Fr(2, 2 ** r)
    E = max(r, k + s)
    A = cdiv(ph * m, g)
    b3 = Fr(2, 2 ** E) * c(max(1, A - 2 * (E - 1)))
    return b1, b2, b3


def Tmax(m, pat, full=False):
    """max over k >= G, k-1+P <= N <= k g of the least of the three.  full: no stopping in N, k up to G + 30."""
    G, P, g, ph, s = inv(pat)
    best, where = Fr(0), None
    k = G
    while True:
        if full:
            if k > G + 30:
                assert weight(pat, k) / 2 <= best
                break
        elif weight(pat, k) / 2 <= best:
            break
        for N in range(k - 1 + P, k * g + 1):
            if not full and Fr(1, 2 ** cdiv(N * ph, g)) <= best:
                break
            v = min(three(m, pat, k, N))
            if v > best:
                best, where = v, (k, N)
        k += 1
    return best, where


sumbase = sum(base(p) for p in LIST)
RHO = (Fr(14671, 10 ** 6) - sumbase) / 2
print("(A) sum of the base weights of the eighteen: %.9f; rho = %.9f" % (float(sumbase), float(RHO)))

# ------------------------------------------------------------------ exact numbers for the first live level of 5
BIN = [[comb(n, j) for j in range(n + 1)] for n in range(0, MAXM + 2)]


def parts(total, k, mx):
    """partitions of total into at most k parts, each <= mx, non-increasing"""
    if total == 0:
        yield ()
        return
    if k == 0:
        return
    for a in range(min(mx, total), 0, -1):
        if a * k < total:
            break
        for rest in parts(total - a, k - 1, a):
            yield (a,) + rest


def cellAB(pt):
    """integers A 2^t, B 2^t for a cell with class sizes pt (t their sum): A = P(flat) (five classes) else B; B = P(all sums 0)"""
    B = 1
    for n in pt:
        if n % 2:
            B = 0
            break
        B *= BIN[n][n // 2]
    if len(pt) < 5:
        return B, B
    par = pt[0] % 2
    if any(n % 2 != par for n in pt):
        return 0, 0 if par else B
    A = 0
    mn = pt[-1]
    for u in range(-mn, mn + 1):
        if (u - par) % 2:
            continue
        pr = 1
        for n in pt:
            pr *= BIN[n][(n + u) // 2]
        A += pr
    return A, B


def nd(points):
    """nondominated points: A large, B small"""
    pts = sorted(set(points), key=lambda x: (-x[0], x[1]))
    out, minB = [], None
    for A, B in pts:
        if minB is None or B < minB:
            out.append((A, B))
            minB = B
    return out


# F5 and GHAT from even lists (five even sizes >= 2)
F5, GH = {}, {}
for z in range(10, MAXM + 1, 2):
    bF, aF, bG, aG = 0, None, 0, None
    for pt in parts(z // 2, 5, z // 2):
        if len(pt) != 5:
            continue
        ns = [2 * a for a in pt]
        totF = totG = 0
        for w in range(2, ns[-1] + 1, 2):
            pr = 1
            for n in ns[1:]:
                pr *= BIN[n][(n + w) // 2]
            totG += 2 * pr
            totF += 2 * pr * BIN[ns[0]][(ns[0] + w) // 2]
        totG *= BIN[ns[0]][ns[0] // 2]
        if totF > bF:
            bF, aF = totF, tuple(ns)
        if totG > bG:
            bG, aG = totG, tuple(ns)
    F5[z] = (bF, aF)
    GH[z] = (Fr(bG, 2 ** z), aG)

P5 = [(5, 1)]


def old_k(m, k):
    return max(min(three(m, P5, k, N)) for N in range(k + 4, 5 * k + 1))


def lemma4b(m, k):
    phiA = Fr(1, 2 ** (k + 5)) * c(max(1, cdiv(4 * m, 5) - 2 * (k + 5)))
    phiC = c(cdiv(m, 5 * k)) * (k - 1) * Fr(257, 131072) / 2 ** (k - 2)
    c0 = Fr(0)
    for z in range(10, m - 2 * (k - 1) + 1, 2):
        c0 = max(c0, GH[z][0] * Fr(1, 2 ** (k - 2)) * c(max(1, cdiv(4 * (m - z), 5) - 2 * (k - 2))))
    return max(phiA, c0 + phiC)


# exact k-cell maxima F_k(m) = max of prod a_c - prod b_c over all lists of class sizes of k cells (every size >= 1, at most
# five classes a cell), by nondominated sets; integers scaled by 2^m
G1 = {}
for t in range(1, MAXK + 1):
    G1[t] = nd([cellAB(pt) for pt in parts(t, 5, t)])
KMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 8
GK = {1: G1}
for k in range(2, KMAX + 1):
    GK[k] = {}
    for s_ in range(k, MAXK + 1):
        pts = []
        for t in range(1, s_ - (k - 1) + 1):
            for A1, B1 in GK[k - 1][s_ - t]:
                for A2, B2 in G1[t]:
                    pts.append((A1 * A2, B1 * B2))
        GK[k][s_] = nd(pts)
print("(B) nondominated sets made: largest size of a set %d" % max(len(v) for k in GK for v in GK[k].values()))


def Fk(m, k):
    if m not in GK[k]:
        return None
    return Fr(max(A - B for A, B in GK[k][m]), 2 ** m)


print("(B) the first live level of 5: exact largest share with k cells (my own count by class sizes, integers), against the text's bounds")
print("    m | F5/2^m (k=1) | exact k=1 | exact k=2 = F2 | c_(m-9)/128 | exact k=3 | L4b(3) | used k=3 | exact k=4 | L4b(4) | used k=4 | exact k=5 | used k=5 | tau*-term of 5")
viol = 0
T5S = {}
EQ2 = []
SRC = {}
for m in range(10, MAXM + 1, 2):
    f1 = Fr(F5[m][0], 2 ** m)
    best = f1
    k = 2
    rowk = {}
    while weight(P5, k) / 2 > best:
        l4 = lemma4b(m, k)
        ok = old_k(m, k)
        used = min(ok, l4)
        ex = Fk(m, k) if (m <= MAXK and k <= KMAX) else None
        if k == 2 and ex is not None:
            used = min(used, ex)          # Lemma 4 (c): F2(m), exact here
        rowk[k] = (ex, l4, ok, used)
        if ex is not None:
            if ex > l4:
                viol += 1
                print("   VIOLATION of Lemma 4 (b): m = %d, k = %d: exact %.7f > bound %.7f" % (m, k, float(ex), float(l4)))
            if ex > ok:
                viol += 1
                print("   VIOLATION of the three general bounds: m = %d, k = %d: exact %.7f > %.7f" % (m, k, float(ex), float(ok)))
        if used > best:
            SRC[m] = k
        best = max(best, used)
        k += 1
    T5S[m] = (best, k - 1)
    if m <= MAXK:
        e1 = Fk(m, 1)
        assert e1 == f1, (m, e1, f1)
        if m >= 12:
            assert Fk(m, 2) >= c(m - 9) / 128
            EQ2.append((m, Fk(m, 2) == c(m - 9) / 128))

        def f(x):
            return "%.7f" % float(x) if x is not None else "-"
        if m in (10, 12, 14, 18, 22, 26, 28, 30, 32, 34, 36, 38, 40, 44, 48, 52, 54, 56, 60):
            print("  %3d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s" % (
                m, f(f1), f(e1), f(Fk(m, 2)), f(c(m - 9) / 128),
                f(rowk.get(3, (None,))[0]), f(rowk[3][1]) if 3 in rowk else "-", f(rowk[3][3]) if 3 in rowk else "-",
                f(rowk.get(4, (None,))[0]), f(rowk[4][1]) if 4 in rowk else "-", f(rowk[4][3]) if 4 in rowk else "-",
                f(rowk.get(5, (None,))[0]), f(rowk[5][3]) if 5 in rowk else "-", f(best)))
print("    exact F2(m) = c_(m-9)/128 (as fractions) at every even m in:", [m for m, e in EQ2 if e][:1], "...", [m for m, e in EQ2 if e][-1:], "; not equal at:", [m for m, e in EQ2 if not e])
print("    which k gives the tau*-term of the pattern 5 (1 = F5), by m:", sorted((m, SRC.get(m, 1)) for m in T5S if m >= 24))
print("    violations: %d (pairs (m, k) with k >= 2, m <= %d, k <= %d, k in the loop of tau*)" % (viol, MAXK, KMAX))
# a separate sweep: Lemma 4 (b) and the three bounds against the exact maximum for EVERY k = 2..KMAX and m <= MAXK
nchk = 0
worst = (Fr(0), None)
for m in range(10, MAXK + 1, 2):
    for k in range(2, KMAX + 1):
        ex = Fk(m, k)
        if ex is None or ex == 0:
            continue
        l4, ok = lemma4b(m, k), old_k(m, k)
        assert ex <= l4, ("Lemma 4 (b)", m, k, float(ex), float(l4))
        assert ex <= ok, ("three bounds", m, k, float(ex), float(ok))
        nchk += 1
        if ex / l4 > worst[0]:
            worst = (ex / l4, (m, k))
print("    sweep: exact largest share <= Lemma 4 (b) and <= max_N t, asserted at %d pairs (m, k), 2 <= k <= %d, m <= %d; largest exact/Lemma 4 (b) = %.4f at %s"
      % (nchk, KMAX, MAXK, float(worst[0]), worst[1]))
for k in [k_ for k_ in (3, 4, 5) if k_ <= KMAX]:
    lst = [(float(Fk(m, k) / lemma4b(m, k)), m) for m in range(26, MAXK + 1, 2) if Fk(m, k)]
    print("    k = %d, m = 26..%d: exact/Lemma 4 (b) between %.4f and %.4f" % (k, MAXK, min(lst)[0], max(lst)[0]))
sys.stdout.flush()

# ------------------------------------------------------------------ tau, tau*
print("(C) tau and tau* (exact fractions)")
print("    m | tau | tau/c_m | tau* | tau*/c_m | even number | tau*<=0.0034766 | tau<=0.0034766 | tau<=0.035c_m | tau*<=0.035c_m")
S1A, S1B = Fr(34766, 10 ** 7), Fr(35, 1000)
prev = None
TAU = {}
for m in range(10, MAXM + 1, 2):
    terms = [Tmax(m, p)[0] for p in LIST]
    tau = sum(terms) + RHO
    taus = tau - terms[0] + T5S[m][0]
    assert T5S[m][0] <= terms[0]
    if prev is not None:
        assert tau <= prev
    prev = tau
    TAU[m] = (tau, taus)
    nb = (taus * 2 ** m).__floor__()
    nb -= nb % 2
    if m >= 10:
        print("  %3d | %.7f | %.6f | %.7f | %.6f | %d | %s | %s | %s | %s" % (
            m, float(tau), float(tau / c(m)), float(taus), float(taus / c(m)), nb, taus <= S1A, tau <= S1A, tau <= S1B * c(m), taus <= S1B * c(m)))
assert all(TAU[m][1] <= S1A for m in range(34, min(MAXM, 100) + 1, 2))
assert TAU[32][1] > S1A
assert TAU[56][0] <= S1A and TAU[54][0] > S1A
assert all(TAU[m][1] <= S1B * c(m) for m in range(24, min(MAXM, 100) + 1, 2))
assert all(TAU[m][0] <= S1B * c(m) for m in range(34, min(MAXM, 100) + 1, 2))
print("    asserted: tau* <= 0.0034766 for every even m in [34, %d], not at 32; tau(56) <= 0.0034766 < tau(54); tau non-increasing on [10, %d];" % (min(MAXM, 100), MAXM))
print("    tau* <= 0.035 c_m for every even m in [24, %d]; tau <= 0.035 c_m for every even m in [34, %d]" % (min(MAXM, 100), min(MAXM, 100)))
print("    tau(56) = %.9f; tau*(34) = %.9f; tau*(32) = %.9f" % (float(TAU[56][0]), float(TAU[34][1]), float(TAU[32][1])))
# the stopping rules against a run without them (small radicals)
nfull = 0
for m in (26, 34, 40, 56, 100):
    for p in LIST:
        if inv(p)[2] <= 77:
            assert Tmax(m, p)[0] == Tmax(m, p, full=True)[0], (m, p)
            nfull += 1
print("    the loops with stopping against loops without (k to G + 30, every N), radical <= 77: equal in %d pairs (m, pattern)" % nfull)
for m in (2418, 2420):
    tau = sum(Tmax(m, p)[0] for p in LIST) + RHO
    print("    m = %d: tau/c_m = %.6f (<= 0.035: %s)" % (m, float(tau / c(m)), tau <= S1B * c(m)))
sys.stdout.flush()

# ------------------------------------------------------------------ nu(M0)
print("(E) nu(M0), floating point, every term times 1 + 1e-9")
UP = 1 + 1e-9


def u_listed(pat, M0):
    G, P, g, ph, s = inv(pat)
    best, where = 0.0, None
    k = G
    while True:
        wk = 2.0 ** (-(k - 1 + s))
        if wk * sqrt((k + s) * g / ph) * UP <= best:
            break
        for N in range(k - 1 + P, k * g + 1):
            if N * ph >= g and sqrt(N) * 2.0 ** (1 - N * ph / g) * UP <= best:
                break
            r = cdiv(N * ph, g)
            b1 = sqrt(N) * float(weight(pat, k))
            b2 = sqrt(N) * 2.0 ** (1 - r)
            E = max(r, k + s)
            den = ph * M0 / g - 2 * (E - 1)
            b3 = 2.0 ** (-(E - 1)) * sqrt((M0 + 1) / (den + 0.5)) if den >= 1 else float("inf")
            v = min(b1, b2, b3) * UP
            if v > best:
                best, where = v, (k, N)
        k += 1
    return best, where


PR = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]


def all_patterns(Nmax):
    out = []

    def rec(i, cur):
        if i == len(PR) or PR[i] > Nmax:
            if cur:
                G, P, g, ph, s = inv(cur)
                if G + P - 1 <= Nmax:
                    out.append(list(cur))
            return
        rec(i + 1, cur)
        p, j = PR[i], 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= Nmax:
            rec(i + 1, cur + [(p, j)])
            j += 1
    rec(0, [])
    return out


def cnt_no3(N):
    def J(q, g):
        return 1 + (g - 1) // (q - 1)

    def F(P, g):
        if g < 1:
            return 0
        v = J(P, g)
        for q in PR:
            if q < P:
                v *= 1 + J(q, g)
        return v
    return sum(F(P, N - P + 1) - F(P, N - P) for P in PR if N - P + 1 >= 1)


pats = all_patterns(33)
byN = {}
for p in pats:
    G, P, g, ph, s = inv(p)
    byN[G + P - 1] = byN.get(G + P - 1, 0) + 1
assert all(byN[N] == cnt_no3(N) for N in byN)
sb33 = sum(base(p) for p in pats)
print("    patterns without 3 with N <= 33: %d; sum of their base weights %.7f; count by N equal to the product formula" % (len(pats), float(sb33)))
unl = [p for p in pats if p not in LIST]
tot_unl = 0.0
for p in unl:
    w = float(base(p))
    G, P, g, ph, s = inv(p)
    tot_unl += w * sqrt((log2(1 / w) + 1) * g / ph) * UP
mid = sum(cnt_no3(N) * 2.0 ** (-(N - 2)) * sqrt(N) * (N / 3) ** 0.25 * UP for N in range(35, 62, 2))
x = 0.5783
T31 = 2 * sqrt(63) * 32 * x ** 31 * 21 ** 0.25
q = x * (65 / 63) ** 0.75 * (33 / 32)
tail = T31 / (1 - q) * UP
for M0 in (100, 400, 2000):
    tl = sum(u_listed(p, M0)[0] for p in LIST)
    print("    M0 = %4d: listed %.6f, unlisted N <= 33 (%d) %.6f, 35..61 %.6f, N >= 63 %.6f (first term %.4e, quotient %.5f): nu = %.9f"
          % (M0, tl, len(unl), tot_unl, mid, tail, T31, q, tl + tot_unl + mid + tail))
