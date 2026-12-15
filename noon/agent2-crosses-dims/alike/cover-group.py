# cover-group.py GRAPH.json [TRIALS] : HOW ENORMOUS is the network with all points alike that the proof makes out of a finite network?
# The proof: lay the network out twice (its two-sided double cover), split the lines into k perfect matchings, and take the group that the
# k matchings generate (each matching exchanges the two ends of each of its lines); the Cayley graph of that group can be packed.
# Here: the double cover of the given graph, TRIALS splittings into matchings chosen by chance, and for each the ORDER of the group
# (by sympy's Schreier-Sims).  The smallest order found is the smallest network that this proof gives from this graph, among those tried.
import sys, json, random, math, collections
from sympy.combinatorics import Permutation, PermutationGroup
g = json.load(open(sys.argv[1])); nb = g['neighbours']; k = g['k']; n = len(nb); T = int(sys.argv[2]) if len(sys.argv) > 2 else 100
random.seed(1)
assert all(len(r) == k and len(set(r)) == k for r in nb) and all(v in nb[u] for v in range(n) for u in nb[v])
# the double cover: left v (0..n-1), right n + u; v on the left is joined to n + u for u a neighbour of v
def matching(adj):                          # a perfect matching of a regular bipartite graph by augmenting paths (the order by chance)
    mr = {}; ml = {}
    def aug(v, seen):
        nbrs = adj[v][:]; random.shuffle(nbrs)
        for u in nbrs:
            if u in seen: continue
            seen.add(u)
            if u not in mr or aug(mr[u], seen): mr[u] = v; ml[v] = u; return True
        return False
    order = list(range(n)); random.shuffle(order)
    for v in order: assert aug(v, set())
    return ml
orders = collections.Counter(); best = None
for trial in range(T):
    adj = [list(r) for r in nb]; gens = []
    for i in range(k):
        ml = matching(adj); perm = list(range(2 * n))
        for v, u in ml.items(): perm[v] = n + u; perm[n + u] = v; adj[v].remove(u)
        gens.append(Permutation(perm))
    assert all(not a for a in adj)
    G = PermutationGroup(gens); o = G.order(); orders[o] += 1
    if best is None or o < best[0]: best = (o, [list(p.array_form) for p in gens])
print('%s: %d points, %d neighbours; its double cover has %d points; %d splittings into %d matchings tried' % (sys.argv[1].split('/')[-1], n, k, 2 * n, T, k))
full = math.factorial(2 * n)
for o, c in sorted(orders.items()): print('   the group has %d elements (about 10^%.1f; all rearrangements of %d points: about 10^%.1f): %d times' % (o, math.log10(o), 2 * n, math.log10(full), c) if o > 10 ** 9 else '   the group has %d elements: %d times' % (o, c))
print('the smallest: %d' % best[0])
if best[0] < 10 ** 7: print('its matchings: ' + json.dumps(best[1]))
