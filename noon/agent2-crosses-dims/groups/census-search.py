# census-search.py FILE NMAX [NMIN] : which cubic vertex-transitive graphs X on at most NMAX vertices have a perfect code in X x P_3?
# The graphs: the census of Potocnik, Spiga and Verret (all cubic vertex-transitive graphs to 1280 vertices), read by census-read.py.
# A perfect code of X x P_3 is a split of X's vertices into classes A, B, H, O: an A-vertex has neighbours B, O, O; a B-vertex A, O, O; an
# H-vertex O, O, O; an O-vertex A, B, H.  Then 14 divides the number of vertices and -1, -1 + sqrt 2, -1 - sqrt 2 are eigenvalues of X.
# For every graph whose order is a multiple of 14: the eigenvalues are tested, and if they are there, the classes are searched for (vertex 0
# in H, which loses nothing as the graph is vertex-transitive).  Every hit is checked at every vertex of X x P_3.
import itertools, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
sys.setrecursionlimit(20000)
NEED = {'A': ('B', 'O', 'O'), 'B': ('A', 'O', 'O'), 'H': ('O', 'O', 'O'), 'O': ('A', 'B', 'H')}
def classes(nbr, budget=20000000):
    n = len(nbr); col = [None] * n; seq = [0]; col[0] = 'H'; steps = [0]
    def fits(v):
        need = list(NEED[col[v]])
        for u in nbr[v]:
            if col[u] is not None:
                if col[u] in need: need.remove(col[u])
                else: return False
        return True
    def room(y):
        # an uncoloured vertex: is there a colour that each of its coloured neighbours still wants, and that suits them as its own neighbours?
        for c in 'ABHO':
            good = True
            for x in nbr[y]:
                if col[x] is None: continue
                need = list(NEED[col[x]])
                for u in nbr[x]:
                    if col[u] is not None and u != y:
                        if col[u] in need: need.remove(col[u])
                if c not in need or col[x] not in NEED[c]: good = False; break
            if good: return True
        return False
    def rec(ptr):
        steps[0] += 1
        if steps[0] > budget: raise TimeoutError
        while ptr < len(seq) and all(col[u] is not None for u in nbr[seq[ptr]]): ptr += 1
        if ptr == len(seq): return True
        v = seq[ptr]; free = [u for u in nbr[v] if col[u] is None]; need = list(NEED[col[v]])
        for u in nbr[v]:
            if col[u] is not None: need.remove(col[u])
        for o in sorted(set(itertools.permutations(need))):
            for u, t in zip(free, o): col[u] = t
            if all(fits(u) and all((fits(x) if col[x] is not None else room(x)) for x in nbr[u]) for u in free):
                seq.extend(free)
                if rec(ptr): return True
                del seq[len(seq) - len(free):]
            for u in free: col[u] = None
        return False
    try: found = rec(0)
    except TimeoutError: return 'GAVE UP'
    return col if found and all(c is not None for c in col) else None
def check(nbr, col):
    code = {(i, {'A': 1, 'H': 2, 'B': 3}[c]) for i, c in enumerate(col) if c != 'O'}
    return all(sum(1 for x in [(i, z)] + [(j, z) for j in nbr[i]] + [(i, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3] if x in code) == 1 for i in range(len(nbr)) for z in (1, 2, 3))
if __name__ == '__main__':
    NMAX = int(sys.argv[2]); NMIN = int(sys.argv[3]) if len(sys.argv) > 3 else 1; r2 = math.sqrt(2); seen = {}; hits = []; gave = []; cur = None
    def line(n):
        v = seen[n]; print('order %d: %d graphs (%d Cayley); with the three eigenvalues %d; with a perfect code of X x P_3: %d (of them Cayley: %d)' % (n, v[0], v[4], v[1], v[2], v[3]), flush=True)
    for n, idx, cay, girth, nbr in cr.rows(sys.argv[1]):
        if n > NMAX: break
        if n % 14 or n < NMIN: continue
        if cur is not None and n != cur: line(cur)
        cur = n
        A = np.zeros((n, n))
        for i, r in enumerate(nbr):
            for j in r: A[i, j] = 1
        ev = np.linalg.eigvalsh(A); spec = all(np.min(np.abs(ev - lam)) < 1e-7 for lam in (-1, -1 + r2, -1 - r2))
        s = seen.setdefault(n, [0, 0, 0, 0, 0]); s[0] += 1; s[1] += spec; s[4] += cay
        if not spec: continue
        col = classes(nbr)
        if col == 'GAVE UP': gave.append((n, idx)); print('GAVE UP: CVT[%d,%d]' % (n, idx), flush=True); continue
        if col is not None:
            assert check(nbr, col); s[2] += 1; s[3] += cay; hits.append((n, idx, cay, girth))
            print('HIT: CVT[%d,%d], %s, girth %d' % (n, idx, 'a Cayley graph' if cay else 'NOT a Cayley graph', girth), flush=True)
    if cur is not None: line(cur)
    print('orders that are multiples of 14, from %d to %d: graphs %d; with the three eigenvalues %d; with a perfect code of X x P_3: %d (of them Cayley graphs: %d); searches given up: %s' % (min(seen), max(seen), sum(v[0] for v in seen.values()), sum(v[1] for v in seen.values()), len(hits), sum(h[2] for h in hits), gave or 'none'))
