# finite_boxes.py (the reader's own): which finite boxes a x b x c (paths; no group) have a perfect packing?  Base a x b (a <= b <= BMAX),
# every c with no cap (forced layers, followed until the run dies or closes).  To test the sentence on Livingston and Stout in section 12.
import sys
sys.setrecursionlimit(100000)
BMAX = int(sys.argv[1])
def all_c(nb, n):
    full = (1 << n) - 1; firsts = []
    def cov_of(c):
        cov = 0
        while c:
            low = c & -c; v = low.bit_length() - 1
            if cov & nb[v]: return None
            cov |= nb[v]; c ^= low
        return cov
    def rec(c1, cov1, c2, cov2):
        rem = full & ~(cov1 | c2)
        if rem == 0: firsts.append((c1, c2, cov2)); return
        low = rem & -rem; v = low.bit_length() - 1
        if not (nb[v] & cov2) and not (nb[v] & c1): rec(c1, cov1, c2 | low, cov2 | nb[v])
        m = nb[v]; assigned = cov1 | c2
        while m:
            lu = m & -m; u = lu.bit_length() - 1; m ^= lu
            if not (nb[u] & assigned): rec(c1 | lu, cov1 | nb[u], c2, cov2)
    rec(0, 0, 0, 0)
    found = set(); period = None
    for c1, c2, cov2 in firsts:
        prev, cur, covc = c1, c2, cov2; z = 2
        if c2 == 0: found.add(1)
        while True:
            if prev & covc: break
            nxt = full & ~(prev | covc)
            if nxt == 0: found.add(z)
            covn = cov_of(nxt)
            if covn is None: break
            prev, cur, covc = cur, nxt, covn; z += 1
            if prev == 0 and cur == c1: period = z - 1; break
    return sorted(found), period
for a in range(1, BMAX + 1):
    for b in range(a, BMAX + 1):
        cells = [(i, j) for i in range(a) for j in range(b)]; ix = {c: n for n, c in enumerate(cells)}; nb = []
        for (i, j) in cells:
            m = 1 << ix[(i, j)]
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (i + di, j + dj) in ix: m |= 1 << ix[(i + di, j + dj)]
            nb.append(m)
        found, period = all_c(nb, len(cells))
        print('base %d x %d: perfect packings of %d x %d x c exactly for c = %s%s' % (a, b, a, b, found or 'none', (' and so on with period %d' % period) if period else ''), flush=True)
