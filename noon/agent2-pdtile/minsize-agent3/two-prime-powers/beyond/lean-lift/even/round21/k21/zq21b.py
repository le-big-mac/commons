"""Role K21.  A second computation of the table of Lemma Z21, written apart from zq21.py (it imports nothing from it
for the values): the structures of a first live level of q are generated as partitions of the twenty-one elements into
q occupied subclasses of the full group (sizes >= 1, at least one of size 1 -- that is forced: q sizes >= 2 would be
2q > 21 elements) and outside classes (sizes >= 1; a class of ONE element outside the full group is kept here and
gives the value 0); the number of signings of each set F_q(P; v, e) is counted by going through the sign patterns of
the free elements of every piece (no binomial formula).  Compared with zq21.table and zq21.loose at the end.
Also printed: every structure of 17 and of 19 with |F(empty)| and the largest term of each pair placed alone."""
from itertools import product
from functools import lru_cache
import zq21
M = 21
def partitions(total, parts, minpart, maxpart=None):
    """partitions of total into exactly `parts` parts >= minpart, largest first"""
    if maxpart is None: maxpart = total
    if parts == 0:
        if total == 0: yield ()
        return
    for first in range(min(maxpart, total - minpart * (parts - 1)), minpart - 1, -1):
        for rest in partitions(total - first, parts - 1, minpart, first): yield (first,) + rest
def anyparts(total, maxpart=None):
    """all partitions of total into parts >= 1"""
    if maxpart is None: maxpart = total
    if total == 0: yield (); return
    for first in range(min(maxpart, total), 0, -1):
        for rest in anyparts(total - first, first): yield (first,) + rest
@lru_cache(None)
def brute(free, target):
    """signings of `free` elements with sum `target`, by going through all of them"""
    if free < 0: return 0
    return sum(1 for s in product((1, -1), repeat=free) if sum(s) == target)
def value(q, group, outside, place):
    """|Z_q| by M2 (c) and M3 (a): pieces = the subclasses of the full group with >= 2 elements and the outside
    classes; place: prime -> index of its piece or None; the three sets are pairwise disjoint"""
    if any(u == 1 for u in outside): return 0, {}
    pieces = [(t, 1) for t in group if t >= 2] + [(u, 0) for u in outside]
    tot = 0; terms = {}
    for P in ((), (3, 5), (3, 7), (5, 7)):
        if any(place[p] is None for p in P): continue
        x = 0
        for v in (1, -1):
            for es in product((1, -1), repeat=len(P)):
                w = 1
                for j, (size, isT) in enumerate(pieces):
                    free = size - sum(p - 1 for p in P if place[p] == j)
                    w *= brute(free, v * isT + sum(e for p, e in zip(P, es) if place[p] == j))
                x += w
        tot += x; terms[P] = x
    return tot, terms
def all_structures(q):
    out = []
    for g in range(q, M + 1):
        for group in partitions(g, q, 1):
            for outside in anyparts(M - g): out.append((group, outside))
    return out
if __name__ == '__main__':
    for q in (11, 13, 17, 19):
        st = all_structures(q); assert all(1 in g for g, o in st)
        vals = {}; n_pl = 0
        for group, outside in st:
            pieces = [t for t in group if t >= 2] + list(outside)
            for pl in product([None] + list(range(len(pieces))), repeat=3):
                place = dict(zip((3, 5, 7), pl))
                if any(sum(p - 1 for p in (3, 5, 7) if place[p] == j) > pieces[j] for j in range(len(pieces))): continue
                v, terms = value(q, group, outside, place); n_pl += 1
                key = (tuple(t for t in group if t >= 2), outside)
                vals.setdefault(key, set()).add(v)
        # against zq21.table: the same set of values for every structure (zq21 leaves out the structures with an outside class of one element: value 0 here)
        tb = {}
        for t in zq21.table(q): tb.setdefault((t[3][1], t[3][2]), set()).add(t[0])
        for key, vs in vals.items():
            if 1 in key[1]: assert vs == {0}, (q, key, vs)
            else: assert tb[key] == vs, (q, key, tb.get(key), vs)
        assert set(tb) == {k for k in vals if 1 not in k[1]}
        allv = sorted({v for vs in vals.values() for v in vs}, reverse=True)
        tops = sorted(((max(vs), k) for k, vs in vals.items()), reverse=True)[:3]
        print('q = %d: structures (an outside class of one element allowed): %d, of them without such a class: %d; with placements: %d; the values from the top: %s; the largest by structure: %s; EQUAL to zq21.table structure by structure (asserted)' % (q, len(st), len(tb), n_pl, allv[:8], tops))
    for q in (17, 19):
        lo = zq21.loose(q)
        print('q = %d, every structure without an outside class of one element: |F(empty)| + the largest |F(pair)| for (3,5), (3,7), (5,7) placed alone:' % q)
        for s, (v, terms) in sorted(lo.items(), key=lambda kv: -kv[1][0]):
            f0 = v - sum(terms); g = tuple(s[1]) + (1,) * s[0]
            assert f0 == value(q, g, s[2], {3: None, 5: None, 7: None})[0]
            print('   %s: %d + %s = %d' % (zq21.sname(*s), f0, terms, v))
