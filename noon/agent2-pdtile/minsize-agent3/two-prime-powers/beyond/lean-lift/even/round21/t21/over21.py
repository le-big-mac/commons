"""Role T21, after the referees' reports.  The setting M when S_3, S_5, S_7 are NOT pairwise disjoint: an upper table
for |Z_q|.  Three admissible pairs would be three pairwise disjoint sets, so at most two pairs are admissible; two
admissible pairs share a prime c, and the two other sets a, b meet (so, if both lie in pieces, in one piece).  For
every structure of a level of q (zq21's loops) and every placement: value = |F_q(empty)| + |F_q({a,c})| [a, c in
pieces] + |F_q({b,c})| [b, c in pieces], with room in a piece for the larger of a, b (they may lie inside one another)
and for c beside them; and the values with one pair only.  Sizes by zq21.F (Proposition M2 (c), (d))."""
from itertools import product
import zq21
M = 21
def structures(q):
    for r in range(0, q):
        k = q - r
        for tsum in (range(2 * r, M - k + 1) if r else [0]):
            for Ts in (zq21.parts_min2(tsum) if r else [()]):
                if len(Ts) != r: continue
                R = M - k - tsum
                if R == 1: continue
                for Us in zq21.parts_min2(R): yield k, Ts, Us
def name(k, Ts, Us): return '((%s1^%d); %d)' % (''.join('%d,' % t for t in Ts), k, sum(Us))
for q in (11, 13, 17, 19):
    vals = {}
    for k, Ts, Us in structures(q):
        sizes = list(Ts) + list(Us); f0 = zq21.F(q, Ts, Us, {}, ())
        for (a, b, c) in ((5, 7, 3), (3, 7, 5), (3, 5, 7)):          # a, b meet; c is disjoint from both
            for pa, pb, pc in product([None] + list(range(len(sizes))), repeat=3):
                if pa is not None and pb is not None and pa != pb: continue
                ok = True
                for j in range(len(sizes)):
                    need = max((a - 1) if pa == j else 0, (b - 1) if pb == j else 0) + ((c - 1) if pc == j else 0)
                    if need > sizes[j]: ok = False
                if not ok: continue
                place = {a: pa, b: pb, c: pc}; v = f0; terms = []
                for x in (a, b):
                    if place[x] is not None and pc is not None:
                        P = tuple(sorted((x, c))); t = zq21.F(q, Ts, Us, place, P); v += t
                        if t: terms.append((P, t))
                vals.setdefault(v, set()).add((name(k, Ts, Us), tuple(sorted(terms))))
    top = sorted(vals, reverse=True)
    print('q = %d, not pairwise disjoint: the values from the top: %s' % (q, top[:6]))
    for v in top[:3]:
        for nm, terms in sorted(vals[v]): print('   %d : %s, F(empty) = %d, pairs %s' % (v, nm, v - sum(t for P, t in terms), list(terms)))
