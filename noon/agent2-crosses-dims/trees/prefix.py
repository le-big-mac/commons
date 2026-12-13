# prefix.py KMAX MMAX : a way to settle ALL numbers of layers at once.  Look only at the lowest m layers of (tree with k neighbours) x P_h, h > m:
# every point of layers 1..m must be covered exactly once, and a code vertex in layer m + 1 may help to cover layer m; nothing is asked of
# layer m + 1 itself or of anything above.  If even this cannot be done on the tree, then no graph in which every point has k neighbours has a
# perfect code times a path of h points for ANY h > m.  (A perfect code of X x P_h, cut down to the layers 1..m+1 and lifted to the tree, would
# do it.)  Types are the sets of layers among 1..m+1 that hold a code vertex over a point, at least three apart; the rest as in treecode.py.
import itertools, sys
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3; MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
def types(top):
    out = [()]
    def rec(start, cur):
        for z in range(start, top + 1):
            out.append(tuple(cur + [z])); rec(z + 3, cur + [z])
    rec(1, []); return out
def decide(k, m):
    T = types(m + 1)
    def cover(P): return {z for p in P for z in (p - 1, p, p + 1) if 1 <= z <= m}
    by_low = {}
    for Q in T: by_low.setdefault(tuple(z for z in Q if z <= m), []).append(Q)          # a type and the same type with layer m + 1 added
    def splits(U):
        res = set(); slots = [[] for _ in range(k)]
        def rec(i):
            if i == len(U): res.add(tuple(sorted(tuple(s) for s in slots))); return
            z = U[i]; seen_empty = False
            for s in slots:
                if not s:
                    if seen_empty: continue
                    seen_empty = True
                elif z - s[-1] < 3: continue
                s.append(z); rec(i + 1); s.pop()
        rec(0); return res
    M = {}
    for P in T:
        U = [z for z in range(1, m + 1) if z not in cover(P)]; ms = set()
        for low in splits(U):
            # each neighbour's layers among 1..m are fixed by the split; layer m + 1 may be added to a neighbour's type where the type allows
            # it.  Two things that hold in every perfect code of a higher pile are kept (they only use that layer m + 1 exists): if this
            # point's own column covers its layer m + 1 (a code vertex in layer m or m + 1 over it), no neighbour has one in layer m + 1;
            # and never two neighbours.  Nothing else is asked of layer m + 1.
            own = (m in P) or ((m + 1) in P)
            choices = [[Q for Q in by_low[l] if not ((m + 1) in Q and own)] for l in low]
            for combo in itertools.product(*choices):
                if sum(1 for Q in combo if (m + 1) in Q) <= 1: ms.add(tuple(sorted(combo)))
        M[P] = ms
    good = {(Q, P) for Q in T for mm in M[Q] for P in set(mm)}
    while True:
        bad = set()
        for (Q, P) in good:
            ok = False
            for mm in M[Q]:
                if P not in mm: continue
                rest = list(mm); rest.remove(P)
                if all((R, Q) in good for R in rest): ok = True; break
            if not ok: bad.add((Q, P))
        if not bad: break
        good -= bad
    return any(all((R, P) in good for R in mm) for P in T for mm in M[P]), len(T)
for k in range(2, KMAX + 1):
    row = []
    for m in range(1, MMAX + 1):
        ok, nt = decide(k, m); row.append('%d:%s' % (m, 'can' if ok else 'CANNOT'))
    print('k = %d: the lowest m layers of a pile higher than m, m = 1..%d: %s' % (k, MMAX, ' '.join(row)), flush=True)
