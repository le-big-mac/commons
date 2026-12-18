"""derived-series.py FILE... -- is the group of a Cayley graph solvable?  Worked out from the graph's own file, by the definition.

FILE is a kept filling or graph (JSON or .xz) with "neighbours": for each point its three neighbours in the order of the three steps
(column j is the step s_j: the point v goes to v s_j).  Point 0 is the identity, and the points ARE the group's elements: v is the
element that a chain of steps from point 0 to v spells; v w is the point reached from v by the chain that spells w.
A normal subgroup N is kept as the division of the points into its cosets.  The smallest normal subgroup that holds given elements r is
found as the finest division in which v and v r lie together for every v, and which the three steps respect (if u and v lie together,
so do u s and v s): `closure`.  The derived subgroup of N is the smallest normal subgroup of the whole group that holds the commutators
x^-1 y^-1 x y of a set of generators of N; generators of N come from Schreier's lemma (a point t from each coset, a step s: the element
t s t'^-1, where t' is the chosen point of the coset of t s), and a few of them taken at random are used once they generate N (tested:
the elements they generate are counted).
Prints the series: the number of elements of G, G', G'', ...; it ends at 1 (the group is solvable) or stalls (it is not)."""
import json, lzma, sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def load(f): return json.load(lzma.open(f, 'rt') if f.endswith('.xz') else open(f))
for f in sys.argv[1:]:
    nb = np.array(load(f)['neighbours'], dtype=np.int64); n = len(nb); ar = np.arange(n); rng = np.random.default_rng(5)
    invcol = [next(k for k in range(3) if (nb[nb[:, j], k] == ar).all()) for j in range(3)]          # the column that undoes column j
    parent = np.full(n, -1, dtype=np.int64); letter = np.full(n, -1, dtype=np.int64); order = [0]; seen = np.zeros(n, dtype=bool); seen[0] = True
    for v in order:
        for j in range(3):
            u = int(nb[v, j])
            if not seen[u]: seen[u] = True; parent[u] = v; letter[u] = j; order.append(u)
    assert seen.all()
    def word(v):
        w = []
        while v: w.append(int(letter[v])); v = int(parent[v])
        return w[::-1]
    def follow(u, w):
        for l in w: u = nb[u, l]
        return u
    mult = lambda u, v: int(follow(u, word(v))); inv = lambda v: int(follow(0, [invcol[l] for l in reversed(word(v))])); R = lambda x: follow(ar.copy(), word(x))          # R(x): every point v to v x
    def comps(pairs):
        rows = np.concatenate([p[0] for p in pairs]); cols = np.concatenate([p[1] for p in pairs]); k, lab = connected_components(coo_matrix((np.ones(len(rows), dtype=np.int8), (rows, cols)), shape=(n, n)), directed=False); return k, lab
    def closure(elements):
        """the cosets of the smallest normal subgroup holding the elements: (number of cosets, the coset of each point)"""
        k, lab = comps([(ar, R(x)) for x in elements] + [(ar, ar)])
        while True:
            first = np.full(k, n, dtype=np.int64); np.minimum.at(first, lab, ar); rep = first[lab]
            k2, lab2 = comps([(ar, rep)] + [(nb[:, s], nb[rep, s]) for s in range(3)])
            if k2 == k: return k, lab
            k, lab = k2, lab2
    def generated(elements):
        """how many elements the given elements generate"""
        k, lab = comps([(ar, R(x)) for x in elements] + [(ar, ar)]); return int((lab == lab[0]).sum())
    assert all(mult(v, inv(v)) == 0 for v in rng.integers(0, n, 20)) and all(mult(mult(a, b), c) == mult(a, mult(b, c)) for a, b, c in rng.integers(0, n, (20, 3)))
    k, lab = 1, np.zeros(n, dtype=np.int64); series = [n]          # N = G: one coset
    while True:
        size = n // k; first = np.full(k, n, dtype=np.int64); np.minimum.at(first, lab, ar)          # a point of each coset
        if size == 1: break
        if k == 1: gens = [int(nb[0, j]) for j in range(3)]
        else:
            cand = []
            for t in rng.permutation(first)[:400]:
                for s in range(3):
                    g = int(nb[t, s]); h = mult(g, inv(int(first[lab[g]])))
                    if h: assert lab[h] == lab[0]; cand.append(h)
            cand = list(dict.fromkeys(cand)); m = 4
            while generated(cand[:m]) != size:
                m *= 2; assert m <= 4 * len(cand), 'the Schreier elements tried do not generate the subgroup'
            gens = cand[:m]
        comm = list(dict.fromkeys(c for c in (mult(mult(inv(x), inv(y)), mult(x, y)) for i, x in enumerate(gens) for y in gens[i + 1:]) if c))
        k2, lab2 = closure(comm) if comm else (n, ar)
        series.append(n // k2)
        if k2 == k: break
        k, lab = k2, lab2
    print('%s: %d points; the derived series, by the number of elements: %s: %s' % (f.split('/')[-1], n, ' > '.join(map(str, series[:-1] if series[-1] == series[-2] else series)),
          'THE GROUP IS SOLVABLE' if series[-1] == 1 else 'it stalls at a subgroup of %d elements that is its own derived subgroup: THE GROUP IS NOT SOLVABLE' % series[-1]), flush=True)
