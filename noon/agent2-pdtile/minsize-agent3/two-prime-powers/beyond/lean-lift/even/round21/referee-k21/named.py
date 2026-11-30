# Named multisets against K21's statements, each through chk.check_one (exact sets by divisor against the predicted
# sets, and every numbered statement asserted).  usage: named.py PART   (PART: grid, attack)
import sys
from math import prod
import cnt, chk

sg = cnt.Signs(21)


def crt(res, mods):
    n = prod(mods)
    x = 0
    for r, m in zip(res, mods):
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n


def col_single(p, A):
    """level 1 of p: the elements of A alone in the classes 1, 2, ..; the others in the class 0"""
    assert len(A) == p - 1
    return p, [1 + A.index(b) if b in A else 0 for b in range(21)]


def col_classes(q, cls, outside=()):
    """cls: the subclasses of the full group (lists).  Without outside: level 1.  With outside (lists, the U-pieces):
    modulo q^2, the full group in the class 0 modulo q, the outside pieces in the class 1 modulo q."""
    assert len(cls) == q
    r = [None] * 21
    for j, c in enumerate(cls):
        for b in c:
            r[b] = j if not outside else q * j
    for j, u in enumerate(outside):
        for b in u:
            r[b] = 1 + q * j
    assert None not in r
    return (q if not outside else q * q), r


def col_two_levels(q, big, others):
    """modulo q^2: level 1 has the class `big` (class 0) and single elements; inside big all second digits differ"""
    r = [None] * 21
    for j, b in enumerate(big):
        r[b] = q * j
    for j, b in enumerate(others):
        r[b] = 1 + j + q * (j % 3)
    return q * q, r


def make(cols):
    mods = [m for m, _ in cols]
    return [crt([c[b] for _, c in cols], mods) for b in range(21)], prod(mods)


def singles_then(big, q):
    """classes of q: one class `big`, every other element alone"""
    return [list(big)] + [[b] for b in range(21) if b not in big]


S3, S5, S7 = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11]
Y = [12, 13, 14, 15, 16]
base = [col_single(3, S3), col_single(5, S5), col_single(7, S7)]


def show(name, B, n, expect=None):
    r = chk.check_one(sg, B, n)
    line = (f"{name}: Z_{n}: count {r['count']}; (d17, d19, c, c') = {r['tup']}; |Z_q| = {r['zsize']}; nonempty "
            f"F_q(P): {r['fsize']}; structures {r['structs']}")
    if expect is not None:
        assert r["count"] == expect, (name, r["count"], expect)
        line += f"; = {expect} as the text says (ASSERTED)"
    print(line, flush=True)
    return r


part = sys.argv[1]
if part == "grid":
    seen = {}
    for d17 in (0, 1):
        for d19 in (0, 1):
            for c in range(4):
                for cp in range(4 - d19):
                    T11 = S3 + S5 + Y
                    Zs = Y[:c] + [17, 18, 19][:3 - c]
                    T13 = S3 + S5 + Zs
                    cols = list(base) + [col_classes(11, singles_then(T11, 11)), col_classes(13, singles_then(T13, 13))]
                    if d17 == 0:
                        cols.append(col_classes(17, singles_then([0, 2, 6, 12, 17], 17)))
                    else:
                        a, b = [0, 2, 6], [12, 17, 20]
                        cols.append(col_classes(17, [a, b] + [[x] for x in range(21) if x not in a + b]))
                    if d19 == 0:
                        T19 = Y[::-1][:cp] + [20, 6, 7][:3 - cp]
                        cols.append(col_classes(19, singles_then(T19, 19)))
                    else:
                        Y19 = Y[::-1][:cp] + [20, 6][:2 - cp]
                        cols.append(col_classes(19, [[x] for x in range(21) if x not in Y19], outside=[Y19]))
                    B, n = make(cols)
                    want = 248462 - 2 * d17 - 2 * d19 - c * (c + 1) - 2 * cp
                    r = show(f"(d17, d19, c, c') built as {(d17, d19, c, cp)}", B, n, want)
                    assert r["tup"] == (d17, d19, c, cp)
                    seen.setdefault(r["count"], []).append(r["tup"])
    print("every tuple with count 248460:", sorted(seen.get(248460, [])))
    print("every tuple with count 248458:", sorted(seen.get(248458, [])))
    print("every tuple with count 248462:", sorted(seen.get(248462, [])))
    assert sorted(seen[248460]) == [(0, 0, 0, 1), (0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 0)]
    assert sorted(seen[248458]) == [(0, 0, 0, 2), (0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0), (1, 0, 0, 1), (1, 0, 1, 0),
                                    (1, 1, 0, 0)]
    assert seen[248462] == [(0, 0, 0, 0)]
    print("grid: the four tuples of 248460 and the seven of 248458 are exactly those of Proposition T3 (3) among "
          "all tuples built (ASSERTED); tuples built:", sum(len(v) for v in seen.values()))

