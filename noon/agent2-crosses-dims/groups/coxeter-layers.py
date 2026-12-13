# coxeter-layers.py [HMAX [SECONDS]] : the Coxeter graph times a path of h points, for h = 1, 2, ..., HMAX: is there a perfect code (a filling
# of the h layers with crosses)?  A plain exact-cover search (Knuth's Algorithm X): the things to cover are the 28 h points, the sets are the
# crosses (a point with its three neighbours in its layer and the same point in the layers next to it).  For h = 2 and h = 4 there are also
# reasons by hand: with two layers every cross has five points and 56 is not a multiple of five; four layers: the write-up's section 14.
# A search that passes SECONDS without an answer is given up and said so.
import itertools, sys, time
sys.setrecursionlimit(100000)
HMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6; LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
LINES = [frozenset(((i + 1) % 7, (i + 2) % 7, (i + 4) % 7)) for i in range(7)]
V = [frozenset(t) for t in itertools.combinations(range(7), 3) if frozenset(t) not in LINES]; ix = {v: i for i, v in enumerate(V)}
nbr = [[ix[u] for u in V if not (u & v)] for v in V]; assert len(V) == 28 and all(len(r) == 3 for r in nbr)
def cross(v, z, h): return [(v, z)] + [(u, z) for u in nbr[v]] + [(v, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= h]
def search(h, limit):
    Y = {(v, z): cross(v, z, h) for v in range(28) for z in range(1, h + 1)}; X = {p: set() for p in Y}
    for r, pts in Y.items():
        for p in pts: X[p].add(r)
    t0 = time.time(); sol = []
    def select(r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].remove(i)
            cols.append(X.pop(j))
        return cols
    def deselect(r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j: X[k].add(i)
    def go():
        if time.time() - t0 > limit: raise TimeoutError
        if not X: return True
        c = min(X, key=lambda c: len(X[c]))
        for r in sorted(X[c]):
            sol.append(r); cols = select(r)
            if go(): return True
            deselect(r, cols); sol.pop()
        return False
    try: found = go()
    except TimeoutError: return None, time.time() - t0
    if found:
        code = set(sol); assert all(sum(1 for q in cross(v, z, h) if q in code) == 1 for v in range(28) for z in range(1, h + 1))
        return sorted(sol), time.time() - t0
    return False, time.time() - t0
for h in range(1, HMAX + 1):
    res, dt = search(h, LIMIT)
    if res is None: print('%d layer%s: %d points; the search was given up after its time limit: not decided' % (h, '' if h == 1 else 's', 28 * h), flush=True)
    elif res is False: print('%d layer%s: %d points; NO perfect code (the search ended)' % (h, '' if h == 1 else 's', 28 * h), flush=True)
    else: print('%d layer%s: %d points; a perfect code with %d crosses (%s), checked at every point' % (h, '' if h == 1 else 's', 28 * h, len(res), ', '.join('%d in layer %d' % (sum(1 for r in res if r[1] == z), z) for z in range(1, h + 1))), flush=True)
