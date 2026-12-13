# strip_search.py (the reader's own): the group Z itself (not a cycle), steps +-s for s in a set S of {1, 2, 3}, times a path of h points.
# Every perfect packing, periodic or not: with smax the largest step, the slice at x + smax is FORCED by the 2 smax slices before it
# (the cell (x, z) must hold exactly one centre among itself, the cells above and below, and the cells (x +- s, z)); the same backwards.
# So a packing is a two-way endless orbit of a one-to-one partial map on the finite set of windows of 2 smax slices, that is a cycle.
# The program lists every window, follows the map, and counts the windows that lie on cycles (none = no perfect packing at all).
import sys, itertools, time
CAP = 3200000
def decide(S, h):
    smax = max(S); W = 2 * smax; full = (1 << h) - 1
    sl = [c for c in range(1 << h) if not (c & (c << 1)) and not (c & (c << 2))]        # slices: no two centres 1 or 2 apart in a column
    n = len(sl)
    if n ** W > CAP: return None
    def nxt(win):                                   # win = (c[x-smax], ..., c[x+smax-1]);  x is at index smax
        cx = win[smax]; parts = [cx, (cx << 1) & full, cx >> 1] + [win[smax - s] for s in S] + [win[smax + s] for s in S if s < smax]
        u = 0
        for m in parts:
            if u & m: return None
            u |= m
        return win[1:] + (full & ~u,)
    slset = set(sl); status = {}; ncyc = 0; lens = []
    for win in itertools.product(sl, repeat=W):
        if win in status: continue
        path = []; q = win
        while q is not None and q not in status:
            status[q] = 0; path.append(q); q = nxt(q)
            if q is not None and q[-1] not in slset: q = None
        if q is not None and status[q] == 0 and q in path_set(path):
            k = path.index(q); lens.append(len(path) - k); ncyc += len(path) - k
            for r in path[k:]: status[r] = 2
        for r in path:
            if status[r] == 0: status[r] = 1
    return n, n ** W, ncyc, sorted(lens)
def path_set(path): return set(path)
t0 = time.time()
for S in ((1,), (2,), (1, 2), (1, 3), (2, 3), (1, 2, 3)):
    for h in range(1, 19):
        r = decide(S, h)
        if r is None: print('steps +-%s, %d layers: too many windows, not tried' % (','.join(map(str, S)), h)); break
        n, nw, ncyc, lens = r
        print('Z with steps +-%s (degree %d), %2d layers: %4d slices, %8d windows; windows on cycles: %d (cycle lengths %s): %s   [%.0f s]' % (','.join(map(str, S)), 2 * len(S), h, n, nw, ncyc, lens or '-', ('PERFECT PACKINGS, %d of them' % ncyc) if ncyc else 'no perfect packing', time.time() - t0), flush=True)