if part == "attack":
    top13 = col_classes(13, singles_then(S3 + S5 + [17, 18, 19], 13))
    top17 = col_classes(17, singles_then([0, 2, 6, 12, 17], 17))
    top19 = col_classes(19, singles_then([20, 6, 7], 19))
    tops = [top13, top17, top19]

    def pairs_from(order):
        return [order[i:i + 2] for i in range(0, 20, 2)] + [[order[20]]]

    # 11 at ((2^10,1); 0)
    o = list(range(21))
    show("11 at ((2^10,1); 0), S_3 one of the classes", *make(base + [col_classes(11, pairs_from(o))] + tops))
    o = [1, 2, 0, 3] + list(range(4, 20)) + [20]
    show("11 at ((2^10,1); 0), S_3 cut by two classes", *make(base + [col_classes(11, pairs_from(o))] + tops))
    o = list(range(1, 21)) + [0]
    show("11 at ((2^10,1); 0), the single element in S_3", *make(base + [col_classes(11, pairs_from(o))] + tops))
    o = [0, 1, 6, 7] + [2, 3, 4, 5] + list(range(8, 20)) + [20]
    show("11 at ((2^10,1); 0), S_3 a class, S_5 two classes", *make(base + [col_classes(11, pairs_from(o))] + tops))
    show("the same with 11 alone beside 3, 5, 7", *make(base + [col_classes(11, pairs_from(o))]))
    # 11 at ((3,2^8,1,1); 0)
    def s328(three, twos, ones):
        return [three] + [twos[i:i + 2] for i in range(0, 16, 2)] + [[ones[0]], [ones[1]]]
    rest = [b for b in range(21)]
    show("11 at ((3,2^8,1,1); 0), S_3 in the class of three",
         *make(base + [col_classes(11, s328([0, 1, 12], [b for b in rest if b not in (0, 1, 12, 19, 20)], [19, 20]))] + tops))
    show("11 at ((3,2^8,1,1); 0), S_3 a class of two",
         *make(base + [col_classes(11, s328([12, 13, 14], [0, 1] + [b for b in rest if b not in (0, 1, 12, 13, 14, 19, 20)], [19, 20]))] + tops))
    show("11 at ((3,2^8,1,1); 0), S_3 the two single elements",
         *make(base + [col_classes(11, s328([12, 13, 14], [b for b in rest if b not in (0, 1, 12, 13, 14)], [0, 1]))] + tops))
    show("11 at ((3,2^8,1,1); 0), one single element in S_3, the other in S_5",
         *make(base + [col_classes(11, s328([12, 13, 14], [b for b in rest if b not in (0, 2, 12, 13, 14)], [0, 2]))] + tops))
    # few single elements, odd pieces
    cls = [[0, 1, 12], [2, 3, 4, 5, 13], [6, 7, 8], [9, 10, 11], [14, 15, 16]] + [[b] for b in range(17, 21)]
    cls = [[0, 1, 12], [2, 3, 4, 5, 13], [6, 7, 8], [9, 10, 14]] + [[b] for b in (11, 15, 16, 17, 18, 19, 20)]
    show("11 at ((5,3^3,1^7); 0), S_3 in a class of three, S_5 in the class of five", *make(base + [col_classes(11, cls)] + tops))
    cls = [[0, 1, 12], [13, 14, 15], [6, 7, 8], [9, 10, 16], [17, 18, 19]] + [[b] for b in (2, 3, 4, 5, 11, 20)]
    show("11 at ((3^5,1^6); 0), S_3 in a class of three, S_5 among the single elements", *make(base + [col_classes(11, cls)] + tops))
    cls = [[6, 7, 8, 9, 10, 11, 12], [2, 3, 4, 5, 13]] + [[b] for b in (0, 1, 14, 15, 16, 17, 18, 19, 20)]
    show("11 at ((7,5,1^9); 0), S_7 in the class of seven, S_5 in the class of five", *make(base + [col_classes(11, cls)] + tops))
    cls = [[2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [0, 1, 12]] + [[b] for b in (13, 14, 15, 16, 17, 18, 19, 20)]
    cls = [[2, 3, 4, 5, 12, 13, 14, 15, 16], [0, 1, 17]] + [[b] for b in (6, 7, 8, 9, 10, 11, 18, 19, 20)]
    show("11 at ((9,3,1^9); 0), S_5 in the class of nine, S_3 in the class of three", *make(base + [col_classes(11, cls)] + tops))
    # elements outside the full group of 11 (modulo 121)
    G = [[2, 3, 4, 5, 12, 13, 14]] + [[b] for b in (6, 7, 8, 9, 10, 11, 15, 16, 17, 18)]
    show("11 at ((7,1^10); 4), S_5 in the class of seven, S_3 in the outside class of four",
         *make(base + [col_classes(11, G, outside=[[0, 1, 19, 20]])] + tops))
    show("11 at ((7,1^10); 4 as 2+2), S_3 an outside class",
         *make(base + [col_classes(11, G, outside=[[0, 1], [19, 20]])] + tops))
    show("11 at ((7,1^10); 4 as 3+1)",
         *make(base + [col_classes(11, G, outside=[[0, 1, 19], [20]])] + tops))
    G = [[b] for b in (6, 7, 8, 9, 10, 11, 15, 16, 17, 18, 19)]
    show("11 at ((1^11); 10), one outside class with S_3 and S_5",
         *make(base + [col_classes(11, G, outside=[[0, 1, 2, 3, 4, 5, 12, 13, 14, 20]])] + tops))
    show("11 at ((1^11); 10 as 6+4), S_3 and S_5 in the outside class of six",
         *make(base + [col_classes(11, G, outside=[[0, 1, 2, 3, 4, 5], [12, 13, 14, 20]])] + tops))
    show("11 at ((1^11); 10 as 6+4), S_5 the outside class of four, S_3 in the other",
         *make(base + [col_classes(11, G, outside=[[0, 1, 12, 13, 14, 20], [2, 3, 4, 5]])] + tops))
    # two live levels of 11
    T11 = S3 + S5 + Y
    show("two live levels of 11 (the class of eleven with eleven second digits), the rest as at the top",
         *make(base + [col_two_levels(11, T11, [b for b in range(21) if b not in T11])] + tops), 248462)
    # the same structures with 13 present twice: a divisor with 11 and 13 together (f > 1) is gone through anyway
    print("attack: no assertion failed")
