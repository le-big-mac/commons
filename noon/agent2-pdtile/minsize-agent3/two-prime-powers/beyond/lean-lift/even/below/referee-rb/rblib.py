# Referee RB: numbers, rules as formulas, U(m).  Written from the text's statements and T24's "Given";
# shares nothing with the author's programs (not opened before these runs).
from math import comb
from fractions import Fraction

# ---- numbers of T24's "Given" (copied from its line "Given") ----
Bv = dict(zip(range(1, 24), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394,
                             57604, 65526, 219190, 248462, 836930, 947100]))
NPv = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NUo = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
OSv = {3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 15344, 19: 57346, 21: 248462}


def Zf(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


class Nums:
    """numbers for the classes: b, NP (even), NU (odd); NU(even) = Z + NP; P = NP even / NU odd"""

    def __init__(self, b=None, NP=None, NUodd=None):
        self.b = dict(Bv if b is None else b)
        self.NPd = dict(NPv if NP is None else NP)
        self.NUd = dict(NUo if NUodd is None else NUodd)
        self.NPd.setdefault(0, 0)

    def NP(self, r):
        return self.NPd[r]

    def NU(self, r):
        return self.NUd[r] if r % 2 else Zf(r) + self.NPd[r]

    def P(self, r):
        return self.NUd[r] if r % 2 else self.NPd[r]


def Ecount(sizes, lo=None):
    """sum over s (same parity as the sizes; s != 0 for even sizes) of prod C(c,(c+s)/2); lo: only |s| >= lo"""
    par = sizes[0] % 2
    tot = 0
    for s in range(-min(sizes), min(sizes) + 1):
        if (s - par) % 2:
            continue
        if par == 0 and s == 0:
            continue
        if lo is not None and abs(s) < lo:
            continue
        pr = 1
        for c in sizes:
            pr *= comb(c, (c + s) // 2)
        tot += pr
    return tot


def sprime_terms(c, p):
    """c = (x,y,z); p = dict {(0,1):P(x+y), (0,2):P(x+z), (1,2):P(y+z)} -> t, u, delta"""
    x, y, z = c
    pxy, pxz, pyz = p[(0, 1)], p[(0, 2)], p[(1, 2)]
    t = [Fraction(pxy * pxz, 2), Fraction(pxy * pyz, 2), Fraction(pxz * pyz, 2)]
    u = [min(t[0], pxy * M(z), pxz * M(y)),
         min(t[1], pxy * M(z), pyz * M(x)),
         min(t[2], pxz * M(y), pyz * M(x))]
    delta = min(pxy * 2 ** z, pxz * 2 ** y, pyz * 2 ** x)
    return t, u, delta


def sprime_bound(c, p, useD=True):
    t, u, delta = sprime_terms(c, p)
    mt = min(t)
    second = sum(u) + (min(mt, delta) if useD else mt)
    return min(sum(t), second, t[0] + u[1] + u[2], t[1] + u[0] + u[2], t[2] + u[0] + u[1])


def ptab(c, nums):
    x, y, z = c
    return {(0, 1): nums.P(x + y), (0, 2): nums.P(x + z), (1, 2): nums.P(y + z)}


def r5(a, c, nums):
    return 2 * (nums.NU(a + 1) // 2) * (nums.NU(c + 1) // 2)


def r6pair(x, y, z, nums):
    """(R6), (R6'') for X of the other parity, sizes x; y, z"""
    def one(y, z):
        return nums.NU(x + y) * min(nums.NU(x + z) // 2, M(z) + nums.NP(y + z) // 2, 2 ** z)
    R6 = min(one(y, z), one(z, y))
    R6pp = min(nums.NU(x + y) * M(z), nums.NU(x + z) * M(y)) + nums.NP(y + z) * 2 ** x
    return R6, R6pp


def odd_row(sizes, nums, NUm, useD=True, parts=False):
    """the row's number of Statement 2 for an odd total; sizes sorted descending, nonzero"""
    m = sum(sizes)
    assert m % 2 == 1
    k = len(sizes)
    if k == 1 or (k == 2 and sizes[1] == 1):
        return NUm
    if k == 2:
        return NUm + nums.b[sizes[0]] * nums.b[sizes[1]]
    x, y, z = sizes
    III = nums.b[x] * nums.b[y] * nums.b[z]
    nodd = sum(1 for c in sizes if c % 2)
    cands = []
    if nodd == 3:
        cands.append(Ecount(sizes) + sprime_bound(sizes, ptab(sizes, nums), useD) + III)
    else:
        o = [c for c in sizes if c % 2][0]
        ev = [c for c in sizes if c % 2 == 0]
        R6, R6pp = r6pair(o, ev[0], ev[1], nums)
        cands.append(min(R6, R6pp) + III)
    if 1 in sizes:
        rest = list(sizes)
        rest.remove(1)
        cands.append(r5(rest[0], rest[1], nums))
    return NUm + min(cands)


def odd_os_row(sizes, nums, NUm, useD=True, o7=None):
    """(O6); o7: dict of os numbers for Remark O7 (None: not used)"""
    k = len(sizes)
    if k == 1 or (k == 2 and sizes[1] == 1):
        return NUm
    if k == 2:
        a, c = sizes
        full = NUm + nums.b[a] * nums.b[c]
        if o7 is not None:
            for (aa, cc) in ((a, c), (c, a)):
                if cc in (2, 4) and aa % 2 == 1 and aa in o7:
                    full = min(full, NUm + nums.b[cc] * o7[aa])
        return full
    nodd = sum(1 for c in sizes if c % 2)
    if nodd == 1:
        return odd_row(sizes, nums, NUm, useD)
    x, y, z = sizes
    sb = sprime_bound(sizes, ptab(sizes, nums), useD)
    if 1 in sizes:
        rest = list(sizes)
        rest.remove(1)
        a, c = rest
        alt = r5(a, c, nums) - 2 * comb(a, (a + 1) // 2) * comb(c, (c + 1) // 2)
        return NUm + min(sb, alt)
    return NUm + Ecount(sizes, lo=3) + sb + nums.b[x] * nums.b[y] * nums.b[z]


def splits(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        c = m - a
        if c <= a:
            out.append((a, c))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            e = m - a - c
            if 1 <= e <= c:
                out.append((a, c, e))
    return out


# ---- U(m) of Statement 3 ----
def primes_upto(N):
    return [p for p in range(2, N + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def cstar(r):
    return Fraction(M(r), 2 ** r) if r >= 1 else Fraction(1, 2)


def U_of(m):
    ps = [p for p in primes_upto(m) if p >= 5]
    tot = Fraction(0)
    npat = 0

    def rec(i, chosen):
        nonlocal tot, npat
        if i == len(ps):
            if not chosen:
                return
            q = max(p for p, j in chosen)
            s = max((j - 1) * (p - 1) for p, j in chosen)
            need = q + 2 * s
            if len(chosen) >= 2 and s == 0:
                need = q + 1
            if need > m:
                return
            kap = s + q - 1
            if len(chosen) >= 2:
                kap += 1
            tot += Fraction(2, 2 ** kap) * cstar(m - 2 * kap + 2)
            npat += 1
            return
        rec(i + 1, chosen)
        p = ps[i]
        j = 1
        while p + 2 * (j - 1) * (p - 1) <= m:
            rec(i + 1, chosen + [(p, j)])
            j += 1

    rec(0, [])
    return (2 ** m * tot.numerator) // tot.denominator, npat, tot
