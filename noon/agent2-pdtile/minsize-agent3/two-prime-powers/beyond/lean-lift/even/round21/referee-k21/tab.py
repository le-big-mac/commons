# Referee's recomputation of Lemma Z21's table, from the text's definitions (not from the author's code).
# A structure of the first live level of q for twenty-one elements: k >= 1 single elements of the full group,
# r = q - k T-pieces of sizes >= 2, and the R = 21 - k - sum(T) outside elements in U-pieces (sizes >= 1; a U-piece
# of one element makes every F empty by the definition itself: its one sign should add up to 0).
# F_q(P; v, e): eps = v on S^q, eps = e_p on S_p (p in P), sigma(T) = v + sum_{S_p in T} e_p p, sigma(U) = sum e_p p.
# Its size is counted here piece by piece by going through ALL signings of the piece (no binomial formula).
import itertools, sys
from functools import lru_cache

M = 21
SIZE = {3: 2, 5: 4, 7: 6}


def partitions(total, least, most=None):
    """partitions of total into parts >= least, as non-increasing tuples"""
    if most is None:
        most = total
    if total == 0:
        yield ()
        return
    for first in range(min(total, most), least - 1, -1):
        for rest in partitions(total - first, least, first):
            yield (first,) + rest


def structures(q):
    out = []
    for k in range(1, q + 1):
        r = q - k
        for tsum in range(2 * r, M - k + 1):
            R = M - k - tsum
            for T in partitions(tsum, 2):
                if len(T) != r:
                    continue
                for U in partitions(R, 1):
                    out.append((k, T, U))
    return out


@lru_cache(maxsize=None)
def piece_count(size, fixed, target):
    """signings of a piece of `size` elements in which the sets listed in fixed (tuple of (number, sign)) have
    their signs, with sum of all signs = target; by enumeration of the free signs"""
    used = sum(n for n, _ in fixed)
    base = sum(n * s for n, s in fixed)
    free = size - used
    assert free >= 0
    c = 0
    for signs in itertools.product((1, -1), repeat=free):
        if base + sum(signs) == target:
            c += 1
    return c


def F_size(q, k, T, U, place, P):
    """|F_q(P)| summed over v and e; place: dict p -> index of the piece that holds S_p (pieces: T then U)"""
    pieces = list(T) + list(U)
    total = 0
    for v in (1, -1):
        for e in itertools.product((1, -1), repeat=len(P)):
            ee = dict(zip(P, e))
            prod = 1
            for i, size in enumerate(pieces):
                inside = [p for p in P if place[p] == i]
                fixed = tuple((SIZE[p], ee[p]) for p in inside)
                target = (v if i < len(T) else 0) + sum(ee[p] * p for p in inside)
                prod *= piece_count(size, fixed, target)
                if prod == 0:
                    break
            total += prod
    return total


def name(k, T, U):
    def comp(t):
        out = []
        for s in sorted(set(t), reverse=True):
            n = t.count(s)
            out.append(str(s) if n == 1 else f"{s}^{n}")
        return ",".join(out)
    full = comp(tuple(T) + (1,) * k)
    return f"(({full}); {sum(U)}" + (f" as {'+'.join(map(str, U))}" if len(U) > 1 else "") + ")"


def table(q):
    """pairwise disjoint: every placement (each S_p in a piece or in none, room for all in a piece)"""
    best = {}
    rows = []
    for (k, T, U) in structures(q):
        pieces = list(T) + list(U)
        choices = [None] + list(range(len(pieces)))
        seen = set()
        for pl in itertools.product(choices, repeat=3):
            place = dict(zip((3, 5, 7), pl))
            ok = True
            for i, size in enumerate(pieces):
                if sum(SIZE[p] for p in (3, 5, 7) if place[p] == i) > size:
                    ok = False
            if not ok:
                continue
            # canonical: pieces of equal kind and size are interchangeable
            key = tuple(sorted(((i < len(T)), pieces[i], tuple(p for p in (3, 5, 7) if place[p] == i))
                               for i in range(len(pieces))))
            if key in seen:
                continue
            seen.add(key)
            f0 = F_size(q, k, T, U, place, ())
            parts = {(): f0}
            val = f0
            for P in ((3, 5), (3, 7), (5, 7)):
                if all(place[p] is not None for p in P):
                    s = F_size(q, k, T, U, place, P)
                    parts[P] = s
                    val += s
            # the sets with one or three primes must be empty (the parity of the sum)
            for P in ((3,), (5,), (7,), (3, 5, 7)):
                if all(place[p] is not None for p in P):
                    assert F_size(q, k, T, U, place, P) == 0
            rows.append((val, name(k, T, U), pl, parts, (k, T, U)))
    return rows


