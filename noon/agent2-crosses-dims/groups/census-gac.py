# census-gac.py FILE NMAX [NMIN] | census-gac.py FILE only N,I N,I ... : the same question as census-search.py (which cubic vertex-transitive
# graphs X of the census have a perfect code of X x P_3?), by ANOTHER search: every vertex keeps the set of classes still open to it, and
# after each choice the sets are cut down until, for every vertex, each class left open to it or to a neighbour still fits one of the
# thirteen allowed patterns (a vertex's class with its three neighbours' classes in some order).  It does not use the eigenvalue test at all,
# so it also checks that test; and it has no step budget: every graph gets an answer.
import itertools, sys
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
sys.setrecursionlimit(20000)
BIT = {'A': 1, 'B': 2, 'H': 4, 'O': 8}; NEED = {'A': 'BOO', 'B': 'AOO', 'H': 'OOO', 'O': 'ABH'}
TUPLES = sorted(set((BIT[c],) + tuple(BIT[x] for x in perm) for c in NEED for perm in itertools.permutations(NEED[c]))); assert len(TUPLES) == 13
def solve(nbr):
    n = len(nbr); dom = [15] * n; dom[0] = BIT['H']                       # vertex 0 in H: no loss in a vertex-transitive graph
    def propagate(dom, queue):
        inq = set(queue)
        while queue:
            v = queue.pop(); inq.discard(v)
            a, b, c = nbr[v]; dv, da, db, dc = dom[v], dom[a], dom[b], dom[c]; nv = na = nb_ = nc = 0
            for t in TUPLES:
                if t[0] & dv and t[1] & da and t[2] & db and t[3] & dc: nv |= t[0]; na |= t[1]; nb_ |= t[2]; nc |= t[3]
            if not nv: return False
            for x, new in ((v, nv), (a, na), (b, nb_), (c, nc)):
                if new != dom[x]:
                    dom[x] = new
                    for y in [x] + nbr[x]:
                        if y not in inq: inq.add(y); queue.append(y)
        return True
    nodes = [0]
    def rec(dom):
        nodes[0] += 1
        best = -1; bs = 9
        for v in range(n):
            s = bin(dom[v]).count('1')
            if 1 < s < bs: best, bs = v, s
            if bs == 2: break
        if best < 0: return dom
        for bit in (1, 2, 4, 8):
            if dom[best] & bit:
                d2 = list(dom); d2[best] = bit
                if propagate(d2, [best] + nbr[best]):
                    r = rec(d2)
                    if r: return r
        return None
    if not propagate(dom, list(range(n))): return None, nodes[0]
    r = rec(dom)
    return (['ABHO'[(1, 2, 4, 8).index(x)] for x in r] if r else None), nodes[0]
def check(nbr, col):
    code = {(i, {'A': 1, 'H': 2, 'B': 3}[c]) for i, c in enumerate(col) if c != 'O'}
    return all(sum(1 for x in [(i, z)] + [(j, z) for j in nbr[i]] + [(i, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3] if x in code) == 1 for i in range(len(nbr)) for z in (1, 2, 3))
if __name__ == '__main__':
    only = None
    if sys.argv[2] == 'only': only = {tuple(int(x) for x in a.split(',')) for a in sys.argv[3:]}; NMAX = max(n for n, _ in only); NMIN = 1
    else: NMAX = int(sys.argv[2]); NMIN = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    seen = {}; hits = []; cur = None; most = 0
    def line(n):
        v = seen[n]; print('order %d: %d graphs (%d Cayley); with a perfect code of X x P_3: %d (of them Cayley: %d)' % (n, v[0], v[1], v[2], v[3]), flush=True)
    for n, idx, cay, girth, nbr in cr.rows(sys.argv[1]):
        if n > NMAX: break
        if n % 14 or n < NMIN or (only is not None and (n, idx) not in only): continue
        if cur is not None and n != cur: line(cur)
        cur = n; s = seen.setdefault(n, [0, 0, 0, 0]); s[0] += 1; s[1] += cay
        col, nodes = solve(nbr); most = max(most, nodes)
        if only is not None: print('CVT[%d,%d] (%s, girth %d): %s; choices tried: %d' % (n, idx, 'Cayley' if cay else 'not Cayley', girth, 'HAS a perfect code times P_3' if col else 'has none', nodes), flush=True)
        if col:
            assert check(nbr, col); s[2] += 1; s[3] += cay; hits.append((n, idx, cay, girth))
            if only is None: print('HIT: CVT[%d,%d], %s, girth %d' % (n, idx, 'a Cayley graph' if cay else 'NOT a Cayley graph', girth), flush=True)
    if cur is not None and only is None: line(cur)
    if only is None: print('orders that are multiples of 14, from %d to %d: graphs %d (Cayley %d); with a perfect code of X x P_3: %d (of them Cayley graphs: %d); the most choices tried on one graph: %d' % (min(seen), max(seen), sum(v[0] for v in seen.values()), sum(v[1] for v in seen.values()), len(hits), sum(h[2] for h in hits), most))
