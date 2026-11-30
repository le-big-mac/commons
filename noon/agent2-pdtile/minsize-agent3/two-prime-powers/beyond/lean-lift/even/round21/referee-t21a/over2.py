# Second look, referee's own enumeration for Proposition Z'' (b): the possible values of |Z_q| when S_3, S_5, S_7 are NOT
# pairwise disjoint, from Proposition M2 (c), (d) (written from the statements; the author's over21.py was not opened).
# A set of admissible pairs is empty, one pair, or two pairs {a,c}, {b,c} (then a and b meet, so they lie in ONE piece;
# room there for the larger of a, b, and for c beside them if c lies in the same piece).  One admissible pair {a,c}:
# the two sets in pieces, room for both if in one piece (the third set meets one of them or is not in a piece).
from math import comb
from itertools import product, combinations

M = 21


def ways(n, t):
    if n < 0 or (n + t) % 2 or abs(t) > n:
        return 0
    return comb(n, (n + t) // 2)


def parts(total, least, most=None):
    if most is None:
        most = total
    if total == 0:
        yield ()
        return
    for first in range(min(total, most), least - 1, -1):
        for rest in parts(total - first, least, first):
            yield (first,) + rest


def structures(q):
    for k in range(1, q + 1):
        r = q - k
        for t in range(2 * r, M - k + 1):
            u = M - k - t
            if u == 1:
                continue
            for T in parts(t, 2):
                if len(T) != r:
                    continue
                for U in parts(u, 2):
                    yield k, T, U


def fval(pieces, placed):
    P = sorted(placed)
    tot = 0
    for v in (1, -1):
        for e in product((1, -1), repeat=len(P)):
            pr = 1
            for i, (size, isT) in enumerate(pieces):
                inside = [(p, ee) for p, ee in zip(P, e) if placed[p] == i]
                pr *= ways(size - sum(p - 1 for p, ee in inside), v * isT + sum(ee for p, ee in inside))
                if not pr:
                    break
            tot += pr
    return tot


def name(k, T, U):
    return "((%s1^%d); %s)" % (''.join('%d,' % t for t in T), k, '+'.join(map(str, U)) if U else '0')


for q in (11, 13, 17, 19):
    vals = {}
    for k, T, U in structures(q):
        pieces = [(s, 1) for s in T] + [(s, 0) for s in U]
        f0 = fval(pieces, {})
        vals.setdefault(f0, set()).add((name(k, T, U), 'no pair'))
        np_ = len(pieces)
        # one admissible pair
        for a, c in combinations((3, 5, 7), 2):
            for i in range(np_):
                for j in range(np_):
                    if i == j and (a - 1) + (c - 1) > pieces[i][0]:
                        continue
                    if i != j and ((a - 1) > pieces[i][0] or (c - 1) > pieces[j][0]):
                        continue
                    v = f0 + fval(pieces, {a: i, c: j})
                    vals.setdefault(v, set()).add((name(k, T, U), '{%d,%d}' % (a, c)))
        # two admissible pairs {a,c}, {b,c}; a and b meet and lie in one piece i; c in piece j
        for c in (3, 5, 7):
            a, b = [p for p in (3, 5, 7) if p != c]
            big = max(a, b) - 1
            for i in range(np_):
                for j in range(np_):
                    if i == j and big + (c - 1) > pieces[i][0]:
                        continue
                    if i != j and (big > pieces[i][0] or (c - 1) > pieces[j][0]):
                        continue
                    v = f0 + fval(pieces, {a: i, c: j}) + fval(pieces, {b: i, c: j})
                    vals.setdefault(v, set()).add((name(k, T, U), '{%d,%d} and {%d,%d}' % (min(a, c), max(a, c), min(b, c), max(b, c))))
    top = sorted(vals, reverse=True)[:7]
    print("q = %d, S_3, S_5, S_7 not pairwise disjoint: the possible values of |Z_q| from the top: %s" % (q, top))
    for v in top[:4]:
        print("   %d : %s" % (v, sorted(vals[v])))
