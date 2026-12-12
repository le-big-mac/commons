# check-perd.py PERD LIST N : the two files that sieve2d.c writes (PERD.cnt.u32, PERD.maxc.u16; widths 1..N), held against a
# plain search's list of lost positions ("a b c d" a line): for every width and every length d of the fourth row, the number
# of lost positions with that d and the longest third row among them.
import sys
import numpy as np
perd, lst, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
cnt = np.fromfile(perd + '.cnt.u32', dtype=np.uint32).reshape(-1, N + 1); mc = np.fromfile(perd + '.maxc.u16', dtype=np.uint16).reshape(-1, N + 1); assert cnt.shape == (N, N + 1)
P = [tuple(map(int, l.split())) for l in open(lst) if l.strip() and l[0].isdigit()]
want_c = np.zeros((N, N + 1), dtype=np.int64); want_m = np.zeros((N, N + 1), dtype=np.int64)
for a, b, c, d in P:
    want_c[a - 1, d] += 1; want_m[a - 1, d] = max(want_m[a - 1, d], c)
bad = int((want_c != cnt).sum() + (want_m != mc).sum())
print('PER LENGTH: %d lost positions of the plain search; %d cells in two files; %d of them differ' % (len(P), 2 * N * (N + 1), bad)); sys.exit(1 if bad else 0)
