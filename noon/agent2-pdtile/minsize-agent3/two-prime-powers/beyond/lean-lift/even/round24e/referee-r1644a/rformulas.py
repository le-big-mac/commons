# the text's formulas, written from its definitions (part 1, "Three numbers defined by formulas")
from math import comb
from itertools import product
def Cb(n, k2):
    if k2 % 2: return 0
    k = k2 // 2
    if k < 0 or k > n: return 0
    return comb(n, k)
def Zc(r): return comb(r, r // 2) if r % 2 == 0 else 0
def nt(c, yt, zt, u):
    return sum(Cb(c, c + u + tau) * Cb(yt, yt + tau) * Cb(zt, zt + tau) for tau in range(-4, 5))
def n0(c, yt, zt, u):
    return Cb(c, c + u) * Zc(yt) * Zc(zt)
def Fparts(s, y, z):
    """(sum_u prod n_t, sum_u prod n0_t), u != 0"""
    tot = tot0 = 0
    for u in range(-16, 17):
        if u == 0: continue
        p = 1; p0 = 1
        for t in range(5):
            c = s[t] - y[t] - z[t]
            p *= nt(c, y[t], z[t], u); p0 *= n0(c, y[t], z[t], u)
        tot += p; tot0 += p0
    return tot, tot0
def F(s, y, z):
    a, b = Fparts(s, y, z); return a - b
def even_proper(s, z): return all(z[t] % 2 == 0 and z[t] < s[t] for t in range(5))
def K1(a):
    opts = []
    for at in a:
        opts.append([(2 * k - at, comb(at, k)) for k in range(at + 1) if (2 * k - at) % 5 == 0])
    tot = 0
    for combo in product(*opts):
        if sum(x[0] for x in combo) != 0:
            p = 1
            for x in combo: p *= x[1]
            tot += p
    return tot
def div5(r): return sum(comb(r, k) for k in range(r + 1) if (2 * k - r) % 5 == 0 and 2 * k != r)
NPR = {5: 2, 7: 8, 9: 26, 10: 2, 12: 8, 14: 34, 16: 136}
def p_of(r):
    if r <= 4 or r in (6, 8): return 0
    if r in NPR: return min(NPR[r], div5(r))
    return div5(r)
def K2(a):
    p = 1; q = 1
    for at in a: p *= Zc(at) + p_of(at); q *= Zc(at)
    return p - q
def K(a): return min(K1(a), K2(a))
def nb(a):
    if tuple(sorted(a, reverse=True)) in ((16,1,1,1,1), (11,6,1,1,1)): return 1052
    return min(1906, K(a) + 882)
def t_of(a):
    sa = tuple(sorted(a, reverse=True))
    return {(10,4,2,2,2): 96, (12,2,2,2,2): 130}.get(sa, 0)
N24 = {(6,6,4,4,4):30928,(8,4,4,4,4):30784,(10,4,4,4,2):29800,(6,6,6,4,2):29056,(8,6,4,4,2):28936,(12,4,4,2,2):28552,(10,6,4,2,2):28216,(14,4,2,2,2):27616,(8,6,6,2,2):27256,(8,8,4,2,2):27144,(12,6,2,2,2):27096,(16,2,2,2,2):26984,(10,8,2,2,2):26696}
