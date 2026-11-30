# Referee's own tables for the two counting tools of part 2, written from the text's description of the tools and from
# the quoted statements (not from tables17.py).
from math import comb
from itertools import combinations_with_replacement
from functools import lru_cache

# largest number of signings of r elements bad at some power of 5 (1 included), as the quoted statements give it:
# (8.2) 2; (8.3) 0; (8.4) sum 0: 6; (8.5) equal signs: 2; (8.6) sum 0: 20; A7: 6; (8.8) sum 0: 70; A9: 20;
# Lemma N: 252 + 2; A11: 70; N12: 924 + 8
P5MAX = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932}
# largest number of signings of r elements bad at some e prime to 3: (8.7) 8 of 128 for seven
NMAX = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70}


def partitions(s, k, least=1, most=None):
    """partitions of s into exactly k parts, each at least `least`, non-increasing"""
    if most is None:
        most = s
    if k == 0:
        if s == 0:
            yield ()
        return
    for first in range(min(most, s - least * (k - 1)), least - 1, -1):
        if first * k < s:
            break
        for rest in partitions(s - first, k - 1, least, first):
            yield (first,) + rest


def make_level(q, MAXT, m):
    """table of the second tool for a level of q: {(sizes, R): bound} for the full groups WITH a single element"""
    n = {r: MAXT[r + 1] // 2 for r in range(1, m) if r + 1 in MAXT}
    om = dict(MAXT)

    def group_val(sizes):
        v = 2
        for r in sizes:
            if r >= 2:
                if r not in n:
                    raise KeyError(('n', r, sizes))
                v *= n[r]
        return v

    @lru_cache(None)
    def W(R):
        if R == 0:
            return 1
        best = 0
        for u in range(1, R + 1):          # a subclass of u elements in a group that is not full
            if u not in om:
                raise KeyError(('omega', u))
            if om[u]:
                best = max(best, om[u] * W(R - u))
        for s in range(q, R + 1):          # a further full group, which has a single element (3q > 17)
            for sizes in partitions(s, q):
                if sizes[-1] != 1:
                    raise ValueError('a further full group without a single element: %s' % (sizes,))
                best = max(best, group_val(sizes) * W(R - s))
        return best

    tab = {}
    for s in range(q, m + 1):
        for sizes in partitions(s, q):
            if sizes[-1] == 1:
                tab[(sizes, m - s)] = group_val(sizes) * W(m - s)
    return tab, W, n


# the groups of 7 without a single element, seventeen elements: the text's hand counts
HAND7 = {((2,) * 7, 3): 0, ((3,) + (2,) * 6, 2): 4, ((4,) + (2,) * 6, 1): 0, ((3, 3) + (2,) * 5, 1): 0,
         ((5,) + (2,) * 6, 0): 192, ((4, 3) + (2,) * 5, 0): 8, ((3, 3, 3) + (2,) * 4, 0): 2}


def pure5_group_terms(sizes):
    """{s: number of patterns of the group with common sum s}"""
    par = sizes[0] % 2
    if any(r % 2 != par for r in sizes):
        return {}
    least = min(sizes)
    out = {}
    for s in range(-least, least + 1):
        if (s - par) % 2 == 0:
            v = 1
            for r in sizes:
                v *= comb(r, (r + s) // 2)
            out[s] = v
    return out


def Z(R):
    return comb(R, R // 2) if R % 2 == 0 else 0


def pure5_bound(groups, R, outside_sum0=False):
    """first tool: bound for a level of 5 with the given full groups (tuples of five sizes) and R other elements"""
    tot = {0: 1}
    for g in groups:
        t = pure5_group_terms(g)
        new = {}
        for s0, v0 in tot.items():
            for s, v in t.items():
                new[s0 + s] = new.get(s0 + s, 0) + v0 * v
        tot = new
    if outside_sum0:
        tot.pop(0, None)
    return sum(tot.values()) * Z(R)


def pure5_table(m, outside_sum0=False):
    tab = {}
    allg = []
    for s in range(5, m + 1):
        for sizes in partitions(s, 5):
            allg.append(sizes)
    for k in range(1, m // 5 + 1):
        for gs in combinations_with_replacement(allg, k):
            tot = sum(sum(g) for g in gs)
            if tot <= m:
                tab[(tuple(sorted(gs, reverse=True)), m - tot)] = pure5_bound(gs, m - tot, outside_sum0)
    return tab


def top(tab, k=12):
    return sorted(((v, key) for key, v in tab.items() if v), reverse=True)[:k]


if __name__ == '__main__':
    t5 = pure5_table(17)
    print('seventeen, pure powers of 5 (first tool), largest:')
    for v, key in top(t5, 14):
        print('  ', v, key)
    t11 = pure5_table(11)
    print('eleven, pure powers of 5 (first tool), every structure with a number other than 0:')
    for v, key in top(t11, 100):
        print('  ', v, key)
    t12 = pure5_table(12, outside_sum0=True)
    print('twelve, pure powers of 5, sum not 0 (first tool), every structure with a number other than 0:')
    for v, key in top(t12, 100):
        print('  ', v, key)
    t7, W7, n7 = make_level(7, P5MAX, 17)
    print('numbers at powers of 5: n =', n7, ' W(R), R = 0..10:', [W7(R) for R in range(11)])
    print('seventeen, level of 7 (second tool, groups with a single element), largest:')
    for v, key in top(t7, 16):
        print('  ', v, key)
    print('   number of structures with a single element:', len(t7), ' with a number other than 0:', sum(1 for v in t7.values() if v))
    print('   groups of 7 without a single element (sizes at least 2, at most seventeen elements):',
          [(s, 17 - sum(s)) for tot in range(14, 18) for s in partitions(tot, 7, least=2)])
    print('   largest number over all structures of 7 other than ((11,1^6);0):',
          max(max(v for key, v in t7.items() if key != ((11, 1, 1, 1, 1, 1, 1), 0)), max(HAND7.values())))
    # which structures need a second full group for their W
    t11b, W11, n11 = make_level(11, NMAX, 17)
    print('numbers at any e prime to 3: n =', n11, ' W(R), R = 0..6:', [W11(R) for R in range(7)])
    print('seventeen, level of 11, every structure with a number other than 0:')
    for v, key in top(t11b, 100):
        print('  ', v, key)
    t13, W13, n13 = make_level(13, NMAX, 17)
    print('seventeen, level of 13, every structure with a number other than 0:')
    for v, key in top(t13, 100):
        print('  ', v, key)
    t17, W17, n17 = make_level(17, NMAX, 17)
    print('seventeen, level of 17:', top(t17, 10))
    print('sums: heavy at 5:', 3432 + 924 + 70 + 20 + 2, ' not heavy at 5:', top(t5, 2)[1][0] + 932 + 70 + 20 + 2,
          ' 2*C(13,7) =', 2 * comb(13, 7), ' 2*C(11,6) =', 2 * comb(11, 6), ' 2*C(7,4) =', 2 * comb(7, 4),
          ' 2*C(5,3) =', 2 * comb(5, 3), ' 4448/131072 = 139/4096:', 4448 * 4096 == 139 * 131072)
    # live levels by (F3)
    print('(F3): floor(16/(q-1)) for q = 5, 7, 11, 13, 17, 19:', [16 // (q - 1) for q in (5, 7, 11, 13, 17, 19)])
