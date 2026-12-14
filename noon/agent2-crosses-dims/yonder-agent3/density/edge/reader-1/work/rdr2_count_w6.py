# Reader, second look: how many fillings has the corner region of width WD in one, two and three slices?  (a count only)
import sys, time
import numpy as np
WD = int(sys.argv[1]); t0 = time.time()
sc = [(x, z) for x in range(1, WD + 1) for z in range(1, WD + 1) if (x <= WD and z <= 4) or (x <= 4 and z <= WD)]
idx = {c: i for i, c in enumerate(sc)}; nc = len(sc)
sl = []
def rec(k, cur, m):
    if k == nc:
        sl.append((m, sum(1 << idx[q] for q in set((x + dx, z + dz) for (x, z) in cur for (dx, dz) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))) if q in idx))); return
    rec(k + 1, cur, m)
    c = sc[k]
    if all(abs(c[0] - d[0]) + abs(c[1] - d[1]) >= 3 for d in cur):
        cur.append(c); rec(k + 1, cur, m | (1 << k)); cur.pop()
rec(0, [], 0)
mask = np.array([s[0] for s in sl], dtype=np.int64); blk = np.array([s[1] for s in sl], dtype=np.int64); n1 = len(sl)
pairs = 0; triples = 0
for b in range(n1):
    A = mask[(mask & blk[b]) == 0]
    pairs += A.size
    # pairs (a, c) of A with no common cell: count by chunks
    for i in range(0, A.size, 2000):
        triples += int(((A[i:i + 2000][:, None] & A[None, :]) == 0).sum())
print("width", WD, ": cells a slice", nc, "; fillings of one slice", n1, "; of two slices", pairs, "; of three slices", triples, "(%.0f s)" % (time.time() - t0))
