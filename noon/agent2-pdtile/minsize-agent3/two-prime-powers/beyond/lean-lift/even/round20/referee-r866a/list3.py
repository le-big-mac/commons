# list3.py -- second look: the lists of Lemma S866+ (e), (f), (g), formed again from the text's definitions.
from itertools import permutations, product
from second import p, FFval


def arrangements(sizes):
    return sorted(set(permutations(sizes)))


def below(a, b, total):
    """all vectors k <= min(a, b) componentwise with sum total"""
    lim = [min(x, y) for x, y in zip(a, b)]
    return [k for k in product(*[range(l + 1) for l in lim]) if sum(k) == total]


def best_part(kfix, kfree):
    """largest number of members of N_5 u {the two constant signings} of the union with one given part on the classes kfix
    (kfree = the vector of the other class): max over the class sums tau of the given part of
    sum_u prod_c p(kfree(c), 2u - tau_c)  +  [the part is constant]"""
    best = 0
    ranges = [range(-k, k + 1, 2) for k in kfix]
    for tau in product(*ranges):
        v = 0
        for u in (1, -1):
            pr = 1
            for c in range(5):
                pr *= p(kfree[c], 2 * u - tau[c])
            v += pr
        if all(t == k for t, k in zip(tau, kfix)) or all(t == -k for t, k in zip(tau, kfix)):
            v += 1
        best = max(best, v)
    return best


A442 = arrangements((4, 4, 2, 2, 2))
A622 = arrangements((6, 2, 2, 2, 2))
ALL = [(a, 34) for a in A442] + [(a, 32) for a in A622]      # (sizes of the union, |N_5| + 2)

# (e): one large union X u Y, every placement of X
print("(e) large union (6,2,2,2,2): by w (the number of elements of Y in the class of six): exact c, b, 22c + min(4 n_XY, 8 b)")
byw = {}
for a in A622:
    for kX in below(a, a, 8):
        kY = tuple(x - y for x, y in zip(a, kX))
        w = kY[a.index(6)]
        c = best_part(kX, kY)
        b = best_part(kY, kX)
        byw.setdefault(w, set()).add((c, b, 22 * c + min(4 * 32, 8 * b)))
for w in sorted(byw):
    print("    w = %d:" % w, sorted(byw[w]))
m442 = 0
cmax = 0
for a in A442:
    for kX in below(a, a, 8):
        kY = tuple(x - y for x, y in zip(a, kX))
        c = best_part(kX, kY)
        b = best_part(kY, kX)
        cmax = max(cmax, c)
        m442 = max(m442, 22 * c + min(4 * 34, 8 * b) + 88)
print("    (4,4,2,2,2): largest c = %d; largest 22c + min(4 n_XY, 8 b) + 88 = %d" % (cmax, m442))
print("    largest for (6,2,2,2,2) with the 88:", max(v for s in byw.values() for (_, _, v) in s) + 88)

# (f): both large
n = 0
bys = {}
maxFC = 0
for (a, nxy), (a2, nxz) in product(ALL, ALL):
    for kX in below(a, a2, 8):
        kY = tuple(x - y for x, y in zip(a, kX))
        kZ = tuple(x - y for x, y in zip(a2, kX))
        assert sum(kY) == 6 and sum(kZ) == 6
        n += 1
        ff = FFval(kX, kY, kZ)
        bY = best_part(kY, kX)
        bZ = best_part(kZ, kX)
        val = ff + 2 + min(4 * nxy, 8 * bY) + min(4 * nxz, 8 * bZ)
        s = tuple(sorted((x + y + z for x, y, z in zip(kX, kY, kZ)), reverse=True))
        if val > bys.get(s, (0,))[0]:
            bys[s] = (val, ff, bY, bZ, kX, kY, kZ)
print("(f) triples of vectors:", n, " vectors s:", len(bys))
for s, v in sorted(bys.items(), key=lambda t: -t[1][0])[:8]:
    print("    s =", s, " largest FF + 2 + min(4 n_XY, 8 b_Y) + min(4 n_XZ, 8 b_Z) =", v[0], " (FF %d, b_Y %d, b_Z %d, k_X %s, k_Y %s, k_Z %s)" % v[1:])
above306 = [s for s, v in bys.items() if v[0] > 306]
print("    vectors s with more than 306:", above306)

# (g): (4,4,4,4,4)
dist = {}
n = 0
top = set()
for kX in below((4,) * 5, (4,) * 5, 8):
    rest = tuple(4 - x for x in kX)
    for kY in below(rest, rest, 6):
        kZ = tuple(r - y for r, y in zip(rest, kY))
        n += 1
        v = FFval(kX, kY, kZ) + 2 + FFval(kY, kX, kZ) + FFval(kZ, kX, kY)
        dist[v] = dist.get(v, 0) + 1
        if v == 66:
            top.add((tuple(sorted(zip(kX, kY, kZ))), (FFval(kX, kY, kZ), FFval(kY, kX, kZ), FFval(kZ, kX, kY))))
print("(g) triples with sum (4,4,4,4,4):", n, " values of FF_X + 2 + FF_Y + FF_Z:", sorted(dist.items()))
print("    the triples with 66, up to the order of the classes (columns k_X, k_Y, k_Z), with (FF_X, FF_Y, FF_Z):", sorted(top))
