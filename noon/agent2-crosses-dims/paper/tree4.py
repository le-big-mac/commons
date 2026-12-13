# tree4.py [K [DEPTH]] : the tree in which every vertex has K >= 4 neighbours, times a path of FOUR vertices, has a perfect code.
# Each vertex of the tree gets a type: which of the four layers hold a code vertex above it.  Types used: 1000, 0100, 0010, 0001 and O (none).
# The neighbour rule (each line: what the K neighbours of a vertex of that type must be):
#   1000: one 0010, one 0001, the rest O        0100: one 0001, the rest O
#   0010: one 1000, the rest O                  0001: one 0100, one 1000, the rest O
#   O: one of each of 1000, 0100, 0010, 0001, the rest O
# The rule is symmetric (if U stands in T's list, T stands in U's), so on a tree it can be grown from a root; the program grows it and CHECKS
# the code at every vertex whose neighbours are all in the ball.
import sys
K = int(sys.argv[1]) if len(sys.argv) > 1 else 4; DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 8; assert K >= 4
NEED = {'1000': ['0010', '0001'] + ['O'] * (K - 2), '0100': ['0001'] + ['O'] * (K - 1), '0010': ['1000'] + ['O'] * (K - 1), '0001': ['0100', '1000'] + ['O'] * (K - 2), 'O': ['1000', '0100', '0010', '0001'] + ['O'] * (K - 4)}
assert all(T in NEED[U] for T in NEED for U in NEED[T])
colour = {(): 'O'}; children = {}; frontier = [()]
for depth in range(DEPTH):
    new = []
    for v in frontier:
        want = list(NEED[colour[v]])
        if v: want.remove(colour[v[:-1]])
        children[v] = []
        for i, col in enumerate(want): u = v + (i,); colour[u] = col; children[v].append(u); new.append(u)
        assert len(children[v]) == (K if not v else K - 1)
    frontier = new
inner = [v for v in colour if len(v) < DEPTH]
def nb(v): return ([v[:-1]] if v else []) + children[v]
code = {(v, z) for v in colour for z in (1, 2, 3, 4) if colour[v] != 'O' and colour[v][z - 1] == '1'}; bad = 0
for v in inner:
    for z in (1, 2, 3, 4):
        closed = [(v, z)] + [(u, z) for u in nb(v)] + [(v, z2) for z2 in (z - 1, z + 1) if 1 <= z2 <= 4]
        bad += sum(1 for c in closed if c in code) != 1
print('the tree of degree %d times a path of four vertices, to depth %d from a root: %d vertices of the tree; every one of the %d that have all their neighbours in the ball, in each of the four layers, has exactly one code vertex in its closed neighbourhood: %s' % (K, DEPTH, len(colour), len(inner), 'yes' if bad == 0 else 'NO (%d fail)' % bad))
