# Referee's recomputation of the numbers of Lemma A15, Lemma C20 and Lemma N20, written from the text's statements
# (Tool 1 as T18 states it; Tool 2' as the text states it), not from the author's code.
from math import comb
from functools import lru_cache
from itertools import combinations_with_replacement, product


def parts(n, k, lo=1, hi=None):
    """partitions of n into exactly k parts, each >= lo, non-increasing"""
    hi = n if hi is None else hi
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(hi, n - lo * (k - 1)), lo - 1, -1):
        if a * k < n:
            break
        for rest in parts(n - a, k - 1, lo, a):
            yield (a,) + rest


def Z(r):
    return comb(r, r // 2) if r % 2 == 0 else 0


def show(t):
    out, i = [], 0
    while i < len(t):
        j = i
        while j < len(t) and t[j] == t[i]:
            j += 1
        out.append(str(t[i]) if j - i < 4 else "%d^%d" % (t[i], j - i))
        if j - i < 4:
            out.extend([str(t[i])] * (j - i - 1))
        i = j
    return "(" + ",".join(out) + ")"


# ---------- Tool 1: a level of 5, m elements; the signings with five equal sums in every group ----------
def fullgroups5(maxsize):
    gs = []
    for size in range(5, maxsize + 1):
        for p in parts(size, 5):
            if len({a % 2 for a in p}) == 1:
                gs.append(p)
    return gs


def tool1(m, outside):
    """list of (number, structure) over all structures of one level of 5 for m elements.
    structure = (tuple of full groups, R); the number as in T18's Tool 1."""
    gs = fullgroups5(m)
    res = []

    def rec(start, left, chosen):
        # value for the chosen full groups with R = left
        if chosen:
            ranges = []
            for g in chosen:
                lim = min(g)
                ranges.append([s for s in range(-lim, lim + 1) if (s - g[0]) % 2 == 0])
            tot = 0
            for ss in product(*ranges):
                if outside and sum(ss) == 0:
                    continue
                pr = 1
                for g, s in zip(chosen, ss):
                    for r in g:
                        pr *= comb(r, (r + s) // 2)
                tot += pr
            res.append((tot * Z(left), (tuple(chosen), left)))
        for i in range(start, len(gs)):
            if sum(gs[i]) <= left:
                rec(i, left - sum(gs[i]), chosen + [gs[i]])

    rec(0, m, [])
    res.sort(key=lambda t: -t[0])
    return res


print("== Tool 1, twenty elements, one level of 5, outside F_0 ==")
t20 = tool1(20, True)
for v, (g, R) in t20[:16]:
    print("  %5d  %s ; %d" % (v, " ".join(show(x) for x in g), R))
heavy = {(4, 4, 4, 4, 4): 2050, (6, 4, 4, 4, 2): 1920, (6, 6, 4, 2, 2): 1800, (8, 4, 4, 2, 2): 1792, (8, 6, 2, 2, 2): 1680,
         (10, 4, 2, 2, 2): 1680, (12, 2, 2, 2, 2): 1584}
above = [(v, s) for v, s in t20 if v > 1024]
assert len(above) == 7 and all(len(g) == 1 and R == 0 and heavy[g[0]] == v for v, (g, R) in above), above
assert t20[7][0] == 1024 and t20[7][1] == (((4, 4, 4, 4, 2),), 2)
assert [v for v, _ in t20[7:14]] == [1024, 960, 924, 900, 896, 840, 768], [v for v, _ in t20[7:14]]
print("  more than 1024 exactly for the seven heavy structures; then", [v for v, _ in t20[7:14]], ": as the text says")
# the two-level cases of Lemma C20 (5)
d = dict((s, v) for v, s in t20)
assert d[(((10, 2, 2, 2, 2),), 2)] == 840 and d[(((2, 2, 2, 2, 2),), 10)] == 504
print("  level i of the two-level cases: 1584, 1680, %d, %d" % (d[(((10, 2, 2, 2, 2),), 2)], d[(((2, 2, 2, 2, 2),), 10)]))

print("== Tool 1, fifteen elements (Lemma A15) ==")
t15 = tool1(15, False)
for v, (g, R) in t15[:6]:
    print("  %5d  %s ; %d" % (v, " ".join(show(x) for x in g), R))
assert [v for v, _ in t15[:5]] == [924, 756, 700, 630, 600]

# ---------- Tool 2': a level of q >= 7, twenty elements, a full group with a single element ----------
def tool2(q, nn, om, m=20):
    """list of (number, (sizes of G, R)).  nn[r] for r >= 2 (missing: not allowed -> error), om[u] for u >= 1."""
    def gval(g):
        pr = 2
        for r in g:
            if r >= 2:
                pr *= nn[r]
        return pr

    groups = {}
    for size in range(q, m + 1):
        groups[size] = [g for g in parts(size, q) if g[-1] == 1]

    @lru_cache(maxsize=None)
    def W(R):
        if R == 0:
            return 1
        best = 0
        for u in range(1, R + 1):
            best = max(best, om[u] * W(R - u))
        for size in range(q, R + 1):
            for g in groups[size]:
                best = max(best, gval(g) * W(R - size))
        return best

    res = []
    for size in range(q, m + 1):
        for g in groups[size]:
            res.append((gval(g) * W(m - size), (g, m - size)))
    res.sort(key=lambda t: -t[0])
    return res


def report(name, res, k=8):
    print("== " + name + " ==")
    for v, (g, R) in res[:k]:
        print("  %5d  (%s ; %d)" % (v, show(g), R))
    print("  structures with a number other than 0:", sum(1 for v, _ in res if v), "of", len(res))


# D = all positive integers prime to 3 (the text's numbers; sources: N1 (8.3)-(8.9), Lemma N, T12 (8.11))
nA = {2: 0, 3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13, 9: 127, 10: 46}
oA = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}
# from the sources: 2 n(r) = the bound for r + 1 elements; omega(u) = the bound for u elements
bound_all = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26, 10: 252 + 2, 11: 92}
assert all(2 * nA[r] == bound_all[r + 1] for r in nA) and all(oA[u] == bound_all[u] for u in oA)
r19 = tool2(19, nA, oA); report("19, D = prime to 3", r19, 3)
assert all(v == 0 for v, _ in r19)
r17 = tool2(17, nA, oA); report("17, D = prime to 3", r17, 3)
assert [(v, s) for v, s in r17 if v] == [(2, ((4,) + (1,) * 16, 0))]
r13 = tool2(13, nA, oA); report("13, D = prime to 3", r13, 6)
assert [v for v, _ in r13[:5]] == [26, 24, 20, 18, 16] and r13[0][1] == ((8,) + (1,) * 12, 0)
r11 = tool2(11, nA, oA); report("11, D = prime to 3", r11, 6)
assert [v for v, _ in r11[:5]] == [92, 80, 78, 72, 70] and r11[0][1] == ((10,) + (1,) * 10, 0)

