# hit336.py : the group of 336 elements that small.py found (permutations of 8 points; steps: an involution and an element with its inverse).
# Which group is it, and what does the Cayley graph look like?  Sharply 3-transitive on 8 points means PGL(2,7); the program also writes the
# three steps as maps (a x + b)/(c x + d) of the line of 7 points with infinity, and checks the code once more from those formulas alone.
import itertools
S0 = [(6, 2, 1, 5, 4, 3, 0, 7), (4, 5, 6, 0, 2, 3, 7, 1), (3, 7, 4, 5, 0, 1, 2, 6)]; D = 8; e = tuple(range(D))
mul = lambda g, s: tuple(s[i] for i in g)
def close(gens):
    ix = {e: 0}; order = [e]; i = 0
    while i < len(order):
        g = order[i]; i += 1
        for s in gens:
            x = mul(g, s)
            if x not in ix: ix[x] = len(order); order.append(x)
    return order, ix
def perm_order(g):
    k = 1; y = g
    while y != e: y = mul(y, g); k += 1
    return k
order, ix = close(S0); n = len(order)
triples = {}
for g in order: triples[(g[0], g[1], g[2])] = triples.get((g[0], g[1], g[2]), 0) + 1
print('elements: %d; orders of the three steps: %s; the second and third are inverse: %s; sharply 3-transitive on the 8 points: %s' % (n, [perm_order(s) for s in S0], mul(S0[1], S0[2]) == e, len(triples) == 8 * 7 * 6 and set(triples.values()) == {1}))
# as maps of the projective line over 7 elements: an element of order 7 fixes one point (infinity); number the rest along it
u = next(g for g in order if perm_order(g) == 7); fixed = [i for i in range(D) if u[i] == i]; assert len(fixed) == 1
INF = 7; lab = {fixed[0]: INF}; v = min(i for i in range(D) if i != fixed[0])
for k in range(7): lab[v] = k; v = u[v]
inv7 = lambda x: pow(x, 5, 7)
def mob(a, b, c, d):
    out = {}
    for x in list(range(7)) + [INF]:
        num, den = (a, c) if x == INF else ((a * x + b) % 7, (c * x + d) % 7)
        out[x] = INF if den == 0 else num * inv7(den) % 7
    return out
maps = {}
for a, b, c, d in itertools.product(range(7), repeat=4):
    if (a * d - b * c) % 7:
        key = tuple(sorted(mob(a, b, c, d).items()))
        if key not in maps or (c, d) == (1, 0) or d == 1: maps[key] = (a, b, c, d)
print('maps (a x + b)/(c x + d) modulo 7: %d' % len(maps))
forms = []
for s in S0:
    f = maps.get(tuple(sorted((lab[i], lab[s[i]]) for i in range(D)))); forms.append(f)
    print('   a step is the map x -> (%d x + %d)/(%d x + %d); is it in PSL(2,7) (a d - b c a square modulo 7): %s' % (f + ((f[0] * f[3] - f[1] * f[2]) % 7 in (1, 2, 4),)) if f else '   NOT a map of the line')
# the Cayley graph: girth, and the classes found again by a search with the identity in H
nbr = [[ix[mul(g, s)] for s in S0] for g in order]
def girth():
    best = 10 ** 9
    dist = {0: 0}; par = {0: -1}; q = [0]
    for v in q:
        for w in nbr[v]:
            if w not in dist: dist[w] = dist[v] + 1; par[w] = v; q.append(w)
            elif par[v] != w: best = min(best, dist[v] + dist[w] + 1)
    return best
print('the Cayley graph: %d vertices of degree 3; girth %d' % (n, girth()))
