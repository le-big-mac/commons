# Referee: the numbers of T16's Remark N16' recomputed.
# (1) the largest number of signings of m' = 7, 9, 11 elements that are bad at 5^i for one level i:
#     by (F1) with x = 1 these are the signings with five equal subclass sums in every group at level i
#     (a group with fewer than five occupied subclasses: all sums 0).  Maximum over ALL lists of groups.
# (2) the products 2 * prod tau(r_t) * rho(R) over all structures of case (C) of the proof of Lemma N16,
#     with the numbers as returned and with the lowered numbers.
from math import comb
from functools import lru_cache
def p(k, s):
    if abs(s) > k or (k + s) % 2: return 0
    return comb(k, (k + s) // 2)
def parts(n, k, mx=None):
    # partitions of n into at most k positive parts, non-increasing
    if mx is None: mx = n
    if n == 0: yield (); return
    if k == 0: return
    for a in range(min(n, mx), 0, -1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
def gcount(shape):
    if len(shape) < 5:
        c = 1
        for a in shape: c *= p(a, 0)
        return c
    return sum(eval_prod(shape, s) for s in range(-max(shape), max(shape) + 1))
def eval_prod(shape, s):
    c = 1
    for a in shape: c *= p(a, s)
    return c
@lru_cache(None)
def best(m, mxg):
    # largest product over lists of groups (sizes non-increasing, at most mxg) with m elements; returns (count, list)
    if m == 0: return (1, ())
    b = (0, ())
    for g in range(min(m, mxg), 0, -1):
        for sh in parts(g, 5):
            c = gcount(sh)
            if c == 0: continue
            sub = best(m - g, g)
            if c * sub[0] > b[0]: b = (c * sub[0], (sh,) + sub[1])
    return b
for m in (5, 7, 9, 11):
    print("signings of %d elements bad at one power of 5: at most %d, with the groups %s" % (m, best(m, m)[0], best(m, m)[1]))
assert best(7, 7)[0] == 6 and best(9, 9)[0] == 20 and best(11, 11)[0] == 70 and best(5, 5)[0] == 2
tau_ret = {3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 10: 46}
rho_ret = {0: 1, 2: 2, 4: 6, 5: 2, 6: 20, 7: 8, 9: 26}
tau_low = dict(tau_ret); tau_low.update({6: 3, 8: 10, 10: 35})
rho_low = dict(rho_ret); rho_low.update({7: 6, 9: 20})
# rho from the definition, with the numbers of bad signings of a subclass: 2 -> 2, 4 -> 6, 5 -> 2, 6 -> 20, 7 -> (8 | 6), 9 -> (26 | 20), 8 -> 70
def rho_calc(R, n7, n9):
    cnt = {2: 2, 4: 6, 5: 2, 6: 20, 7: n7, 8: 70, 9: n9}
    b = 0
    for pt in parts(R, R) if R else [()]:
        if any(a in (1, 3) for a in pt): continue
        c = 1
        for a in pt: c *= cnt[a]
        b = max(b, c)
    return b
for R in rho_ret:
    assert rho_calc(R, 8, 26) == rho_ret[R], (R, rho_calc(R, 8, 26))
    assert rho_calc(R, 6, 20) == rho_low[R], (R, rho_calc(R, 6, 20))
rows = []
for j in range(0, 6):
    for rs in ([()] if j == 0 else [q for tot in range(3 * j, 17) for q in parts(tot, j) if len(q) == j and min(q) >= 3]):
        G = 7 - j + sum(rs); R = 16 - G
        if R < 0 or R in (1, 3): continue
        if any(r not in tau_ret for r in rs): raise SystemExit("a size without a number: %s" % (rs,))
        a = 2 * rho_ret[R]; b = 2 * rho_low[R]
        for r in rs: a *= tau_ret[r]; b *= tau_low[r]
        rows.append((rs, R, a, b))
print("structures of case (C):", len(rows))
for rs, R, a, b in rows: print("  sizes >= 3:", rs, " outside:", R, " as returned:", a, " lowered:", b, "  CHANGED" if a != b else "")
print("largest as returned:", max(r[2] for r in rows), "; largest lowered:", max(r[3] for r in rows))
print("as returned above 74:", [(r[0], r[2]) for r in rows if r[2] > 74])
assert len(rows) == 19 and max(r[2] for r in rows) == 92 and max(r[3] for r in rows) == 70
assert sum(1 for r in rows if r[2] != r[3]) == 9
print("ASSERTED: nineteen structures; 92 as returned; 70 lowered; nine structures change; 16 + 70 + 8 + 2 =", 16 + 70 + 8 + 2)