def loose(q):
    """for each structure: |F(empty)| + for each pair the largest |F(pair)| over the placements of the pair alone
    (the two sets disjoint, each inside a piece)"""
    out = []
    for (k, T, U) in structures(q):
        pieces = list(T) + list(U)
        f0 = F_size(q, k, T, U, {}, ())
        add = []
        for P in ((3, 5), (3, 7), (5, 7)):
            bestp = 0
            for i in range(len(pieces)):
                for j in range(len(pieces)):
                    need_i = SIZE[P[0]] + (SIZE[P[1]] if i == j else 0)
                    if need_i > pieces[i] or SIZE[P[1]] > pieces[j]:
                        continue
                    bestp = max(bestp, F_size(q, k, T, U, {P[0]: i, P[1]: j}, P))
            add.append(bestp)
        out.append((f0 + sum(add), name(k, T, U), f0, add, (k, T, U)))
    return out


if __name__ == "__main__":
    tops = {}
    ltops = {}
    for q in (11, 13, 17, 19):
        st = structures(q)
        no1 = [s for s in st if 1 not in s[2]]
        print(f"q = {q}: structures: {len(st)}, of them without a U-piece of one element: {len(no1)}; "
              f"the least number of single elements: {min(s[0] for s in st)}")
        rows = table(q)
        # with a U-piece of one element every value must be 0
        assert all(r[0] == 0 for r in rows if 1 in r[4][2])
        rows1 = [r for r in rows if 1 not in r[4][2]]
        print(f"   placements (pairwise disjoint), structures without a U-piece of one element: {len(rows1)}")
        vals = sorted({r[0] for r in rows}, reverse=True)
        print(f"   the values from the top: {vals[:12]}")
        tops[q] = vals[0]
        for v in vals[:3]:
            for r in sorted(rows, key=lambda r: (-r[0], r[1], str(r[2]))):
                if r[0] == v:
                    print(f"     {v}: {r[1]} S_3, S_5, S_7 in pieces {r[2]} (None: in no piece): "
                          + ", ".join(f"{P if P else 'empty'}: {s}" for P, s in r[3].items()))
        bystruct = {}
        for r in rows:
            bystruct[r[1]] = max(bystruct.get(r[1], 0), r[0])
        print("   the largest value by structure:", sorted(bystruct.items(), key=lambda kv: -kv[1])[:8])
        lo = sorted(loose(q), key=lambda r: -r[0])
        ltops[q] = lo[0][0]
        print("   loose (each pair placed alone), the largest by structure:",
              [(r[0], r[1], r[2], r[3]) for r in lo[:5]])
        print("   every structure with F(empty) > 0 or some pair > 0 (loose list), whole:" if q >= 17 else
              "   (whole loose list only for 17 and 19)")
        if q >= 17:
            for r in lo:
                if 1 not in r[4][2]:
                    print(f"     {r[1]}: {r[2]} + {r[3]} = {r[0]}")
    print("the largest values, pairwise disjoint:", tops, "sum", sum(tops.values()))
    print("the largest values, loose:", ltops, "sum", sum(ltops.values()))
    print("247170 + the sum:", 247170 + sum(tops.values()), "; 246246 + the loose sum:", 246246 + sum(ltops.values()))
