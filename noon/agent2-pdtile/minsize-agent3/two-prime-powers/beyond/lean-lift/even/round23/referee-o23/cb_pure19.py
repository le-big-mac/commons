# cb_pure19.py -- the largest number of signings of m elements bad at ONE pure power of 7 (seven equal sums in every
# group), over all structures of the level; for m = 19 (the A' of Lemma E23 (b)) and, outside sum 0, for m = 22.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cb_lib import pure_exact
from math import comb

def parts_exact(total, k, mn):
    def rec(t, k, mx):
        if k == 0:
            if t == 0:
                yield ()
            return
        for x in range(min(mx, t - mn * (k - 1)), mn - 1, -1):
            if x * k < t:
                break
            for r in rec(t - x, k - 1, x):
                yield (x,) + r
    return list(rec(total, k, total))

def structures(m, p):
    """lists of full groups (non-increasing by size tuple) with R = m - total further elements."""
    shapes = {t: [g for g in parts_exact(t, p, 1) if len(set(x % 2 for x in g)) == 1] for t in range(p, m + 1)}
    out = []
    def rec(rem, last, cur):
        out.append((tuple(cur), rem))
        for t in range(p, rem + 1):
            for g in shapes[t]:
                if last is None or (t, g) <= last:
                    rec(rem - t, (t, g), cur + [g])
    rec(m, None, [])
    return out

for m, p in ((19, 7), (22, 7), (22, 5)):
    best = []
    for fulls, R in structures(m, p):
        if not fulls:
            continue
        # the R further elements: in groups that are not full, classes of even size, each with sum 0:
        # the largest number of patterns is C(R, R/2) (one class), 0 for odd R
        rest = comb(R, R // 2) if R % 2 == 0 else 0
        tot, out = pure_exact(list(fulls), p)
        best.append((tot * rest, out * rest, fulls, R))
    best.sort(reverse=True)
    print("m =", m, "p =", p, ": structures with a full group:", len(best))
    print("   the largest numbers of signings bad at the pure power, any sum:", [(a, f, R) for a, b, f, R in best[:4]])
    best.sort(key=lambda t: -t[1])
    print("   the largest outside sum 0:", [(b, f, R) for a, b, f, R in best[:4]])
