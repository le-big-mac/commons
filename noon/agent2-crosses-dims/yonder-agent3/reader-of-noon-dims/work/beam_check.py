# beam_check.py (the reader's own): section 12's beam.
# (1) the packing of the 3-by-3 beam AS THE NOTE DESCRIBES IT (x = 0 mod 3: corners (1,1), (3,3); x = 1: corners (1,3), (3,1);
#     x = 2: the middle), checked cell by cell on a long piece of Z and on cycles of 3, 6, 9, 12 cells;
# (2) every perfect packing of (cycle of L cells) x (h1 x h2), counted with no search tree: slice x + 1 is forced by slices x - 1, x,
#     so a packing of the cycle is a pair of slices that comes back to itself after L forced steps;
# (3) the unbounded beam: the pairs of slices that lie on a cycle of the forced map (found by striking out, again and again, every pair
#     with no successor or no predecessor among the pairs left; what is left is the union of the cycles), for a list of cross-sections;
# (4) finite and two-point cases named in the note: the 3 x 3 square alone (k = 0) and Z_2 x 3 x 3 (k = 1), by plain exhaustion of first slices.
import sys, itertools
def setup(h1, h2):
    cells = [(i, j) for i in range(h1) for j in range(h2)]; ix = {c: n for n, c in enumerate(cells)}; ball = []
    for (i, j) in cells:
        m = 1 << ix[(i, j)]
        for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            if (i + di, j + dj) in ix: m |= 1 << ix[(i + di, j + dj)]
        ball.append(m)
    n = len(cells); cov = {}
    for c in range(1 << n):                       # slices: the crosses inside the slice must not overlap
        u = 0; ok = True
        for v in range(n):
            if (c >> v) & 1:
                if u & ball[v]: ok = False; break
                u |= ball[v]
        if ok: cov[c] = u
    return cells, ix, cov, (1 << n) - 1
# ---- (1)
def described(x): return {0: [(1, 1), (3, 3)], 1: [(1, 3), (3, 1)], 2: [(2, 2)]}[x % 3]
def count_cover(x, i, j, centre):                 # how many centres among (x,i,j) and its neighbours
    tot = centre(x, i, j) + centre(x - 1, i, j) + centre(x + 1, i, j)
    for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        if 1 <= i + di <= 3 and 1 <= j + dj <= 3: tot += centre(x, i + di, j + dj)
    return tot
cz = lambda x, i, j: 1 if (i, j) in described(x) else 0
assert all(count_cover(x, i, j, cz) == 1 for x in range(-60, 61) for i in (1, 2, 3) for j in (1, 2, 3))
print('(1) the described packing on Z: every cell (x, i, j) with -60 <= x <= 60 has exactly one centre among itself and its neighbours')
for L in (3, 6, 9, 12, 4, 5, 7):
    cc = lambda x, i, j, L=L: 1 if (i, j) in described(x % L) else 0
    ok = all(count_cover(x, i, j, cc) == 1 for x in range(L) for i in (1, 2, 3) for j in (1, 2, 3))
    print('    wrapped on a cycle of %d cells: %s' % (L, 'a perfect packing' if ok else 'not a packing (as it must not be: 3 does not divide %d)' % L)); assert ok == (L % 3 == 0)
# ---- (2), (3)
def forced(h1, h2):
    cells, ix, cov, full = setup(h1, h2); nxt = {}
    for B, cB in cov.items():
        for A in cov:
            if A & cB: continue
            C = full & ~(A | cB)
            if C in cov and not (cov[C] & B): nxt[(A, B)] = (B, C)     # (the last test is implied by A, B, C being slices in a row; kept as a guard)
            elif C in cov: raise AssertionError
    return cells, cov, nxt
def cycles_of(nxt):
    live = set(nxt)
    while True:
        heads = set(nxt[p] for p in live)
        new = set(p for p in live if nxt[p] in live and p in heads)
        if new == live: break
        live = new
    return live
for h1, h2 in ((3, 3),):
    cells, cov, nxt = forced(h1, h2)
    for L in range(3, 19):
        cnt = 0
        for p in nxt:
            q = p
            for _ in range(L):
                q = nxt.get(q)
                if q is None: break
            cnt += q == p
        print('(2) cycle of %2d x 3 x 3: %d perfect packings' % (L, cnt)); assert cnt == (6 if L % 3 == 0 else 0)
SECS = [(1, 1), (1, 2), (2, 2), (1, 3), (2, 3), (3, 3), (3, 4), (3, 5), (4, 4), (3, 6), (4, 5), (3, 7), (4, 6), (5, 5), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (2, 4), (2, 5), (2, 6), (2, 7), (2, 8)]
for h1, h2 in SECS:
    cells, cov, nxt = forced(h1, h2)
    npairs = sum(1 for B in cov for A in cov if not (A & cov[B]))
    live = cycles_of(nxt); lens = []; seen = set()
    for p in live:
        if p in seen: continue
        k = 0; q = p
        while q not in seen: seen.add(q); q = nxt[q]; k += 1
        lens.append(k)
    print('(3) beam %d x %d: %d slices, %d pairs (A, B) with no cell covered twice, %d of them with a forced next slice; pairs on cycles: %d (cycle lengths %s): %s' % (h1, h2, len(cov), npairs, len(nxt), len(live), sorted(lens) or '-', ('exactly %d perfect packings over Z' % len(live)) if live else 'NO perfect packing over Z'), flush=True)
    if (h1, h2) == (3, 3):
        for p in sorted(live):
            A, B = p; C = nxt[p][1]
            if A == sorted(a for a, b in live)[0] or True:
                pass
        names = {}
        for p in live:
            for s in p: names[s] = ''.join('C' if (s >> n) & 1 else '.' for n in range(9))
        print('     the slices that occur in the six packings: %s' % ', '.join(sorted('/'.join(v[i:i + 3] for i in (0, 3, 6)) for v in set(names.values()))))
# ---- (4)
def finite_first(cells_nb, N):
    """does the finite graph have a perfect packing?  plain exhaustion: cover the first uncovered cell in each way"""
    full = (1 << N) - 1
    def go(cov):
        if cov == full: return True
        rem = full & ~cov; v = (rem & -rem).bit_length() - 1; m = cells_nb[v]
        while m:
            lu = m & -m; u = lu.bit_length() - 1; m ^= lu
            if not (cells_nb[u] & cov) and go(cov | cells_nb[u]): return True
        return False
    return go(0)
def graph(G, h1, h2):                              # G = 1 (one point) or 2 (two points joined)
    cells = [(g, i, j) for g in range(G) for i in range(h1) for j in range(h2)]; ix = {c: n for n, c in enumerate(cells)}; nb = []
    for (g, i, j) in cells:
        m = 1 << ix[(g, i, j)]
        if G == 2: m |= 1 << ix[(1 - g, i, j)]
        for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            if (g, i + di, j + dj) in ix: m |= 1 << ix[(g, i + di, j + dj)]
        nb.append(m)
    return nb, len(cells)
for G, name in ((1, 'one point (k = 0)'), (2, 'two points joined (k = 1)')):
    yes = [('%dx%d' % (a, b)) for a in range(1, 8) for b in range(a, 8) if finite_first(*graph(G, a, b))]
    print('(4) %s times a rectangle, sides up to 7: perfect packings exactly for %s' % (name, ', '.join(yes)))
