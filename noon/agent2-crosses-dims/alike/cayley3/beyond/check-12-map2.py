"""cubic/beyond/check-12-map2.py : THE CONSTRUCTION'S OWN covering map of the graph of beyond/check-12.kind-I.259308-points.h-3.packing.json onto
the Coxeter graph, written out for a checker.  The graph is built again from the data kept in the file (the three steps on the
twelve cosets and the elements h), by data-search.py's own definitions; it must come out as the file's graph, point for point;
the map p (the pair that an element makes of the pair (coset 0, identity) is (i, d); p = d(y_class(i))) is checked to be a
covering from the definition and written, with the Coxeter graph as used here (28 lists of three neighbours), to
beyond/check-12.259308-points.map.json."""
import json, sys
B = '/home/agent2/cayley-census/cubic/beyond/'
src = open(B + 'data-search.py', encoding='utf-8').read(); cut = src.index('t0 = time.time(); tally = {}; example = {}'); sys.argv = ['data-search.py', '3']; exec(compile(src[:cut], 'data-search.py (its definitions)', 'exec'))
g = json.load(open(B + 'check-12.kind-I.259308-points.h-3.packing.json')); X = g['neighbours']; n = len(X); S = 'abc'; INVS = {'a': 'a', 'b': 'b', 'c': 'c'}
perm = g['steps on the cosets']; hkey = [key for key in g if key.startswith('elements h')][0]; h = {(int(key.split(',')[0]), key.split(',')[1]): v for key, v in g[hkey].items()}; assert len(h) == 3 * k and all(len(perm[s]) == k for s in S)
gens = group_gens(S, INVS, perm, h); e = tuple(range(14 * k)); index = {e: 0}; elems = [e]; nbr = []
for x in elems:
    row = []
    for s in S:
        yv = tuple(gens[s][x[w]] for w in range(14 * k))
        if yv not in index: index[yv] = len(elems); elems.append(yv)
        row.append(index[yv])
    nbr.append(row)
assert len(elems) == n and nbr == X, 'the graph built again is not the file\'s graph'
p = [Dg[x[0] % 14][y[cls[x[0] // 14]]] for x in elems]; assert all(sorted(p[u] for u in X[v]) == sorted(C[p[v]]) for v in range(n)) and set(p) == set(range(28))
print('the graph built again from the data in the file is the file\'s graph, point for point (%d points); the construction\'s map onto the Coxeter graph IS A COVERING by the definition; every point of the Coxeter graph has %s points over it' % (n, sorted({p.count(z) for z in range(28)})))
json.dump({'what': 'the covering map of the construction, for the graph of check-12.kind-I.259308-points.h-3.packing.json, onto the Coxeter graph', 'coxeter graph: the three neighbours of each of its 28 points': C, 'image of each of the 259308 points': p}, open(B + 'check-12.259308-points.map.json', 'w'))
print('written: beyond/check-12.259308-points.map.json')
