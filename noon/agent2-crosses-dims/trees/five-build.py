# five-build.py SOLUTION.json OUT.json [SEED] : an explicit finite graph from a solution written out by five-configs.py.
# As many points of each configuration as its share asks (the common denominator, doubled if the half-joinings from the empty kind to
# itself would be odd in number); the half-joinings (P -> Q) joined to the half-joinings (Q -> P) at random; a joining that would be a
# loop or a second joining of the same two points is mended by exchanging ends with another joining of the same two kinds.
# Then the code is CHECKED at every point of the product, from the graph alone.
import json, random, sys
from fractions import Fraction as F
from math import lcm
src = json.load(open(sys.argv[1])); OUT = sys.argv[2]; random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
K = src['k']; H = src['h']; conf = [(tuple(P), [tuple(Q) for Q in nb], F(x)) for P, nb, x in src['configurations']]
assert sum(x for _, _, x in conf) == 1
D = lcm(*[x.denominator for _, _, x in conf])
for mult in (1, 2):
    N = D * mult; kind = []; want = []
    for P, nb, x in conf:
        for _ in range(int(x * N)): kind.append(P); want.append(list(nb))
    if sum(w.count(()) for P, w in zip(kind, want) if P == ()) % 2 == 0: break
n = len(kind); half = {}
for v in range(n):
    for Q in want[v]: half.setdefault((kind[v], Q), []).append(v)
edges = []                                              # lists of joinings, one list for every two kinds
for (P, Q), lst in sorted(half.items()):
    if P > Q: continue
    if P == Q:
        random.shuffle(lst); assert len(lst) % 2 == 0; prs = [[lst[2 * i], lst[2 * i + 1]] for i in range(len(lst) // 2)]
    else:
        other = list(half.get((Q, P), [])); assert len(other) == len(lst), ('the joinings do not balance', P, Q)
        random.shuffle(other); prs = [[a, b] for a, b in zip(lst, other)]
    # mend loops and doubles within this list (two points of these two kinds are joined only by joinings of this list)
    for sweep in range(10000):
        seen = set(); badix = []
        for i, (a, b) in enumerate(prs):
            key = (min(a, b), max(a, b))
            if a == b or key in seen: badix.append(i)
            seen.add(key)
        if not badix: break
        for i in badix:
            j = random.randrange(len(prs)); prs[i][1], prs[j][1] = prs[j][1], prs[i][1]
    assert not badix, ('could not mend', P, Q)
    edges += prs
nbr = [[] for _ in range(n)]
for a, b in edges: nbr[a].append(b); nbr[b].append(a)
assert all(len(r) == K and len(set(r)) == K and v not in r for v, r in enumerate(nbr)), 'not a simple graph with K neighbours at every point'
code = {(v, z) for v in range(n) for z in kind[v]}
bad = sum(1 for v in range(n) for z in range(1, H + 1)
          if sum(1 for y in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= H] if y in code) != 1)
comp = {0}; todo = [0]
while todo:
    u = todo.pop()
    for w in nbr[u]:
        if w not in comp: comp.add(w); todo.append(w)
print('k = %d, h = %d: from %d configurations with the common denominator %d: a graph on %d points, every point with %d different neighbours (%s); its product with a path of %d: %d points, %d code vertices; points without exactly one code vertex in their closed neighbourhood: %d' % (
      K, H, len(conf), D, n, K, 'connected' if len(comp) == n else 'not connected: %d of its points hang together with the first' % len(comp), H, n * H, len(code), bad))
assert bad == 0
json.dump({'k': K, 'h': H, 'neighbours': nbr, 'layers_with_a_code_vertex': [list(P) for P in kind]}, open(OUT, 'w'))
