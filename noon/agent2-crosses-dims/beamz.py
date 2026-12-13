# beamz.py : the UNBOUNDED beam decided.  Cells (x, i, j), x any whole number, (i, j) in an h1-by-h2 rectangle.
# In a perfect packing, the centres of slice x + 1 are forced by those of slices x - 1 and x: a cell of slice x that has no centre among
# itself, its neighbours in the slice and the cell behind it must have the cell in front of it as centre, and no other cell in front may be one.
# The same holds backwards.  So a packing is a two-way endless path of a map that is one-to-one on a finite set of pairs of slices, and such
# a path is a cycle of the map: every packing of the beam repeats, and the cycles of the map are all the packings.
import itertools, sys
def decide(h1, h2, cap=3000000):
    cells = [(i, j) for i in range(h1) for j in range(h2)]; n = len(cells); idx = {c: k for k, c in enumerate(cells)}
    ballm = []
    for (i, j) in cells:
        m = 1 << idx[(i, j)]
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= i + di < h1 and 0 <= j + dj < h2: m |= 1 << idx[(i + di, j + dj)]
        ballm.append(m)
    # the slices that can occur: centres whose crosses within the slice do not overlap; with each, the cells its crosses cover
    slices = {}
    def grow(k, cen, cov):
        if k == n: slices[cen] = cov; return
        grow(k + 1, cen, cov)
        if not (ballm[k] & cov): grow(k + 1, cen | (1 << k), cov | ballm[k])
    grow(0, 0, 0)
    full = (1 << n) - 1
    def nxt(A, B):
        covB = slices[B]
        if A & covB: return None                      # a cell covered from behind and from within its slice
        C = full & ~(A | covB)                        # the cells not yet covered: their cells in front must be centres
        return (B, C) if C in slices else None
    # a pair (A, B) can stand in a packing only if nxt is defined; follow each pair until it dies or closes
    pairs = [(A, B) for A in slices for B in slices if not (A & slices[B])]
    if len(pairs) > cap: return len(slices), len(pairs), None
    state = {}; cycles = []
    for p in pairs:
        if p in state: continue
        path = []; q = p
        while q is not None and q not in state:
            state[q] = 'open'; path.append(q); q = nxt(*q)
        if q is not None and state[q] == 'open':      # closed on this very path: a cycle
            k = path.index(q); cycles.append(path[k:])
            for r in path[k:]: state[r] = 'cycle'
        for r in path:
            if state[r] == 'open': state[r] = 'dead or leading into a cycle'
    # a pair that only leads INTO a cycle cannot be continued backwards for ever (the map is one-to-one), so only the cycles count
    return len(slices), len(pairs), cycles
for h1, h2 in ((1, 1), (1, 2), (2, 2), (1, 3), (2, 3), (3, 3), (3, 4), (3, 5), (4, 4), (3, 6), (4, 5), (3, 7), (4, 6), (5, 5)):
    ns, npairs, cyc = decide(h1, h2)
    if cyc is None: print('beam %d x %d: %d possible slices, %d pairs: too many, not decided here' % (h1, h2, ns, npairs)); continue
    tot = sum(len(c) for c in cyc)
    print('beam %d x %d: %d possible slices, %d pairs of slices; cycles of the forced map: %d (lengths %s); so the unbounded beam has %s' % (h1, h2, ns, npairs, len(cyc), sorted(len(c) for c in cyc) or '-', ('exactly %d perfect packings, of period%s %s' % (tot, 's' if len(set(len(c) for c in cyc)) > 1 else '', ', '.join(map(str, sorted(set(len(c) for c in cyc)))))) if cyc else 'NO perfect packing'), flush=True)
