# fourteen.py : the checker's remark made concrete: a graph in which every point has three neighbours, on 14 points, that is NOT the Cayley
# graph of an abelian group, and whose product with a path of three points HAS a perfect packing.  (So the theorem leans on the group in earnest.)
# The graph: three points A1..A3, three points B1..B3, two points H1, H2, six points O1..O6; Ai - Bi; Ai - O(2i-1), O(2i); H1 - O1, O3, O5;
# H2 - O2, O4, O6; B1 - O3, O6; B2 - O5, O2; B3 - O1, O4.  Centres: the A's in layer 1, the H's in layer 2, the B's in layer 3.
import itertools
E = set()
def edge(u, v): E.add(frozenset((u, v)))
for i in (1, 2, 3): edge('A%d' % i, 'B%d' % i); edge('A%d' % i, 'O%d' % (2 * i - 1)); edge('A%d' % i, 'O%d' % (2 * i))
for o in (1, 3, 5): edge('H1', 'O%d' % o)
for o in (2, 4, 6): edge('H2', 'O%d' % o)
for b, os_ in ((1, (3, 6)), (2, (5, 2)), (3, (1, 4))):
    for o in os_: edge('B%d' % b, 'O%d' % o)
V = sorted(set(v for e in E for v in e)); nb = {v: sorted(u for u in V if frozenset((u, v)) in E) for v in V}
assert len(V) == 14 and len(E) == 21 and all(len(nb[v]) == 3 for v in V)
C = {(v, 1) for v in V if v[0] == 'A'} | {(v, 2) for v in V if v[0] == 'H'} | {(v, 3) for v in V if v[0] == 'B'}
for v in V:
    for z in (1, 2, 3):
        closed = [(v, z)] + [(u, z) for u in nb[v]] + [(v, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3]
        assert sum(1 for c in closed if c in C) == 1, (v, z)
# is it a Cayley graph of an abelian group?  Such a graph with three steps has a 4-cycle through every point: two of its steps s, t are neither
# equal nor opposite, and x, x + s, x + s + t, x + t are four different points in a ring.  Count the 4-cycles through each point here.
def cyc4(v): return sum(1 for a, b in itertools.combinations(nb[v], 2) for x in nb[a] if x != v and x in nb[b])
n4 = sorted(set(cyc4(v) for v in V))
print('14 points, 21 edges, every point with 3 neighbours; times a path of 3 points: the 8 centres (3 in layer 1, 2 in layer 2, 3 in layer 3) cover each of the 42 cells exactly once')
print('4-cycles through a point: %s for every point; the Cayley graph of an abelian group with three steps has at least one through every point' % (n4[0] if len(n4) == 1 else n4))
assert n4 == [0]
# is it the Cayley graph of ANY group (a question of Yonder's reader)?  Then it would look the same from every point.  Count the 5-cycles through each.
def cyc5(v):
    n = 0
    for a in nb[v]:
        for b in nb[a]:
            if b == v: continue
            for c in nb[b]:
                if c in (v, a): continue
                for d in nb[c]:
                    if d in (v, a, b): continue
                    if v in nb[d]: n += 1
    return n // 2
by = {}
for v in V: by.setdefault(cyc5(v), []).append(v)
print('5-cycles through a point: %s; so the points are not all alike, and the graph is not the Cayley graph of any group' % '; '.join('%d through each of %s' % (k, ', '.join(vs)) for k, vs in sorted(by.items())))
assert len(by) > 1