# D = the powers of 5 (1 included)
bound_p5 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 252 + 2, 11: 70, 12: 924 + 8, 13: 252, 14: 3432 + 34,
            15: 924}
n5 = {r: bound_p5[r + 1] // 2 for r in range(2, 15)}
o5 = {u: bound_p5[u] for u in range(1, 14)}
assert n5 == {2: 0, 3: 3, 4: 1, 5: 10, 6: 3, 7: 35, 8: 10, 9: 127, 10: 35, 11: 466, 12: 126, 13: 1733, 14: 462}
assert o5 == {1: 0, 2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 6, 8: 70, 9: 20, 10: 254, 11: 70, 12: 932, 13: 252}
r7 = tool2(7, n5, o5); report("7, D = powers of 5, a full group with a single element", r7, 8)
assert [v for v, _ in r7[:6]] == [932, 924, 762, 762, 756, 700], [v for v, _ in r7[:6]]
assert r7[0][1] == ((11, 4, 1, 1, 1, 1, 1), 0) and r7[1][1] == ((14, 1, 1, 1, 1, 1, 1), 0)

# no full group of the level of 7 has a single element
pm = {2: 1, 3: 1, 4: 4, 5: 3, 6: 15, 7: 10, 8: 56}
p0 = {2: 2, 3: 0, 4: 6, 5: 3, 6: 20, 7: 10, 8: 70}
w = [1, 0, 2, 0, 6, 2, 20]
ns = []
for size in range(14, 21):
    for g in parts(size, 7, lo=2):
        if g[-1] != 2:
            continue
        R = 20 - size
        rest = list(g[:-1])  # P is one subclass of two
        a = 2 * w[R]
        b = 2 * w[R]
        for r in rest:
            a *= pm[r]
            b *= p0[r]
        if all(r % 2 == 0 for r in g) and R != 5:
            b = 0  # sum 0: left out
        ns.append((a + b + (64 if g == (8, 2, 2, 2, 2, 2, 2) else 0), (g, R)))
ns.sort(key=lambda t: -t[0])
report("7, D = powers of 5, no full group with a single element (%d structures)" % len(ns), ns, 9)
assert len(ns) == 30 and [v for v, _ in ns[:9]] == [306, 176, 128, 120, 64, 60, 48, 40, 32], [v for v, _ in ns[:9]]

# pure powers of 7 (Lemma N20 (a), q = 7)
ev = []
for size in range(14, 21, 2):
    for g in parts(size, 7, lo=2):
        if all(r % 2 == 0 for r in g):
            v = 2 * Z(20 - size)
            for r in g:
                v *= comb(r, r // 2 + 1)
            ev.append((v, (g, 20 - size)))
ev.sort(key=lambda t: -t[0])
print("== pure powers of 7, one full group with even sizes ==", [(v, show(g), R) for v, (g, R) in ev])
assert [v for v, _ in ev] == [128, 120, 112, 64, 60, 48, 40]
od = []
og = [g for size in range(7, 14) for g in parts(size, 7) if all(r % 2 for r in g)]
for g1, g2 in combinations_with_replacement(og, 2):
    R = 20 - sum(g1) - sum(g2)
    if R < 0:
        continue
    v = 2 * Z(R)
    for r in g1 + g2:
        v *= comb(r, (r + 1) // 2)
    od.append((v, (g1, g2, R)))
od.sort(key=lambda t: -t[0])
print("== pure powers of 7, two full groups with odd sizes ==", [v for v, _ in od[:6]], od[0][1])
assert [v for v, _ in od[:1]] == [70] and sorted({v for v, _ in od}, reverse=True)[:4] == [70, 60, 54, 40]

# the level of 11 and of 13 at divisors prime to 15: D = powers of 7
bound_p7 = {1: 0, 2: 2, 3: 0, 4: 6, 5: 0, 6: 20, 7: 2, 8: 70, 9: 6, 10: 252, 11: 20}
n7 = {r: bound_p7[r + 1] // 2 for r in range(2, 11)}
o7 = {u: bound_p7[u] for u in range(1, 10)}
assert n7 == {2: 0, 3: 3, 4: 0, 5: 10, 6: 1, 7: 35, 8: 3, 9: 126, 10: 10}
a11 = tool2(11, n7, o7); report("11, D = powers of 7", a11, 10)
nz = [(v, s) for v, s in a11 if v]
assert [v for v, _ in nz] == [20, 20, 18, 18, 12, 12, 12, 12, 12]
print("  single elements of G in the nine structures:", sorted((sum(1 for r in g if r == 1), show(g), R) for v, (g, R) in nz))
a13 = tool2(13, n7, o7); report("13, D = 7^a 11^b (same numbers)", a13, 6)
assert [v for v, _ in a13 if v] == [6, 6, 4, 4]
print("  single elements of G:", sorted((sum(1 for r in g if r == 1), show(g), R) for v, (g, R) in a13 if v))
a17 = tool2(17, n7, o7)
assert all(v == 0 for v, _ in a17)
print("== 17 at divisors prime to 15: none ==")
print("sums: C20:", 2050 + 932 + 92 + 26 + 2, " N20 (c):", 1024 + 932 + 92 + 26 + 2, " N20 (b):",
      [2050 + 128, 1920 + 128, 1800 + 128, 1792 + 128, 1680 + 128, 1680 + 128 + 96, 1584 + 128 + 128 + 2])
print("all assertions passed")
