# Referee's own tools, written from the definitions (brief-kconst.md and one/result.md), not from the author's code.
# A decoration D is a list of residues modulo L (a multiset).  Exact integer arithmetic throughout.
# The signings are listed by the vector of signed sums at the distinct residues, with binomial weights
# (so pairs and fours are cheap); Q_eps(zeta_d) is the remainder of the signed mask modulo Phi_d.
import numpy as np
from fractions import Fraction as Fr
from math import comb
from functools import lru_cache
from collections import Counter, defaultdict


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


@lru_cache(None)
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def rad(n):
    g = 1
    for p in factor(n):
        g *= p
    return g


def polydiv(a, b):
    a = list(a)
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    assert not any(a), "inexact division"
    return q


@lru_cache(None)
def cyclo(n):
    num = [-1] + [0] * (n - 1) + [1]
    for d in divisors(n):
        if d < n:
            num = polydiv(num, cyclo(d))
    return tuple(num)


@lru_cache(None)
def redtab(d):
    """row b = coefficients of X^b modulo Phi_d (b = 0..d-1)"""
    phi = cyclo(d)
    m = len(phi) - 1
    T = np.zeros((d, m), dtype=np.int64)
    cur = [0] * m
    cur[0] = 1
    for b in range(d):
        T[b] = cur
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for j in range(m):
                cur[j] -= top * phi[j]
    return T


def states(mults):
    S = np.zeros((1, 0), dtype=np.int64)
    W = np.ones(1, dtype=np.int64)
    for n in mults:
        vals = np.arange(-n, n + 1, 2, dtype=np.int64)
        wts = np.array([comb(n, k) for k in range(n + 1)], dtype=np.int64)
        N = len(S)
        S = np.concatenate([np.repeat(S, len(vals), axis=0), np.tile(vals, N)[:, None]], axis=1)
        W = np.repeat(W, len(vals)) * np.tile(wts, N)
    return S, W


def signings(L, D):
    """returns r, tot, W, ex[d], val[d] for every d | L (ex: Q(zeta_d) is an integer; val = v_d = -Q(zeta_d))"""
    r = len(D)
    cnt = Counter(b % L for b in D)
    res = sorted(cnt)
    S, W = states([cnt[b] for b in res])
    ex, val = {}, {}
    for d in divisors(L):
        T = redtab(d)[[b % d for b in res]] if res else np.zeros((0, redtab(d).shape[1]), dtype=np.int64)
        M = S @ T
        ex[d] = ~np.any(M[:, 1:] != 0, axis=1)
        val[d] = -M[:, 0]
    return r, 2 ** r, W, ex, val


def measure(L, D):
    """for every d | L, d > 1: counts (out of 2^r) of: v_d exists; v_d new at d; new and = r mod 2;
    credited to d (met at d and at no smaller divisor, 1 included) with the parity of r, and with the other parity."""
    r, tot, W, ex, val = signings(L, D)
    out = {}
    divs = divisors(L)
    ksame = tot
    kother = 0
    for d in divs:
        if d == 1:
            continue
        e = ex[d]
        v = val[d]
        new = e.copy()
        for p in factor(d):
            dd = d // p
            new &= ~(ex[dd] & (val[dd] == v))
        same = ((v - r) % 2 == 0)
        cred = e.copy()
        for dd in divs:
            if dd < d:
                cred &= ~(ex[dd] & (val[dd] == v))
        c_ex = int(W[e].sum())
        c_new = int(W[new].sum())
        c_new_same = int(W[new & same].sum())
        c_ex_same = int(W[e & same].sum())
        c_cs = int(W[cred & same].sum())
        c_co = int(W[cred & ~same].sum())
        ksame += c_cs
        kother += c_co
        out[d] = dict(ex=c_ex, new=c_new, new_same=c_new_same, ex_same=c_ex_same, cred_same=c_cs, cred_other=c_co)
    return r, tot, out, Fr(ksame, tot), Fr(kother, tot)


# ---------------------------------------------------------------- structure of B = D with one 0

def vp(n, p):
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


def live_levels(L, B, p):
    a = vp(L, p)
    out = []
    for i in range(1, a + 1):
        cl = defaultdict(set)
        for b in B:
            cl[b % p ** (i - 1)].add(b % p ** i)
        if any(len(s) == p for s in cl.values()):
            out.append(i)
    return out


