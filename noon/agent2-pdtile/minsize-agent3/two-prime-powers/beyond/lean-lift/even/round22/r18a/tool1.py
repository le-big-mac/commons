"""R18a: Tool 1 (T18's) for twenty-two elements, all structures of one level of 5 (no counting of signings).
A structure: full groups G_1..G_k (each five sizes >= 1 of one parity) and R other elements.  Tool 1's number for the
signings outside F_0 bad at 5^i:  Z(R) * sum over (s_1..s_k), sum s_j != 0, of prod_j prod_t C(r_jt, (r_jt + s_j)/2),
with Z(R) = C(R, R/2) for even R and 0 for odd R.
ASSERTS: the number is above 3600 only for (a) one full group of all twenty-two elements with five even sizes (the ten
heavy lists), (b) ((4,4,4,4,4); 2) with 4100, (c) ((6,4,4,4,2); 2) with 3840; and that 3600 occurs (at ((6,6,4,2,2); 2))."""
from math import comb
from itertools import product, combinations_with_replacement

M = 22


def lists(total, parts, mx):
    if parts == 0:
        if total == 0: yield ()
        return
    for a in range(min(mx, total - (parts - 1)), 0, -1):
        for rest in lists(total - a, parts - 1, a):
            yield (a,) + rest


groups = []   # (sizes, total, {s: number of patterns with five equal sums s})
for tot in range(5, M + 1):
    for s in lists(tot, 5, tot):
        if len({x % 2 for x in s}) != 1: continue
        d = {}
        for c in range(-min(s), min(s) + 1):
            if (c - s[0]) % 2: continue
            d[c] = 1
            for x in s: d[c] *= comb(x, (x + c) // 2)
        groups.append((s, tot, d))


def Z(R):
    return comb(R, R // 2) if R % 2 == 0 else 0


def number(gs, R):
    tot = 0
    for ss in product(*[list(g[2].items()) for g in gs]):
        if sum(c for c, _ in ss) == 0: continue
        p = 1
        for _, w in ss: p *= w
        tot += p
    return tot * Z(R)


big = []; n_struct = 0
for k in range(1, 5):
    for gs in combinations_with_replacement(groups, k):
        t = sum(g[1] for g in gs)
        if t > M: continue
        n_struct += 1
        v = number(gs, M - t)
        if v >= 3600: big.append((v, [g[0] for g in gs], M - t))
big.sort(reverse=True)
print('structures of one level: %d; those with Tool 1\'s number at least 3600:' % n_struct)
for v, gs, R in big: print('  %d  full groups %s, %d other elements' % (v, gs, R))
heavy = {(6, 4, 4, 4, 4), (6, 6, 4, 4, 2), (8, 4, 4, 4, 2), (6, 6, 6, 2, 2), (8, 6, 4, 2, 2), (10, 4, 4, 2, 2), (12, 4, 2, 2, 2), (10, 6, 2, 2, 2), (8, 8, 2, 2, 2), (14, 2, 2, 2, 2)}
above = [(v, gs, R) for v, gs, R in big if v > 3600]
nonheavy = [(v, gs, R) for v, gs, R in above if not (len(gs) == 1 and R == 0 and gs[0] in heavy)]
assert sorted(nonheavy, reverse=True) == [(4100, [(4, 4, 4, 4, 4)], 2), (3840, [(6, 4, 4, 4, 2)], 2)], nonheavy
assert {gs[0] for v, gs, R in above if len(gs) == 1 and R == 0} == heavy
assert (3600, [(6, 6, 4, 2, 2)], 2) in big
# the numbers of the ten heavy lists as N22's Lemma C22 (5) has them
want = {(6, 4, 4, 4, 4): 7692, (6, 6, 4, 4, 2): 7200, (8, 4, 4, 4, 2): 7168, (6, 6, 6, 2, 2): 6750, (8, 6, 4, 2, 2): 6720, (10, 4, 4, 2, 2): 6720,
        (12, 4, 2, 2, 2): 6336, (10, 6, 2, 2, 2): 6300, (8, 8, 2, 2, 2): 6272, (14, 2, 2, 2, 2): 6006}
got = {gs[0]: v for v, gs, R in above if len(gs) == 1 and R == 0}
assert got == want, got
# the structure (5,5,4,4,4): both parities, no signing at its own level; two full groups (1^5), (1^5) and twelve others: 2 * Z(12)
assert number([g for g in groups if g[0] == (1, 1, 1, 1, 1)] * 2, 12) == 1848 and Z(17) == 0
assert 3600 + 3466 + 330 + 92 + 8 + 2 == 7498 and 4100 + 514 == 4614 and 1848 + 3466 + 432 == 5746
assert 87516 + 4 * 8528 + 2180 + 7498 == 131306
print('asserted: above 3600 only the ten heavy lists (their ten numbers as in N22), ((4,4,4,4,4); 2) = 4100, ((6,4,4,4,2); 2) = 3840')
