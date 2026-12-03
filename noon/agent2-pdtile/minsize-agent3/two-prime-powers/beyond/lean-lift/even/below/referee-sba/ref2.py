# Referee sba, second look.  Program of my own, self-contained (nothing imported from the author's folder).
# (A) Remark (e): tau* and tau with one bound left out at a time.
# (B) the count of the patterns without 3 by a plain list against the product formula without 3; the middle part with 3.
# (C) nu(M0) in rational arithmetic with integer square roots rounded up (U) and down (L).
import sys
from fractions import Fraction as Fr
from math import comb, isqrt
from functools import lru_cache

NLIST = int(sys.argv[1]) if len(sys.argv) > 1 else 41


@lru_cache(maxsize=None)
def c(n):
    if n <= 0:
        return Fr(1)
    return Fr(comb(n, n // 2), 2 ** n)


def cdiv(a, b):
    return -((-a) // b)


LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
P5, P7 = ((5, 1),), ((7, 1),)


@lru_cache(maxsize=None)
def inv(pat):
    G = max(1 + (j - 1) * (p - 1) for p, j in pat)
    P = max(p for p, j in pat)
    g = ph = 1
    s = 0
    for p, j in pat:
        g *= p
        ph *= p - 1
        s += p - 2
    return G, P, g, ph, s


def weight(pat, k, e7=True):
    G, P, g, ph, s = inv(pat)
    if len(pat) == 1:
        p = pat[0][0]
        v = Fr(1, 2 ** (k - 1) * 4 ** (p - 2))
        if pat == P5:
            v = min(v, Fr(257, 32768))
        if pat == P7 and e7:
            v = min(v, Fr(4097, 8388608))
        return v
    return Fr(1, 2 ** (k - 1 + s))


def base(pat):
    G, P, g, ph, s = inv(pat)
    if pat == P5:
        return Fr(257, 32768)
    if len(pat) == 1:
        return Fr(1, 2 ** (G - 1) * 4 ** (pat[0][0] - 2))
    return Fr(1, 2 ** (G - 1 + s))


RHO = (Fr(14671, 10 ** 6) - sum(base(p) for p in LIST)) / 2
S1A = Fr(34766, 10 ** 7)


def least3(m, pat, k, N, use_c=True, use_d=True, e7=True):
    G, P, g, ph, s = inv(pat)
    h = cdiv(m, N)
    r = cdiv(N * ph, g)
    v = c(h) * weight(pat, k, e7)
    if use_c:
        v = min(v, c(h) * Fr(2, 2 ** r))
    if use_d:
        E = max(r, k + s)
        A = cdiv(ph * m, g)
        v = min(v, Fr(2, 2 ** E) * c(max(1, A - 2 * (E - 1))))
    return v


def Tmax(m, pat, **kw):
    """max over k >= G and k-1+P <= N <= k g.  k stops when weight/2 <= best (bound 1 with c_h <= 1/2).  N stops when
    2^-ceil(N phi/g) <= best, which bounds (c) and (d) alike (E >= r, c <= 1/2); with BOTH left out there is no stop in N."""
    G, P, g, ph, s = inv(pat)
    e7 = kw.get('e7', True)
    stopN = kw.get('use_c', True) or kw.get('use_d', True)
    best = Fr(0)
    k = G
    while weight(pat, k, e7) / 2 > best:
        for N in range(k - 1 + P, k * g + 1):
            if stopN and Fr(1, 2 ** cdiv(N * ph, g)) <= best:
                break
            v = least3(m, pat, k, N, **kw)
            if v > best:
                best = v
        k += 1
    return best


MAXM = 130
BIN = [[comb(n, j) for j in range(n + 1)] for n in range(0, MAXM + 2)]


def parts5(total, k, mx):
    if k == 1:
        if 1 <= total <= mx:
            yield (total,)
        return
    for a in range(min(mx, total - (k - 1)), 0, -1):
        if a * k < total:
            break
        for rest in parts5(total - a, k - 1, a):
            yield (a,) + rest


F5, GH = {}, {}
for z in range(10, 62, 2):
    bF = bG = 0
    for pt in parts5(z // 2, 5, z // 2):
        ns = [2 * a for a in pt]
        totF = totG = 0
        for w in range(2, ns[-1] + 1, 2):
            pr = 1
            for n in ns[1:]:
                pr *= BIN[n][(n + w) // 2]
            totG += 2 * pr
            totF += 2 * pr * BIN[ns[0]][(ns[0] + w) // 2]
        totG *= BIN[ns[0]][ns[0] // 2]
        bF, bG = max(bF, totF), max(bG, totG)
    F5[z] = Fr(bF, 2 ** z)
    GH[z] = Fr(bG, 2 ** z)


def lemma4b(m, k):
    phiA = Fr(1, 2 ** (k + 5)) * c(max(1, cdiv(4 * m, 5) - 2 * (k + 5)))
    phiC = c(cdiv(m, 5 * k)) * (k - 1) * Fr(257, 131072) / 2 ** (k - 2)
    c0 = Fr(0)
    for z in range(10, m - 2 * (k - 1) + 1, 2):
        c0 = max(c0, GH[z] * Fr(1, 2 ** (k - 2)) * c(max(1, cdiv(4 * (m - z), 5) - 2 * (k - 2))))
    return max(phiA, c0 + phiC)


def T5star(m, use_4c=True, **kw):
    best = F5[m]
    k = 2
    while weight(P5, k) / 2 > best:
        ok = max(least3(m, P5, k, N, **kw) for N in range(k + 4, 5 * k + 1))
        used = min(ok, lemma4b(m, k))
        if k == 2 and use_4c:
            used = min(used, c(m - 9) / 128)      # F2(m), exact for even m in [10, 100] by my first report's count
        best = max(best, used)
        k += 1
    return best


print("(A) Remark (e): one bound left out at a time (exact fractions; tau* for m = 26..60, tau for m = 26..%d)" % MAXM)
RES = {}
for name, kw, u4 in (("as in the text", {}, True), ("without Lemma 3 (d)", {'use_d': False}, True),
                     ("without Lemma 3 (c)", {'use_c': False}, True), ("without Lemma E7", {'e7': False}, True),
                     ("without Lemma 4 (c)", {}, False)):
    taus, tst = {}, {}
    for m in range(26, MAXM + 1, 2):
        terms = [Tmax(m, p, **kw) for p in LIST]
        taus[m] = sum(terms) + RHO
        if m <= 60:
            kw5 = {a: b for a, b in kw.items() if a != 'e7'}
            tst[m] = taus[m] - terms[0] + T5star(m, use_4c=u4, **kw5)
    above = [m for m in sorted(tst) if tst[m] > S1A]
    first = min(m for m in taus if taus[m] <= S1A)
    assert all(taus[m] <= S1A for m in taus if m >= first) and all(taus[m] > S1A for m in taus if m < first)
    RES[name] = (taus, tst, above, first)
    print("   %-20s tau* > 0.0034766 at %s; least m with tau <= 0.0034766: %d; tau*(34) = %.7f, tau*(40) = %.7f, tau(56) = %.7f"
          % (name, above, first, float(tst[34]), float(tst[40]), float(taus[56])), flush=True)
b, a = RES["as in the text"], RES["without Lemma 3 (c)"]
assert RES["as in the text"][2] == [26, 28, 30, 32] and RES["as in the text"][3] == 56
assert RES["without Lemma 3 (d)"][2] == list(range(26, 45, 2)) and RES["without Lemma 3 (d)"][3] == 106
assert all(a[1][m] == b[1][m] for m in range(34, 61, 2)) and a[0][56] == b[0][56]
assert RES["without Lemma E7"][2] == [26, 28, 30, 32, 34] and RES["without Lemma E7"][3] == 60
assert RES["without Lemma 4 (c)"][2] == [26, 28, 30, 32, 34, 36] and RES["without Lemma 4 (c)"][3] == 56
print("   asserted: the five lines are those of Remark (e) and of `sbwithout.out` (the lists of m and the least m);")
print("   without Lemma 3 (c): tau*(34..60) and tau(56) equal to the text's as fractions; tau*(m) differs at m =",
      [m for m in sorted(a[1]) if a[1][m] != b[1][m]], "; tau(m) differs at m =", [m for m in sorted(a[0]) if a[0][m] != b[0][m]][:12])

# ---------------------------------------------------------------- (B)
PR = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]


def all_patterns(Nmax, primes):
    out = []

    def rec(i, cur, mxp):
        if i == len(primes) or primes[i] > Nmax:
            if cur:
                pat = tuple(cur)
                G, P, g, ph, s = inv(pat)
                if G + P - 1 <= Nmax:
                    out.append(pat)
            return
        rec(i + 1, cur, mxp)
        p, j = primes[i], 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= Nmax:
            rec(i + 1, cur + [(p, j)], p)
            j += 1
    rec(0, [], 0)
    return out


def cnt_formula(N, primes):
    def J(q, g):
        return 1 + (g - 1) // (q - 1)

    def F(P, g):
        if g < 1:
            return 0
        v = J(P, g)
        for q in primes:
            if q < P:
                v *= 1 + J(q, g)
        return v
    return sum(F(P, N - P + 1) - F(P, N - P) for P in primes if N - P + 1 >= 1)


print("(B) the count of the patterns")
pats = all_patterns(NLIST, PR)
byN = {}
for p in pats:
    G, P, g, ph, s = inv(p)
    byN[G + P - 1] = byN.get(G + P - 1, 0) + 1
for N in range(3, NLIST + 1):
    assert byN.get(N, 0) == cnt_formula(N, PR), N
n33 = sum(v for N, v in byN.items() if N <= 33)
n41 = sum(v for N, v in byN.items() if N <= 41)
print("   plain list of the patterns without 3 with N <= %d: %d patterns (N <= 33: %d; N <= 41: %d); for every N <= %d the number"
      " with N(d*) = N is that of the formula without 3 (asserted)" % (NLIST, len(pats), n33, n41, NLIST))
PR3 = [3] + PR
p3 = all_patterns(25, PR3)
by3 = {}
for p in p3:
    G, P, g, ph, s = inv(p)
    by3[G + P - 1] = by3.get(G + P - 1, 0) + 1
assert all(by3.get(N, 0) == cnt_formula(N, PR3) for N in range(3, 26))
assert [by3.get(N, 0) for N in range(3, 22, 2)] == [1, 3, 6, 8, 17, 47, 42, 97, 218, 260]      # root/one's table of cnt(N)
print("   with the prime 3: plain list for N <= 25 equal to the formula with 3, and to root/one's table cnt(3..21) (asserted)")

PREC = 10 ** 40


def up(fr):
    fr = Fr(fr)
    return Fr(isqrt(fr.numerator * PREC * PREC // fr.denominator) + 1, PREC)


def dn(fr):
    fr = Fr(fr)
    return Fr(isqrt(fr.numerator * PREC * PREC // fr.denominator), PREC)


def mid(rt, primes):
    return sum(cnt_formula(N, primes) * Fr(1, 2 ** (N - 2)) * rt(rt(Fr(N ** 3, 3))) for N in range(35, 62, 2))


def show(fr, n=15):
    v = (fr * 10 ** n).__floor__()
    t = str(v).rjust(n + 1, "0")
    return t[:-n] + "." + t[-n:]


# ---------------------------------------------------------------- (C)
def u2(pat, M0):
    """square of the uniform term of a listed pattern"""
    G, P, g, ph, s = inv(pat)
    best = Fr(0)
    k = G
    while Fr((k + s) * g, ph * 4 ** (k - 1 + s)) > best:
        for N in range(k - 1 + P, k * g + 1):
            if N * ph >= g and Fr(N, 4 ** ((N * ph) // g - 1)) <= best:
                break
            r = cdiv(N * ph, g)
            v = min(N * weight(pat, k) ** 2, Fr(N, 4 ** (r - 1)))
            E = max(r, k + s)
            den = Fr(ph * M0, g) - 2 * (E - 1)
            if den >= 1:
                v = min(v, Fr(M0 + 1, 4 ** (E - 1)) / (den + Fr(1, 2)))
            best = max(best, v)
        k += 1
    return best


print("(C) nu(M0): rational arithmetic, roots at forty places, U with every root rounded up, L with every root rounded down")
p33 = [p for p in pats if inv(p)[0] + inv(p)[1] - 1 <= 33]
assert len(p33) == 1961
unl = [p for p in p33 if p not in LIST]
assert len(unl) == 1943
X = Fr(5783, 10000)
com = {}
for nm, rt in (("U", up), ("L", dn)):
    a_ = Fr(0)
    for p in unl:
        w = base(p)
        xx = w.denominator.bit_length() - 1
        assert w == Fr(1, 2 ** xx)
        G, P, g, ph, s = inv(p)
        a_ += rt(w * w * (xx + 1) * g / ph)
    T31 = 64 * X ** 31 * rt(rt(Fr(63 * 63 * 21)))
    q = X * Fr(33, 32) * rt(rt(Fr(65, 63) ** 3))
    com[nm] = (a_, mid(rt, PR), T31 / (1 - q), T31, q)
print("   unlisted N <= 33: %s .. %s; 35..61: %s .. %s; N >= 63: %s .. %s (first term < %s, quotient < %s)" % (
    show(com["L"][0], 12), show(com["U"][0], 12), show(com["L"][1], 12), show(com["U"][1], 12), show(com["L"][2], 12), show(com["U"][2], 12),
    show(com["U"][3], 15), show(com["U"][4], 8)))
STATED = {100: ("0.032800418789526", "0.032800418789527"), 400: ("0.032087186114398", "0.032087186114399"),
          2000: ("0.031933419497962", "0.031933419497963")}
for M0 in (100, 400, 2000):
    sq = [u2(p, M0) for p in LIST]
    U = sum(up(v) for v in sq) + sum(com["U"][:3])
    L = sum(dn(v) for v in sq) + sum(com["L"][:3])
    assert L < U and U - L < Fr(1, 10 ** 30)
    lo, hi = STATED[M0]
    assert Fr(lo) < L and U < Fr(hi)
    print("   M0 = %4d: L = %s..., U - L < 1e-30; asserted: %s < L and U < %s" % (M0, show(L, 20), lo, hi))
    if M0 == 100:
        assert U < Fr("0.03281")
        m3U = mid(up, PR3)
        m3L = mid(dn, PR3)
        U3 = U - com["U"][1] + m3U
        L3 = L - com["L"][1] + m3L
        print("   the middle part with root/one's own cnt(N) (the prime 3 counted): %s .. %s, that is %.2f times the part without 3;"
              % (show(m3L, 12), show(m3U, 12), float(m3L / com["L"][1])))
        print("   nu(100) with it: %s .. %s; below 0.03281: %s; below 0.035: %s" % (show(L3, 12), show(U3, 12), U3 < Fr("0.03281"), U3 < Fr("0.035")))
# the joining of the ranges for "every even m >= 24"
print("(D) quotient of consecutive tail terms at u = 31 is the largest for u >= 31 (terms decrease in ratio): checked for u = 31..400:",
      all((Fr(2 * u + 5, 2 * u + 3) ** 3 * Fr(u + 3, u + 2) ** 4) <= (Fr(2 * u + 3, 2 * u + 1) ** 3 * Fr(u + 2, u + 1) ** 4) for u in range(31, 401)))
