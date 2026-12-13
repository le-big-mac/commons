# torus.py L h [L2] : the checker's "one check": is there a perfect packing of the torus Z_L x Z_L2 (unit steps) times a path of h points?
# A plain search through every arrangement (no solver, nothing of the argument): the cells are taken nearest first from the cell (0, 0, layer 1);
# the first cell not yet covered is covered in each possible way in turn.  Nothing is fixed beforehand.
import sys
from collections import deque
L = int(sys.argv[1]); h = int(sys.argv[2]); L2 = int(sys.argv[3]) if len(sys.argv) > 3 else L
cells = [(x, y, z) for x in range(L) for y in range(L2) for z in range(h)]; idx = {c: i for i, c in enumerate(cells)}
def nb(c):
    x, y, z = c; out = [((x + 1) % L, y, z), ((x - 1) % L, y, z), (x, (y + 1) % L2, z), (x, (y - 1) % L2, z)]
    if z > 0: out.append((x, y, z - 1))
    if z < h - 1: out.append((x, y, z + 1))
    return out
ball = [sorted({i} | {idx[d] for d in nb(c)}) for i, c in enumerate(cells)]
assert all(len(b) == (6 if cells[i][2] in (0, h - 1) and h > 1 else (5 if h == 1 else 7)) for i, b in enumerate(ball)), 'the torus is too small for its cells to have distinct neighbours'
order = []; seen = {idx[(0, 0, 0)]}; dq = deque(seen)
while dq:
    i = dq.popleft(); order.append(i)
    for j in ball[i]:
        if j not in seen: seen.add(j); dq.append(j)
assert len(order) == len(cells)
covered = [False] * len(cells); nodes = [0]; deepest = [0]; chosen = []
sys.setrecursionlimit(100000)
def go(k):
    nodes[0] += 1
    while k < len(order) and covered[order[k]]: k += 1
    if k == len(order): return True
    deepest[0] = max(deepest[0], k); v = order[k]
    for u in ball[v]:
        if any(covered[x] for x in ball[u]): continue
        for x in ball[u]: covered[x] = True
        chosen.append(u)
        if go(k + 1): return True
        chosen.pop()
        for x in ball[u]: covered[x] = False
    return False
found = go(0)
far = max(min(c[0], L - c[0]) + min(c[1], L2 - c[1]) + c[2] for c in (cells[order[i]] for i in range(deepest[0] + 1)))
print('torus %d x %d, %d layers (%d cells): %s; %d cases looked at; the furthest cell it ever had to cover is %d steps from its first cell' % (L, L2, h, len(cells), ('A PERFECT PACKING, %d centres' % len(chosen)) if found else 'NO PERFECT PACKING (every case ends in a contradiction)', nodes[0], far))
