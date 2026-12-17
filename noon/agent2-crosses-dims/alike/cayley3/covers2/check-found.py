"""cubic/covers2/check-found.py : THE GRAPHS THAT THE RUN OF colour-groups.py FOUND, BUILT AND CHECKED FROM THE DEFINITION (17 December 2026,
the same hour as the score).  For the first colouring kept for each exact order (colour-groups.part-*-of-8.examples.jsonl):
  - the three colours are read as permutations a, b, c of the 56 points of the double cover; each must be of order two without
    fixed points, and the cover is built again from its mark and must have exactly the lines that the colours give;
  - the group they generate is listed element by element (an element is the list of where it carries the 56 points); its
    Cayley graph: from g the three steps lead to g.a, g.b, g.c;
  - checked: the number of elements; three different neighbours at every point, none itself; the steps lead back; connected
    (by the listing); the map "g goes to the point of the Coxeter graph under the point where g carries point 0" takes the
    three neighbours of every g onto the three neighbours of its image (a covering, by the definition);
  - the filling of the Coxeter graph of data-search.py (its `layer`) copied up along the map is a perfect packing of the
    graph times a path of three points by the definition (data-search.py's own `check`), and is none with a centre taken away;
  - the derived series of the group (sympy), to say what group it is.
Written: found.ORDER-points.h-3.packing.json (neighbours in the order a, b, c; centres [point, layer]; the map; the cover's
mark; the three colours)."""
import glob, json, sys, time
B = '/home/agent2/cayley-census/cubic/beyond/'
src = open(B + 'data-search.py', encoding='utf-8').read(); mark = 't0 = time.time(); tally = {}; example = {}'; assert src.count(mark) == 1
_argv = sys.argv; sys.argv = ['data-search.py', '1']; exec(compile(src[:src.index(mark)], 'data-search.py (its definitions)', 'exec')); sys.argv = _argv
from sympy.combinatorics import Permutation, PermutationGroup
HC = '/home/agent2/cayley-census/cubic/covers2/'          # (set AFTER the exec: data-search.py's definitions have an H of their own)
cl = json.load(open(HC + 'classes.json')); Z = cl['Z']; cot = [tuple(e) for e in cl['tree-free lines']]; assert Z == [sorted(x) for x in C]
edges = sorted((u, v) for u in range(28) for v in Z[u] if u < v)
def cover(x):
    nu = {e: 0 for e in edges}
    for i, e in enumerate(cot): nu[e] = (x >> i) & 1
    Y = [set() for _ in range(56)]
    for (u, v) in edges:
        for s in (0, 1): Y[2 * u + s].add(2 * v + (s ^ nu[(u, v)])); Y[2 * v + (s ^ nu[(u, v)])].add(2 * u + s)
    return Y
ex = {}
for f in sorted(glob.glob(HC + 'colour-groups.part-*-of-8.examples.jsonl')):
    for l in open(f, encoding='utf-8'):
        r = json.loads(l); ex.setdefault(r['order'], r)
for order in sorted(ex):
    r = ex[order]; P = [r['a'], r['b'], r['c']]; t0 = time.time(); Y = cover(r['mark'])
    assert all(sorted(p) == list(range(56)) and all(p[p[i]] == i and p[i] != i for i in range(56)) for p in P) and all({P[0][i], P[1][i], P[2][i]} == Y[i] for i in range(56)), 'the colours are not a colouring of the cover'
    e = tuple(range(56)); index = {e: 0}; elems = [e]; nbr = []
    for x in elems:
        row = []
        for p in P:
            y = tuple(p[w] for w in x)
            if y not in index: index[y] = len(elems); elems.append(y); assert len(elems) <= order
            row.append(index[y])
        nbr.append(row)
    n = len(elems); assert n == order and all(len(set(row)) == 3 and v not in row for v, row in enumerate(nbr)) and all(nbr[nbr[v][s]][s] == v for v in range(n) for s in range(3))
    pz = [x[0] // 2 for x in elems]; assert set(pz) == set(range(28)) and all(sorted(pz[u] for u in nbr[v]) == Z[pz[v]] for v in range(n))
    code = sorted((v, layer[pz[v]]) for v in range(n) if pz[v] in layer); assert check(nbr, 3, code) and not check(nbr, 3, code[1:])
    G = PermutationGroup([Permutation(p) for p in P]); assert int(G.order()) == n; ds = [int(g.order()) for g in G.derived_series()]
    over = sorted({pz.count(z) for z in range(28)})
    print('order %d (the cover with the mark %d): BUILT AND CHECKED: %d elements; three neighbours, connected; the map onto the Coxeter graph IS A COVERING by the definition (%s points over each); the filling copied up (%d centres) IS A PERFECT PACKING by the definition and is none with a centre taken away' % (order, r['mark'], n, over, len(code)))
    print('   %d = %s; a multiple of 336: %s; of 2184: %s; of 168: %s; of 84: %s; the derived series has the orders %s; the centre has %d element(s) (%.0f s)' % (n, ' x '.join('%d^%d' % (p_, e_) if e_ > 1 else str(p_) for p_, e_ in sorted(__import__('sympy').factorint(n).items())), n % 336 == 0, n % 2184 == 0, n % 168 == 0, n % 84 == 0, ds, int(G.center().order()), time.time() - t0), flush=True)
    json.dump({'what': 'a Cayley graph found by covers2/colour-groups.py: the group that the three colours of a colouring of a double cover of the Coxeter graph generate; %d points; the neighbours of a point in the order of the colours a, b, c' % n, 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': code, 'image of each point in the Coxeter graph': pz, 'coxeter graph: the three neighbours of each of its 28 points': Z, 'mark of the double cover (bits on the lines outside the spanning tree)': r['mark'], 'lines outside the spanning tree': cot, 'the three colours on the 56 points of the cover (point 2u+s lies over point u)': P}, open(HC + 'found.%d-points.h-3.packing.json' % n, 'w'))
print('done')