def structure(L, D):
    """for B = D + [0]: live levels of each prime; for every d > 1: number of cells, fully live or not, ranks."""
    B = [b % L for b in D] + [0]
    f = factor(L)
    live = {p: live_levels(L, B, p) for p in f}
    info = {}
    for d in divisors(L):
        if d == 1:
            continue
        g = rad(d)
        d0 = d // g
        cells = defaultdict(list)
        for b in B:
            cells[b % d0].append(b % d)
        k = len(cells)
        full = True
        for p in factor(d):
            okp = False
            for c, els in cells.items():
                if len({((b - c) // d0) % p for b in els}) == p:
                    okp = True
                    break
            if not okp:
                full = False
                break
        pat = None
        if full:
            pat = {}
            for p in factor(d):
                lv = vp(d, p)
                assert lv in live[p], (L, D, d, p)
                pat[p] = live[p].index(lv) + 1
        info[d] = dict(k=k, full=full, pat=pat)
    return live, info


def Gof(pat):
    return max(1 + (j - 1) * (p - 1) for p, j in pat.items())


def base_weight(pat):
    G = Gof(pat)
    if len(pat) == 1:
        (p, j), = pat.items()
        if (p, j) == (3, 1):
            return Fr(17, 128)
        if (p, j) == (5, 1):
            return Fr(257, 32768)
        return Fr(1, 2 ** (G - 1) * 4 ** (p - 2))
    w = Fr(1, 2 ** (G - 1))
    for p in pat:
        w /= 2 ** (p - 2)
    return w


def cc(n):
    return Fr(comb(n, n // 2), 2 ** n)


def shape_weight(pat, shape, n1=None, n2=None):
    """the text's weight of a pattern in a shape ('0', '1a', '1b', '1c'); for '1b' the sub-shapes by (n1, n2)."""
    w = base_weight(pat)
    if shape == '0':
        return w
    if shape == '1a':
        return Fr(0) if pat == {3: 1} else w
    if shape == '1b':
        if pat == {3: 2}:
            w = Fr(17, 512)
        if len(pat) == 2 and pat.get(3) == 1:
            (p,) = [q for q in pat if q != 3]
            if pat[p] == 1:
                w = Fr(5, 4 ** (p - 1))
        if (n1, n2) == (2, 2):
            if pat == {3: 1}:
                w = Fr(1, 8)
            if pat == {3: 1, 5: 1}:
                w = Fr(3, 256)
        elif n1 in (2, 4) and n2 in (2, 4):
            if pat == {3: 1} and (n1, n2) != (4, 4):
                w = Fr(1, 8)
            if len(pat) == 1 and 3 in pat and pat[3] >= 2:
                w = w * 4 * cc(n1) * cc(n2)
        return w
    if shape == '1c':
        if 3 in pat:
            G3 = 1 + 2 * (pat[3] - 1)
            G = max(Gof(pat), G3 + 1)
            if len(pat) == 1:
                return Fr(1, 2 ** (G - 1) * 4)
            w = Fr(1, 2 ** (G - 1))
            for p in pat:
                w /= 2 ** (p - 2)
        return w
    raise ValueError(shape)


def lemmaC_bound(d, k):
    w = Fr(1, 2 ** (k - 1))
    for p in factor(d):
        w /= 2 ** (p - 2)
    return w


def slow_K(L, D):
    """plain check: every signing one by one, the set of integer values, by polynomial remainders in Python integers"""
    r = len(D)
    same = other = 0
    phis = {d: cyclo(d) for d in divisors(L)}
    for mask in range(2 ** r):
        vals = set()
        for d, phi in phis.items():
            m = len(phi) - 1
            pol = [0] * L
            for i, b in enumerate(D):
                pol[b % L] += 1 if (mask >> i) & 1 else -1
            # remainder modulo phi (monic)
            for i in range(L - 1, m - 1, -1):
                c = pol[i]
                if c:
                    for j in range(m + 1):
                        pol[i - m + j] -= c * phi[j]
            if not any(pol[1:m]):
                vals.add(-pol[0])
        for v in vals:
            if (v - r) % 2 == 0:
                same += 1
            else:
                other += 1
    return Fr(same, 2 ** r), Fr(other, 2 ** r)


def measure_full(L, D):
    """measure(), and also x3: the count (out of 2^r, summed over signings) of DISTINCT values of the parity of r,
    other than v_1, that are met at some divisor 3^i, i >= 1  (the quantity of statement (X) of the referee's brief)."""
    r, tot, out, ks, ko = measure(L, D)
    r2, tot2, W, ex, val = signings(L, D)
    x3 = 0
    pw = []
    d = 3
    while L % d == 0:
        pw.append(d)
        d *= 3
    for i, d in enumerate(pw):
        e = ex[d] & (((val[d] - r) % 2) == 0) & (val[d] != val[1])
        for dd in pw[:i]:
            e &= ~(ex[dd] & (val[dd] == val[d]))
        x3 += int(W[e].sum())
    return r, tot, out, ks, ko, x3
