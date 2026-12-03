# rowsa26.py : FUNCTION A.  The number of a row as ONE formula, read off
#   - for an even number of elements: the clause (Rows) of R's Statement 4 (with (Cover) for which sentence applies),
#   - for an odd number of elements: the "At most ..." sentences of (O1) to (O5) of R's Statement 2, and (O6) with Remark O7.
# Written apart from rowsb26.py (which forms each term from the single rules); the two are compared row by row.
# All numbers are Python integers.  env gives: b(r), NP(r) (r even), NU(r) (r odd: the table's; r even: Z + NP), os(r), O(r).
from math import comb
from itertools import permutations


class Opt:
    """which of the finer rules are used (all True in the table; switched off one at a time for part (D))"""
    def __init__(self, D=True, R4p=True, R6pp=True, O7=True, D4=False):
        self.D, self.R4p, self.R6pp, self.O7, self.D4 = D, R4p, R6pp, O7, D4


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def M(r):
    return comb(r, r // 2)


def P(env, r):
    return env.NP(r) if r % 2 == 0 else env.NU(r)


def equal_sums(sizes, smin):
    """number of signings with three equal class sums s, |s| >= smin (s of the classes' parity)"""
    x, y, z = sizes
    tot = 0
    for s in range(-min(sizes), min(sizes) + 1):
        if (s - x) % 2 or abs(s) < smin:
            continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot


def s_prime(env, sizes, opt):
    """the bound for S' of (D3) / (R4), (R4') for three classes of one parity"""
    t, u = {}, {}
    for c, a, bq in permutations(range(3)):
        if a > bq:
            continue
        C, A, B = sizes[c], sizes[a], sizes[bq]
        t[c] = (P(env, C + A) * P(env, C + B)) // 2
        u[c] = min(t[c], P(env, C + A) * M(B), P(env, C + B) * M(A))
    cands = [t[0] + t[1] + t[2], u[0] + u[1] + u[2] + min(t.values())]
    if opt.R4p:
        cands += [t[c] + sum(u[k] for k in range(3) if k != c) for c in range(3)]
    if opt.D:
        x, y, z = sizes
        delta = min(P(env, x + y) * 2 ** z, P(env, x + z) * 2 ** y, P(env, y + z) * 2 ** x)
        cands.append(u[0] + u[1] + u[2] + delta)
    return min(cands)


def mixed_II(env, x, y, z, opt):
    """(R6), (R6'') : x is the class whose parity differs from that of y and z"""
    def order(y, z):
        return env.NU(x + y) * min(env.NU(x + z) // 2, M(z) + env.NP(y + z) // 2, 2 ** z)
    r6 = min(order(y, z), order(z, y))
    if not opt.R6pp:
        return r6
    ne = env.NP(y + z) * 2 ** x
    if opt.D4:
        ne = min(ne, env.NU(x + y) * 2 ** z, env.NU(x + z) * 2 ** y)
    return min(r6, min(env.NU(x + y) * M(z), env.NU(x + z) * M(y)) + ne)


def PP(env, a, c):
    Oa, Oc = env.O(a), env.O(c)
    oa, oc = min(env.os(a), Oa), min(env.os(c), Oc)
    return (2 * Oa * Oc - (Oa - oa) * (Oc - oc)) // 2


def r5(env, a, c):
    return 2 * (env.NU(a + 1) // 2) * (env.NU(c + 1) // 2)


def even_sentence(m, split):
    """which sentences of (Cover) hold for the split: a list of their numbers 1..6"""
    k = len(split)
    odd = [r for r in split if r % 2]
    hits = []
    if split == (m,) or split == (m - 1, 1):
        hits.append(1)
    if k == 2 and not odd:
        hits.append(2)
    if k == 2 and len(odd) == 2 and min(split) >= 3:
        hits.append(3)
    if k == 3 and not odd:
        hits.append(4)
    if k == 3 and 1 in split:
        hits.append(5)
    if k == 3 and len(odd) == 2 and min(odd) >= 3:
        hits.append(6)
    return hits


def even_row(env, m, split, opt):
    """bad signings outside F_0, by (Rows)"""
    hits = even_sentence(m, split)
    assert len(hits) == 1, (m, split, hits)
    h = hits[0]
    if h == 1:
        return env.NP(m)
    if h == 2:
        a, c = split
        return env.NP(m) + (Z(a) + env.O(a)) * (Z(c) + env.O(c)) - Z(a) * Z(c)
    if h == 3:
        a, c = split
        return env.NP(m) + PP(env, a, c)
    if h == 4:
        x, y, z = split
        r2 = (Z(x) + env.O(x)) * (Z(y) + env.O(y)) * (Z(z) + env.O(z)) - Z(x) * Z(y) * Z(z)
        return env.NP(m) + equal_sums(split, 2) + s_prime(env, split, opt) + r2
    if h == 5:
        a, c = [r for r in split if r != 1] if split.count(1) == 1 else (split[0], 1)
        return env.NP(m) + r5(env, a, c)
    x = [r for r in split if r % 2 == 0][0]
    y, z = [r for r in split if r % 2]
    return env.NP(m) + mixed_II(env, x, y, z, opt) + Z(x) * PP(env, y, z) + env.O(x) * env.O(y) * env.O(z)


def odd_sentence(m, split):
    """the like for odd m: 1 = (O1), 2 = (O2), 3 = (O3) with no class of one element,
    4 = (O4) with x >= 3, 5 = (O5) (a class of one element)"""
    k = len(split)
    odd = [r for r in split if r % 2]
    hits = []
    if split == (m,) or split == (m - 1, 1):
        hits.append(1)
    if k == 2 and min(split) >= 2:
        hits.append(2)
    if k == 3 and len(odd) == 3 and min(split) >= 3:
        hits.append(3)
    if k == 3 and len(odd) == 1 and odd[0] >= 3:
        hits.append(4)
    if k == 3 and 1 in split:
        hits.append(5)
    return hits


def odd_row(env, m, split, opt):
    """all bad signings, by Statement 2"""
    hits = odd_sentence(m, split)
    assert len(hits) == 1, (m, split, hits)
    h = hits[0]
    if h == 1:
        return env.NU(m)
    if h == 2:
        return env.NU(m) + env.b(split[0]) * env.b(split[1])
    if h == 3:
        x, y, z = split
        return env.NU(m) + equal_sums(split, 1) + s_prime(env, split, opt) + env.b(x) * env.b(y) * env.b(z)
    if h == 4:
        x = [r for r in split if r % 2][0]
        y, z = [r for r in split if r % 2 == 0]
        return env.NU(m) + mixed_II(env, x, y, z, opt) + env.b(x) * env.b(y) * env.b(z)
    a, c = [r for r in split if r != 1] if split.count(1) == 1 else (split[0], 1)
    if a % 2:      # a, c odd: (O3) holds as well, the smaller number may be taken
        return env.NU(m) + min(r5(env, a, c), equal_sums(split, 1) + s_prime(env, split, opt))
    return env.NU(m) + min(r5(env, a, c), mixed_II(env, 1, a, c, opt))   # a, c even: (O4) holds as well (x = 1)


def odd_os_row(env, m, split, opt):
    """bad signings with a sum other than +-3, by (O6); with Remark O7 if opt.O7"""
    h = odd_sentence(m, split)[0]
    if h == 2 and opt.O7:
        a, c = (split[0], split[1]) if split[0] % 2 else (split[1], split[0])   # a odd, c even
        if c in (2, 4):
            return env.NU(m) + env.b(c) * min(env.os(a), env.b(a))
    if h == 3:
        x, y, z = split
        return env.NU(m) + equal_sums(split, 3) + s_prime(env, split, opt) + env.b(x) * env.b(y) * env.b(z)
    if h == 5:
        a, c = [r for r in split if r != 1] if split.count(1) == 1 else (split[0], 1)
        if a % 2:
            return env.NU(m) + min(s_prime(env, split, opt),
                                   r5(env, a, c) - 2 * comb(a, (a + 1) // 2) * comb(c, (c + 1) // 2))
    return odd_row(env, m, split, opt)
