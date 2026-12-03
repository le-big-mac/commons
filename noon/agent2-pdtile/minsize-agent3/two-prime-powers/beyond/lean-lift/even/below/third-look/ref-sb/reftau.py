"""tau and tau* of sb's Theorem 5, formed again from the words of Lemmas 2, 3, 4 and Theorem 5 (exact fractions).
For: the number at 24 added in (iii); from how many cells the term of the pattern 5 comes; the loss without Lemma 3 (d)."""
import sys
from fractions import Fraction as F
from math import comb, prod
from functools import lru_cache


@lru_cache(None)
def c(r):
    if r == 0:
        return F(1)
    return F(comb(r, r // 2), 2 ** r)


def Pn(n, u):
    if (n + u) % 2 or abs(u) > n:
        return F(0)
    return F(comb(n, (n + u) // 2), 2 ** n)


def G_of(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat)


def omega(pat, k, e7=True):
    if len(pat) == 1:
        p, j = pat[0]
        w = F(1, 2 ** (k - 1)) * F(1, 4 ** (p - 2))
        if pat == ((5, 1),):
            w = min(w, F(257, 32768))
        if pat == ((7, 1),) and e7:
            w = min(w, F(4097, 8388608))
        return w
    return F(1, 2 ** (k - 1)) * F(1, 2 ** sum(p - 2 for p, j in pat))


LIST = [((5, 1),), ((7, 1),), ((5, 2),), ((5, 1), (7, 1)), ((5, 3),), ((5, 2), (7, 1)), ((5, 1), (11, 1)), ((11, 1),),
        ((7, 2),), ((5, 1), (7, 2)), ((5, 1), (13, 1)), ((7, 1), (11, 1)), ((5, 4),), ((5, 3), (7, 1)), ((13, 1),),
        ((5, 1), (7, 1), (11, 1)), ((5, 2), (11, 1)), ((5, 2), (7, 2))]
BASE = sum(omega(p, G_of(p), e7=False) for p in LIST)
RHO = (F(14671, 10 ** 6) - BASE) / 2


def t3(m, pat, k, N, with_d=True):
    g = prod(p for p, j in pat)
    ph = prod(p - 1 for p, j in pat)
    s = sum(p - 2 for p, j in pat)
    ch = c(-(-m // N))
    cl = -((-N * ph) // g)
    v = min(ch * omega(pat, k), ch * F(2) ** (1 - cl))
    if with_d:
        E = max(cl, k + s)
        A = -((-ph * m) // g)
        v = min(v, F(1, 2 ** (E - 1)) * c(max(1, A - 2 * (E - 1))))
    return v


def maxN(m, pat, k, with_d=True):
    g = prod(p for p, j in pat)
    ph = prod(p - 1 for p, j in pat)
    P = max(p for p, j in pat)
    best, arg = F(0), None
    for N in range(k - 1 + P, k * g + 1):
        cl = -((-N * ph) // g)
        if F(1, 2 ** cl) < best:      # every later t is at most 2^(-ceil(N phi/g)), which does not rise with N
            break
        v = t3(m, pat, k, N, with_d)
        if v > best:
            best, arg = v, N
    return best, arg


def T(m, pat, with_d=True):
    best, arg = F(0), None
    k = G_of(pat)
    while True:
        if omega(pat, k) / 2 < best:
            break
        v, N = maxN(m, pat, k, with_d)
        if v > best:
            best, arg = v, (k, N)
        k += 1
    return best, arg


def parts(total, n, lo, hi):
    """nonincreasing lists of n even numbers >= lo with the given sum, first at most hi"""
    if n == 1:
        if lo <= total <= hi and total % 2 == 0:
            yield (total,)
        return
    a = min(hi, total - lo * (n - 1))
    a -= a % 2
    while a * n >= total and a >= lo:
        for rest in parts(total - a, n - 1, lo, a):
            yield (a,) + rest
        a -= 2


@lru_cache(None)
def F5(m):
    best, arg = 0, None
    for sizes in parts(m, 5, 2, m):
        v = 0
        for w in range(2, min(sizes) + 1, 2):
            v += 2 * prod(comb(n, (n + w) // 2) for n in sizes)
        if v > best:
            best, arg = v, sizes
    return best, arg


@lru_cache(None)
def Ghat(z):
    best = F(0)
    for sizes in parts(z, 5, 2, z):
        h, rest = sizes[0], sizes[1:]
        v = c(h) * sum(2 * prod(Pn(n, w) for n in rest) for w in range(2, min(rest) + 1, 2))
        if v > best:
            best = v
    return best


def lemma4b(m, k):
    phiA = F(1, 2 ** (k + 5)) * c(max(1, -(-4 * m // 5) - 2 * (k + 5)))
    phiC = c(-(-m // (5 * k))) * (k - 1) * F(1, 2 ** (k - 2)) * F(257, 131072)
    c0 = F(0)
    z = 10
    while z <= m - 2 * (k - 1):
        v = Ghat(z) * F(1, 2 ** (k - 2)) * c(max(1, -(-4 * (m - z) // 5) - 2 * (k - 2)))
        c0 = max(c0, v)
        z += 2
    return max(phiA, c0 + phiC)


def term5_star(m, with_d=True, with_4c=True):
    pat = ((5, 1),)
    best, arg = F(F5(m)[0], 2 ** m), 1
    k = 2
    while True:
        if omega(pat, k) / 2 < best:
            break
        v = min(maxN(m, pat, k, with_d)[0], lemma4b(m, k))
        if k == 2 and with_4c:
            v = min(v, c(m - 9) / 128)
        if v > best:
            best, arg = v, k
        k += 1
    return best, arg


def tau(m, with_d=True):
    return sum(T(m, p, with_d)[0] for p in LIST) + RHO


def tau_star(m, with_d=True):
    return sum(T(m, p, with_d)[0] for p in LIST[1:]) + term5_star(m, with_d)[0] + RHO


print("sum of the base weights of the eighteen: %.9f ; rho = %.9f" % (float(BASE), float(RHO)))
print()
print("  m   tau        tau/c_m    tau*       tau*/c_m   even number                 term of 5 in tau* from k cells")
cells = {}
for m in list(range(24, 62, 2)) + [62, 64, 66, 68, 70, 100]:
    ta, ts = tau(m), tau_star(m)
    k5 = term5_star(m)[1]
    cells.setdefault(k5, []).append(m)
    print("%4d  %.7f  %.6f   %.7f  %.6f   %-27d %d" % (m, float(ta), float(ta / c(m)), float(ts), float(ts / c(m)),
                                                       2 * ((ts * 2 ** (m - 1)).numerator // (ts * 2 ** (m - 1)).denominator), k5))
print("the term of the pattern 5 in tau* comes from k cells at (of the sizes above):", cells)
print()
ts24 = tau_star(24)
print("tau*(24)/c_24 = %.8f ; <= 0.035: %s ; tau*(24) = %.7f ; tau(24)/c_24 = %.6f" % (float(ts24 / c(24)), ts24 <= F(35, 1000) * c(24), float(ts24), float(tau(24) / c(24))))
print("tau*(m) <= 0.035 c_m for m = 24..32:", all(tau_star(m) <= F(35, 1000) * c(m) for m in range(24, 34, 2)),
      "; tau(m) <= 0.035 c_m for m = 34..98:", all(tau(m) <= F(35, 1000) * c(m) for m in range(34, 100, 2)))
print("tau*(m) <= 0.0034766 for m = 34..54:", all(tau_star(m) <= F(34766, 10 ** 7) for m in range(34, 56, 2)),
      "; tau(56) = %.7f <= 0.0034766: %s ; tau*(32) = %.7f" % (float(tau(56)), tau(56) <= F(34766, 10 ** 7), float(tau_star(32))))
print()
print("the terms at m = 40 (unit 1e-6 2^m):")
for p in LIST:
    v, arg = T(40, p)
    print("   %-28s %9.3f at (k, N) = %s" % (p, float(v) * 1e6, arg))
print("   F5(40) =", F5(40), "; term of 5 in tau*(40): %.3f from k = %d" % (float(term5_star(40)[0]) * 1e6, term5_star(40)[1]))
print()
for m in (34, 40):
    d_all = tau_star(m, False) - tau_star(m)
    d57 = T(m, ((5, 1), (7, 1)), False)[0] - T(m, ((5, 1), (7, 1)))[0]
    print("m = %d: tau* without Lemma 3 (d) is larger by %.9f ; of this the pattern {5,7} has %.9f ; the whole at {5,7}: %s ; tau* without (d) = %.7f"
          % (m, float(d_all), float(d57), d_all == d57, float(tau_star(m, False))))
    others = [(p, float(T(m, p, False)[0] - T(m, p)[0])) for p in LIST[1:] if T(m, p, False)[0] != T(m, p)[0]]
    print("     patterns (other than 5) whose term changes:", others, "; term of 5 in tau* changes:", term5_star(m, False)[0] != term5_star(m)[0])
print()
print("without Lemma 3 (d): tau* > 0.0034766 at", [m for m in range(26, 62, 2) if tau_star(m, False) > F(34766, 10 ** 7)])
print("Lemma 3 (d) at the pattern 5, one cell, N = 5, m = 10..18:",
      [str(F(1, 8) * c(max(1, -(-4 * m // 5) - 6))) for m in range(10, 20, 2)])
print("Lemma 3 (d) at {5,7}, one cell, N <= 13 (E = 9), m = 10..30:",
      [str(F(1, 256) * c(max(1, -(-24 * m // 35) - 16))) for m in range(10, 32, 2)])
print("Lemma 3 (d) at {5,7}, one cell, each N from 7 to 35, is constant in m for m = 10..26:",
      all(len({t3(m, ((5, 1), (7, 1)), 1, N) if False else F(1, 2 ** (max(-((-N * 24) // 35), 9) - 1)) * c(max(1, -(-24 * m // 35) - 2 * (max(-((-N * 24) // 35), 9) - 1))) for m in range(10, 28, 2)}) == 1 for N in range(7, 36)))
