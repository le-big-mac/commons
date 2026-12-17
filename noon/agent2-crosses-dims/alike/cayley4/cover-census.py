"""cover-census.py S6-FILE LINE H : the exact cover search (Knuth's Algorithm X on dictionaries; every cell of the pile of H layers in exactly
one cross) on one graph of the census: a third way to decide a graph, exhaustive, written apart from the mixed-integer program of
decide.py and from subspace.py (it is the search of alike/at4-cover.py of the study on crosses).  One point is put into the first
layer's centres from the start: the graphs of the census have all points alike, so if there is a packing there is one with a centre
at point 0 in layer 1 (a symmetry carries any centre of the first layer there).  Prints the answer and the number of choices tried;
it has no budget of its own (the caller's timeout is its limit).  The census file is DATA: read, never run."""
import sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import s6
sys.setrecursionlimit(1000000)
SRC, LINE, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); FIX = not (len(sys.argv) > 4 and sys.argv[4] == 'nofix')
def cover(nbr, h, first=None):
    n = len(nbr); cells = [(v, z) for v in range(n) for z in range(1, h + 1)]
    Y = {c: [c] + [(u, c[1]) for u in nbr[c[0]]] + [(c[0], z) for z in (c[1] - 1, c[1] + 1) if 1 <= z <= h] for c in cells}
    X = {c: set() for c in cells}
    for o, items in Y.items():
        for it in items: X[it].add(o)
    tried = [0]; sol = []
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
    def solve():
        if not X: return True
        c = min(X, key=lambda c: len(X[c]))
        for r in sorted(X[c]):
            tried[0] += 1; sol.append(r); cols = select(r)
            if solve(): return True
            deselect(r, cols); sol.pop()
        return False
    if first is not None: sol.append(first); select(first)
    return solve(), tried[0], list(sol)
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
with open(SRC, 'rb') as f:
    for no, line in enumerate(f, 1):
        if no == LINE: break
    else: raise SystemExit('the file has no line %d' % LINE)
nbr = s6.neighbours(line); t0 = time.time(); ans, tried, sol = cover(nbr, H, (0, 1) if FIX else None)
if ans: assert check(nbr, H, sol)
print('%s line %d, %d points, %d layers: %s by the exact cover search%s; choices tried: %d (%.0f s)' % (SRC.split('/')[-1], LINE, len(nbr), H, 'A PERFECT PACKING (checked from the definition)' if ans else 'NONE', ' with a centre put at point 0 of the first layer' if FIX else '', tried, time.time() - t0), flush=True)
