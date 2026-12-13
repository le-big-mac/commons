# pgl.py : the statement as it stands in the paper, checked from the formulas alone.
# G = PGL(2, 13), the maps x -> (a x + b)/(c x + d) of the 14 points 0, 1, ..., 12, infinity.  Three of them:
#   s1 = (-x + 3)/(10 x + 1),  s2 = (-x + 7)/(7 x + 1),  s3 = (-x + 9)/(3 x + 1).
# X = the graph on G in which g is joined to s1 g, s2 g, s3 g (first g, then s).  Classes: A = {g : g(0) in {0, 1, 10}},
# B = {g : g(0) in {2, 3, 6}}, H = {g : g(0) in {8, infinity}}.  Claim: {(g,1): g in A} + {(g,2): g in H} + {(g,3): g in B} is a perfect code of X x P_3.
import itertools
INF = 13; PTS = list(range(13)) + [INF]; inv = lambda x: pow(x, 11, 13)
def mob(a, b, c, d):
    out = []
    for x in PTS:
        num, den = (a, c) if x == INF else ((a * x + b) % 13, (c * x + d) % 13)
        out.append(INF if den == 0 else num * inv(den) % 13)
    return tuple(out)
G = sorted(set(mob(a, b, c, d) for a, b, c, d in itertools.product(range(13), repeat=4) if (a * d - b * c) % 13)); ix = {g: i for i, g in enumerate(G)}
S = [mob(12, 3, 10, 1), mob(12, 7, 7, 1), mob(12, 9, 3, 1)]; e = tuple(PTS)
comp = lambda s, g: tuple(s[g[x]] for x in PTS)                       # first g, then s
assert all(comp(s, s) == e and s != e and all(s[x] != x for x in PTS) for s in S) and len(set(S)) == 3
nbr = [[ix[comp(s, g)] for s in S] for g in G]
# generated: everything is reached from the identity
seen = {ix[e]}; todo = [ix[e]]
while todo:
    i = todo.pop()
    for j in nbr[i]:
        if j not in seen: seen.add(j); todo.append(j)
A = {0, 1, 10}; B = {2, 3, 6}; H = {8, INF}
layer = [1 if g[0] in A else 3 if g[0] in B else 2 if g[0] in H else 0 for g in G]
code = {(i, z) for i, z in enumerate(layer) if z}; bad = 0
for i in range(len(G)):
    for z in (1, 2, 3):
        closed = [(i, z)] + [(j, z) for j in nbr[i]] + [(i, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3]
        bad += sum(1 for c in closed if c in code) != 1
# the graph Y on the 14 points: x joined to s1(x), s2(x), s3(x)
Y = sorted(set(tuple(sorted((x, s[x]))) for s in S for x in PTS)); deg = {x: sum(1 for ed in Y if x in ed) for x in PTS}
print('PGL(2, 13): %d maps; the three involutions generate it: %s; no two of them commute: %s' % (len(G), 'yes' if len(seen) == len(G) else 'NO', 'yes' if all(comp(s, t) != comp(t, s) for s, t in itertools.combinations(S, 2)) else 'NO'))
print('the graph on the 14 points with x joined to s1(x), s2(x), s3(x): %d edges, every point on %s' % (len(Y), sorted(set(deg.values()))))
print('X x P_3: %d vertices, %d code vertices; vertices without exactly one code vertex in their closed neighbourhood: %d' % (3 * len(G), len(code), bad))
