# treecode.py KMAX HMAX : for which numbers of layers h does (the tree in which every point has k neighbours) times (a path of h points) have a
# perfect code?  If a graph in which every point has k neighbours has one times a path of h points, so has the tree (the tree covers the
# graph, and a perfect code lifts along a covering); so a "no" here is a "no" for every such graph, finite or not.
# A point's TYPE is the set of layers in which a code vertex stands over it: layers at least three apart.  A point of type P is covered by its
# own column in the layers of P and next to them; every other layer must be taken by exactly one neighbour's type, and no neighbour's type may
# hold a layer that P's column covers.  So the k neighbours' types split the layers left over by P.  On a tree a code exists exactly when the
# types can be handed out from a root: the pair (type Q, with parent of type P) is "good" when Q's neighbours can be chosen with P among them
# and all others good in their turn (the largest set of pairs with that property, found by striking out).
import itertools, sys
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5; HMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
def types(h):
    out = [()]
    def rec(start, cur):
        for z in range(start, h + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def left_over(P, h):
    cov = set()
    for z in P: cov |= {z - 1, z, z + 1}
    return [z for z in range(1, h + 1) if z not in cov]
def splits(U, k):
    """the ways to split the layers U among k neighbours, each neighbour's layers at least three apart; as sorted tuples of types"""
    res = set(); slots = [[] for _ in range(k)]
    def rec(i):
        if i == len(U): res.add(tuple(sorted(tuple(s) for s in slots))); return
        z = U[i]; seen_empty = False
        for s in slots:
            if not s:
                if seen_empty: continue                      # empty slots are alike
                seen_empty = True
            elif z - s[-1] < 3: continue
            s.append(z); rec(i + 1); s.pop()
    rec(0); return res
def decide(k, h):
    T = types(h); M = {P: splits(left_over(P, h), k) for P in T}
    good = {(Q, P) for Q in T for m in M[Q] for P in set(m)}          # every pair that occurs at all
    while True:
        bad = set()
        for (Q, P) in good:
            ok = False
            for m in M[Q]:
                if P not in m: continue
                rest = list(m); rest.remove(P)
                if all((R, Q) in good for R in rest): ok = True; break
            if not ok: bad.add((Q, P))
        if not bad: break
        good -= bad
    roots = [P for P in T if any(all((R, P) in good for R in m) for m in M[P])]
    return bool(roots), len(T), sorted(roots, key=lambda P: (len(P), P))[:3]
for k in range(2, KMAX + 1):
    yes = []; row = []
    for h in range(1, HMAX + 1):
        ok, nt, roots = decide(k, h); row.append('%d:%s' % (h, 'yes' if ok else 'no')); yes += [h] if ok else []
    print('k = %d neighbours at every point: layers h with a perfect code of (tree) x P_h, for h = 1..%d: %s   [%s]' % (k, HMAX, yes or 'none', ' '.join(row)), flush=True)
