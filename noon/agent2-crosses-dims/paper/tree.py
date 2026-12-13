# tree.py [K [DEPTH]] : the referee's example that "abelian" cannot be dropped: the tree in which every vertex has three neighbours (the Cayley graph of the
# free product of three groups of order two, with their three generators) times a path of three vertices HAS a perfect code.
# A perfect code of X x P_3 is a colouring of X in four classes: A (code vertices of layer 1), B (of layer 3), H (of layer 2), O (the rest) with:
# an A-vertex has one neighbour in B and the others in O; a B-vertex one in A and the others in O; an H-vertex all in O; an O-vertex exactly
# one in each of A, B, H.  On the tree the colouring is grown from a root: a vertex's children get what its rule still wants.
# For a tree of degree K > 3 the rule is the same, with K - 1 for 2, K for 3, and K - 3 further neighbours of an O-vertex in O.
import sys
K = int(sys.argv[1]) if len(sys.argv) > 1 else 3; DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 12; assert K >= 3
NEED = {'A': ['B'] + ['O'] * (K - 1), 'B': ['A'] + ['O'] * (K - 1), 'H': ['O'] * K, 'O': ['A', 'B', 'H'] + ['O'] * (K - 3)}
colour = {(): 'O'}; children = {}; frontier = [()]
for depth in range(DEPTH):
    new = []
    for v in frontier:
        want = list(NEED[colour[v]])
        if v: want.remove(colour[v[:-1]])            # the parent's colour is one of the colours the rule wants (checked by remove)
        children[v] = []
        for i, col in enumerate(want): u = v + (i,); colour[u] = col; children[v].append(u); new.append(u)
        assert len(children[v]) == (K if not v else K - 1)
    frontier = new
inner = [v for v in colour if len(v) < DEPTH]            # every vertex whose three neighbours are all in the ball
def nb(v): return ([v[:-1]] if v else []) + children[v]
code = {(v, 1) for v in colour if colour[v] == 'A'} | {(v, 2) for v in colour if colour[v] == 'H'} | {(v, 3) for v in colour if colour[v] == 'B'}
bad = 0
for v in inner:
    for z in (1, 2, 3):
        closed = [(v, z)] + [(u, z) for u in nb(v)] + [(v, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 3]
        bad += sum(1 for c in closed if c in code) != 1
print('the tree of degree %d, to depth %d from a root: %d vertices coloured; every one of the %d vertices that have all their neighbours in the ball, in each of the three layers, has exactly one code vertex in its closed neighbourhood: %s' % (K, DEPTH, len(colour), len(inner), 'yes' if bad == 0 else 'NO (%d fail)' % bad))
