# For the multiset of the box and for the section's lifted placement: every bad signing by the first divisor at which it is bad,
# its label (c on the two pairs that are alone modulo 3; c = half the sum of the two signs of a pair) and its total (half the sum of all signs).
import collections
import numpy as np
from rn_core import kernel_matrix, divisors

rng = np.random.default_rng(31)
for name, xs in (("the box", [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371]), ("the lifted placement", [7, 697, 1465, 2283, 2350, 2371, 2506, 2633, 2719, 2764])):
    B = [x for x in xs for _ in (0, 1)]
    m = 20
    ar = np.arange(m, dtype=np.int64)
    first = np.zeros(1 << m, dtype=np.int32)
    for d in divisors(2835):
        V = kernel_matrix(B, d)
        R = rng.integers(1, 1 << 40, size=V.shape[1], dtype=np.int64)
        h = V @ R
        s = np.zeros(1, dtype=np.int64)
        for i in range(m):
            s = np.concatenate((s + h[i], s - h[i]))
        cand = np.flatnonzero((s == 0) & (first == 0))
        E = 1 - 2 * ((cand[:, None] >> ar) & 1)
        ok = ~(E @ V).any(axis=1)
        first[cand[ok]] = d
    idx = np.arange(1 << m, dtype=np.int64)
    sg = [1 - 2 * ((idx >> i) & 1) for i in range(m)]
    cl = collections.Counter(x % 3 for x in xs)
    small = [i for i, x in enumerate(xs) if cl[x % 3] == 1]
    cP = (sg[2 * small[0]] + sg[2 * small[0] + 1]) // 2
    cQ = (sg[2 * small[1]] + sg[2 * small[1] + 1]) // 2
    tot = sum(sg) // 2
    print(name, "| pairs alone modulo 3:", [xs[i] for i in small], "| bad:", int((first > 0).sum()))
    for d in sorted(set(first[first > 0].tolist())):
        sel = first == d
        keys = collections.Counter(zip(cP[sel].tolist(), cQ[sel].tolist(), tot[sel].tolist()))
        by = collections.defaultdict(set)
        for (a, b, t), c in keys.items():
            by[(a, b)].add(t)
        print("   first bad at %d: %d signings; label -> totals: %s" % (d, int(sel.sum()), {k: sorted(v) for k, v in sorted(by.items())}))
