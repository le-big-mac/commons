# patch3.py : a figure for the remark after Lemma 2, after a finding of Yonder's reader: in the slab of three layers with two unbounded
# directions, can the cells within R steps of one cell of layer 1 each be covered exactly once, whatever stands outside them?
# (Centres may stand anywhere; only the cells of the patch are required to have exactly one centre among themselves and their neighbours.)
# The same for the cells within R steps of a whole column (its three cells).  A plain search through every arrangement.
import itertools, sys
def nbrs(c, h):
    x, y, z = c; out = [(x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z)]
    if z > 1: out.append((x, y, z - 1))
    if z < h: out.append((x, y, z + 1))
    return out
def patch(starts, R, h):
    dist = {s: 0 for s in starts}; frontier = list(starts)
    for d in range(1, R + 1):
        new = []
        for c in frontier:
            for e in nbrs(c, h):
                if e not in dist: dist[e] = d; new.append(e)
        frontier = new
    return dist
def coverable(starts, R, h):
    dist = patch(starts, R, h); cells = sorted(dist, key=lambda c: (dist[c], c)); need = set(cells)
    ball = lambda c: [c] + nbrs(c, h)
    count = {c: 0 for c in cells}; centres = set(); nodes = [0]
    def go(i):
        nodes[0] += 1
        while i < len(cells) and count[cells[i]] == 1: i += 1
        if i == len(cells): return True
        v = cells[i]
        for u in ball(v):                               # a centre at u covers v; it must not cover a patch cell that is covered already
            if u in centres: continue
            touched = [w for w in ball(u) if w in need]
            if any(count[w] for w in touched): continue
            for w in touched: count[w] = 1
            centres.add(u)
            if go(i + 1): return True
            centres.discard(u)
            for w in touched: count[w] = 0
        return False
    return len(cells), go(0), nodes[0]
for h in (3, 4):
    for name, starts in (('one cell of layer 1', [(0, 0, 1)]), ('a whole column', [(0, 0, z) for z in range(1, h + 1)])):
        for R in (1, 2, 3, 4):
            n, ok, nodes = coverable(starts, R, h)
            print('%d layers, the cells within %d steps of %s: %d cells; each covered exactly once, whatever stands outside: %s (%d cases looked at)' % (h, R, name, n, 'POSSIBLE' if ok else 'IMPOSSIBLE', nodes), flush=True)
            if not ok: break
