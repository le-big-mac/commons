"""fourteen.py -- why "that comes from a group" cannot be left out of the question of 84 (17 December 2026, evening).

A network with three lines at each point, on 14 points, that CAN be filled in three layers and comes from no group.
The count of the layers allows 14 points: 2 centres in the middle layer (B), 3 in the bottom layer (A), 3 in the top layer (C), and 6
points with no centre over them (O).  The network is written down by hand below; this program checks, from the definitions:
  1  it has 14 points, three lines at each, no line twice, no loop, and is in one piece;
  2  the filling: in the network times a path of three (points (v, z), z = 1, 2, 3; lines along the network in each layer and
     straight up and down), every point is a centre or next to a centre, and to exactly one in all (a perfect code);
  3  it comes from no group: a network that comes from a group looks the same from every point (multiplying on the left carries any
     point to any other); here the number of ways to walk out and come back in k steps is not the same from every point.
It also goes through EVERY network of this shape of colours on 14 points (every way to join 2 B, 3 A, 3 C and 6 O as the count
demands) and says how many there are up to renaming, and whether any of them looks the same from every point."""
import itertools
import numpy as np
B = ['b1', 'b2']; A = ['a1', 'a2', 'a3']; C = ['c1', 'c2', 'c3']; O = ['o1', 'o2', 'o3', 'o4', 'o5', 'o6']; V = B + A + C + O; ix = {v: i for i, v in enumerate(V)}
E = [('a1', 'c1'), ('a2', 'c2'), ('a3', 'c3'),
     ('b1', 'o1'), ('b1', 'o2'), ('b1', 'o3'), ('b2', 'o4'), ('b2', 'o5'), ('b2', 'o6'),
     ('a1', 'o1'), ('a1', 'o4'), ('a2', 'o2'), ('a2', 'o5'), ('a3', 'o3'), ('a3', 'o6'),
     ('c1', 'o2'), ('c1', 'o6'), ('c2', 'o3'), ('c2', 'o4'), ('c3', 'o1'), ('c3', 'o5')]
def matrix(edges, n=14):
    M = np.zeros((n, n), dtype=np.int64)
    for u, v in edges: M[u, v] += 1; M[v, u] += 1
    return M
def in_one_piece(M):
    seen = {0}; todo = [0]
    while todo:
        v = todo.pop()
        for u in np.nonzero(M[v])[0]:
            if int(u) not in seen: seen.add(int(u)); todo.append(int(u))
    return len(seen) == len(M)
def filled(M, layer):
    """layer[v] = 0 (no centre over v), 1, 2 or 3: checked from the definition in the network times a path of three"""
    n = len(M); cover = np.zeros((n, 4), dtype=np.int64)
    for v in range(n):
        z = layer[v]
        if z == 0: continue
        cover[v, z] += 1
        for u in np.nonzero(M[v])[0]: cover[u, z] += 1
        if z > 1: cover[v, z - 1] += 1
        if z < 3: cover[v, z + 1] += 1
    return bool((cover[:, 1:] == 1).all())
def walks(M, kmax=10):
    """for each point the numbers of ways to walk out and come back in 2, 3, ..., kmax steps"""
    P = np.eye(len(M), dtype=np.int64); rows = []
    for k in range(1, kmax + 1):
        P = P @ M
        if k >= 2: rows.append(np.diag(P).copy())
    return [tuple(int(r[v]) for r in rows) for v in range(len(M))]
M = matrix([(ix[u], ix[v]) for u, v in E])
assert len(V) == 14 and len(E) == 21 and len(set(map(frozenset, E))) == 21 and (M <= 1).all() and (np.diag(M) == 0).all() and (M.sum(axis=1) == 3).all() and in_one_piece(M)
print('1  14 points, 21 lines, three at each point, no line twice, no loop, in one piece')
layer = [2 if v in B else 1 if v in A else 3 if v in C else 0 for v in V]
assert filled(M, layer) and not filled(M, [1 if v in B else z for v, z in zip(V, layer)])
print('2  the filling (centres: %s in the middle layer, %s in the bottom layer, %s in the top layer) is a perfect code of the network times a path of three, from the definition; with the two middle centres moved to the bottom layer it is not (the check can fail)' % (' '.join(B), ' '.join(A), ' '.join(C)))
w = walks(M); kinds = sorted(set(w)); assert len(kinds) > 1
print('3  the numbers of closed walks of 2 to 10 steps from a point take %d different values over the 14 points: the network does not look the same from every point, so it comes from no group' % len(kinds))
# ---- every network of this shape on 14 points
# O = 6 points; each O has one B, one A, one C.  b1 takes three of the six O (b2 the rest); the three A take the O in pairs; so do the three C; A and C are matched.
found = {}; total = 0
pairings = []
def pairs_of(rest):
    if not rest: yield []; return
    x = rest[0]
    for y in rest[1:]:
        r2 = [t for t in rest if t not in (x, y)]
        for p in pairs_of(r2): yield [(x, y)] + p
PA = list(pairs_of(list(range(6))))
for b1 in itertools.combinations(range(6), 3):
    if 0 not in b1: continue          # (b1 is the one that holds the first O)
    for pa in PA:
        for pc in PA:
            for perm in itertools.permutations(range(3)):
                e = [(0, 8 + o) if o in b1 else (1, 8 + o) for o in range(6)]
                for i, (x, y) in enumerate(pa): e += [(2 + i, 8 + x), (2 + i, 8 + y)]
                for i, (x, y) in enumerate(pc): e += [(5 + i, 8 + x), (5 + i, 8 + y)]
                e += [(2 + i, 5 + perm[i]) for i in range(3)]
                Mx = matrix(e); total += 1
                if (Mx > 1).any(): continue          # (a line twice: an A and a C on the same pair of O is allowed, a doubled line is not possible here, kept as a guard)
                lay = [2, 2, 1, 1, 1, 3, 3, 3, 0, 0, 0, 0, 0, 0]; assert filled(Mx, lay)
                key = tuple(sorted(walks(Mx))); found.setdefault(key, [0, in_one_piece(Mx), len(set(walks(Mx)))]); found[key][0] += 1
print('every way to join 2 B, 3 A, 3 C and 6 O as the count demands: %d ways, each a filled network; sorted by the closed walks from their points they are at least %d different networks, %d of them in one piece' % (total, len(found), sum(1 for k, v in found.items() if v[1])))
same = [k for k, v in found.items() if v[2] == 1]
print('of these, networks in which the closed walks of 2 to 10 steps are the same from every point: %d' % len(same))
