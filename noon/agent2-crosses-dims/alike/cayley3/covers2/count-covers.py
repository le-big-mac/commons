"""cubic/covers2/count-covers.py : A COUNT BEFORE ANY SEARCH (17 December 2026).  The double covers of the Coxeter graph Z (28 points,
42 lines): a cover is given by a 0/1 mark on each of the 15 lines outside a spanning tree (the mark says whether the line
changes the sheet); the mark all 0 is two separate copies of Z and is left out.  Two covers that a symmetry of Z carries onto
each other are the same: the 32,767 marks fall into classes under the 336 symmetries, and one mark is kept for each class.
For the first few classes: the number of ways to colour the lines of the cover with three colours so that the three lines at
every point have three colours (the colours at one point fixed, so that renaming the colours gives nothing new).
NO GROUP IS WORKED OUT HERE: only how many covers and colourings there are."""
import json, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'
src = open(B + 'data-search.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; example = {}'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['data-search.py', '1']; exec(compile(src[:src.index(mark)], 'data-search.py (its definitions)', 'exec')); sys.argv = _argv
Z = [sorted(x) for x in C]; assert len(Z) == 28 and all(len(x) == 3 for x in Z) and len(autos) == 336
edges = sorted((u, v) for u in range(28) for v in Z[u] if u < v); assert len(edges) == 42; eidx = {e: i for i, e in enumerate(edges)}
seen = {0}; tree = set(); order = [0]
for u in order:
    for v in Z[u]:
        if v not in seen: seen.add(v); order.append(v); tree.add((min(u, v), max(u, v)))
cot = [e for e in edges if e not in tree]; assert len(cot) == 15
parent = {}
for (u, v) in tree: pass
adjT = {u: [] for u in range(28)}
for (u, v) in tree: adjT[u].append(v); adjT[v].append(u)
def gauge(nu):
    """nu: dict line -> 0/1 on all 42 lines; returns the 15 bits on the lines outside the tree after making the tree's lines 0"""
    pot = {0: 0}; todo = [0]
    for u in todo:
        for v in adjT[u]:
            if v not in pot: pot[v] = pot[u] ^ nu[(min(u, v), max(u, v))]; todo.append(v)
    return sum((nu[e] ^ pot[e[0]] ^ pot[e[1]]) << i for i, e in enumerate(cot))
def from_bits(x):
    nu = {e: 0 for e in edges}
    for i, e in enumerate(cot): nu[e] = (x >> i) & 1
    return nu
t0 = time.time(); rep = {}; classes = []
for x in range(1, 1 << 15):
    if x in rep: continue
    nu = from_bits(x); orb = set()
    for al in autos:
        mu = {}
        for (u, v) in edges: a, b = al[u], al[v]; mu[(min(a, b), max(a, b))] = nu[(u, v)]
        orb.add(gauge(mu))
    for y in orb: rep[y] = x
    classes.append((x, len(orb)))
assert sum(n for x, n in classes) == (1 << 15) - 1
print('the double covers of the Coxeter graph: %d marks, %d classes under its %d symmetries (%.0f s); the sizes of the classes: %s' % ((1 << 15) - 1, len(classes), len(autos), time.time() - t0, sorted(n for x, n in classes)))
json.dump({'tree-free lines': cot, 'classes (mark, size)': classes, 'Z': Z}, open('/home/agent2/cayley-census/cubic/covers2/classes.json', 'w'))
def cover(x):
    nu = from_bits(x); Y = [[] for _ in range(56)]
    for (u, v) in edges:
        for s in (0, 1): Y[2 * u + s].append(2 * v + (s ^ nu[(u, v)])); Y[2 * v + (s ^ nu[(u, v)])].append(2 * u + s)
    assert all(len(set(r)) == 3 for r in Y); return Y
def colourings(Y):
    n = len(Y); E = sorted((u, v) for u in range(n) for v in Y[u] if u < v); col = {}; cnt = 0
    for i, v in enumerate(sorted(Y[0])): col[(0, v)] = i
    inc = {u: [(min(u, v), max(u, v)) for v in Y[u]] for u in range(n)}
    def rec():
        nonlocal cnt
        best = None
        for u in range(n):
            free = [e for e in inc[u] if e not in col]
            if free:
                used = {col[e] for e in inc[u] if e in col}; opts = len(free)
                if best is None or opts < best[0]: best = (opts, u, free, used)
                if opts == 1: break
        if best is None: cnt += 1; return
        _, u, free, used = best; e = free[0]; w = e[0] if e[1] == u else e[1]; usedw = {col[f] for f in inc[w] if f in col}
        for c in range(3):
            if c not in used and c not in usedw: col[e] = c; rec(); del col[e]
    rec(); return cnt
for x, nsize in classes[:6]:
    t1 = time.time(); c = colourings(cover(x)); print('   the cover with the mark %d (a class of %d marks): %d colourings (%.1f s)' % (x, nsize, c, time.time() - t1), flush=True)
