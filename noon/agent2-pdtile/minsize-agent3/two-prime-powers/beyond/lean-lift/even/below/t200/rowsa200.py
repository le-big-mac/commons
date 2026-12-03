# rowsa200.py -- function A: the number of a row as ONE formula, written from the clause (Rows) of R's Statement 4
# (even totals) and from the "At most" sentences of (O1) to (O6) of R's Statement 2 with Remark O7 (odd totals).
# G hands out the numbers: G.b(r), G.os(r), G.NP(r) (even r), G.NU(r) (any r; Z(r) + NP(r) for even r).
# opt: dict of switches 'D', 'R4p', 'R6pp', 'O7' (all True in the theorem).
from math import comb


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


def E_sum(x, y, z, least):
    """Sum over s (of the parity of the three sizes), s != 0, |s| >= least, of C(x,(x+s)/2) C(y,(y+s)/2) C(z,(z+s)/2)."""
    assert x % 2 == y % 2 == z % 2
    tot = 0
    lo = min(x, y, z)
    for s in range(-lo, lo + 1):
        if (x + s) % 2 or s == 0 or abs(s) < least:
            continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot


def S_bound(x, y, z, G, opt):
    """The bound for S' of (R4), (R4') and rule D ((D3) of Statement 1); the three pair sizes are even."""
    pxy, pxz, pyz = G.NP(x + y), G.NP(x + z), G.NP(y + z)
    tX, tY, tZ = pxy * pxz // 2, pxy * pyz // 2, pxz * pyz // 2
    uX = min(tX, pxy * M(z), pxz * M(y))
    uY = min(tY, pxy * M(z), pyz * M(x))
    uZ = min(tZ, pxz * M(y), pyz * M(x))
    best = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ))
    if opt['R4p']:
        best = min(best, tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    if opt['D']:
        best = min(best, uX + uY + uZ + min(pxy * 2 ** z, pxz * 2 ** y, pyz * 2 ** x))
    return best


def II_mixed(x, y, z, G, opt):
    """X of one parity, Y and Z of the other: the smaller of (R6) and (R6'')."""
    r6 = min(G.NU(x + y) * min(G.NU(x + z) // 2, M(z) + G.NP(y + z) // 2, 2 ** z),
             G.NU(x + z) * min(G.NU(x + y) // 2, M(y) + G.NP(y + z) // 2, 2 ** y))
    if opt['R6pp']:
        r6 = min(r6, min(G.NU(x + y) * M(z), G.NU(x + z) * M(y)) + G.NP(y + z) * 2 ** x)
    return r6


def PP(a, c, G):
    Oa, Oc = G.b(a), G.b(c)
    oa, oc = min(G.os(a), Oa), min(G.os(c), Oc)
    return (2 * Oa * Oc - (Oa - oa) * (Oc - oc)) // 2          # the whole expression rounded down


def even_row(split, G, opt):
    """split: the class sizes in falling order, an even total. Returns the row's number (bad signings outside F_0)."""
    m = sum(split)
    assert m % 2 == 0
    N = G.NP(m)
    if len(split) == 1 or (len(split) == 2 and split[1] == 1):
        return N
    if len(split) == 2:
        a, c = split
        if a % 2 == 0:
            return N + G.b(a) * G.b(c) - Z(a) * Z(c)
        return N + PP(a, c, G)
    a, c, e = split
    if e == 1:
        return N + 2 * (G.NU(a + 1) // 2) * (G.NU(c + 1) // 2)
    if a % 2 == 0 and c % 2 == 0 and e % 2 == 0:
        return (N + E_sum(a, c, e, 2) + S_bound(a, c, e, G, opt)
                + G.b(a) * G.b(c) * G.b(e) - Z(a) * Z(c) * Z(e))
    x = [t for t in split if t % 2 == 0]
    yz = [t for t in split if t % 2 == 1]
    assert len(x) == 1 and len(yz) == 2
    x = x[0]
    y, z = yz
    return (N + II_mixed(x, y, z, G, opt) + Z(x) * PP(y, z, G) + (G.b(x) - Z(x)) * G.b(y) * G.b(z))


def odd_row(split, G, opt):
    """split: the class sizes in falling order, an odd total. Returns (row's number, number of (O6))."""
    r = sum(split)
    assert r % 2 == 1
    N = G.NU(r)
    if len(split) == 1 or (len(split) == 2 and split[1] == 1):
        return N, N
    if len(split) == 2:
        a, c = split
        row = N + G.b(a) * G.b(c)
        ev, od = (a, c) if a % 2 == 0 else (c, a)
        if opt['O7'] and ev in (2, 4):
            return row, N + G.b(ev) * G.os(od)
        return row, row
    a, c, e = split
    if e == 1:
        r5 = 2 * (G.NU(a + 1) // 2) * (G.NU(c + 1) // 2)
        if a % 2 == 1:
            Eall = E_sum(a, c, 1, 1)
            S = S_bound(a, c, 1, G, opt)
            return N + min(Eall + S, r5), N + min(S, r5 - 2 * comb(a, (a + 1) // 2) * comb(c, (c + 1) // 2))
        row = N + min(r5, II_mixed(1, a, c, G, opt))
        return row, row
    if a % 2 == 1 and c % 2 == 1 and e % 2 == 1:
        S = S_bound(a, c, e, G, opt)
        III = G.b(a) * G.b(c) * G.b(e)
        return N + E_sum(a, c, e, 1) + S + III, N + E_sum(a, c, e, 3) + S + III
    x = [t for t in split if t % 2 == 1]
    yz = [t for t in split if t % 2 == 0]
    assert len(x) == 1 and len(yz) == 2
    x = x[0]
    y, z = yz
    row = N + II_mixed(x, y, z, G, opt) + G.b(x) * G.b(y) * G.b(z)
    return row, row
