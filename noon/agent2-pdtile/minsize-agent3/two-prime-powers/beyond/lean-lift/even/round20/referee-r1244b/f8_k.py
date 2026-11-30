# Referee's recount of Lemma K (part 8 of the text on (12,4,4)), written from the statement alone.
# Sixteen positions in five classes of sizes L; N_5 = the signings with five equal class sums 2u (u = +1 or -1).
# For every set X of eight positions: K5(X) = the largest number of signings of N_5 with one restriction to X.
# Printed: |N_5|, the largest K5(X), the largest K5(X) + K5(complement of X), where they occur.
import itertools
from collections import Counter

def run(L):
    cls = []
    for t, r in enumerate(L):
        cls += [t] * r
    n5 = []
    for s in range(1 << 16):
        sums = [0] * 5
        for pos in range(16):
            sums[cls[pos]] += -1 if (s >> pos) & 1 else 1
        if sums[0] in (2, -2) and all(x == sums[0] for x in sums):
            n5.append(s)
    full = (1 << 16) - 1
    k5 = {}
    for X in itertools.combinations(range(16), 8):
        m = 0
        for pos in X:
            m |= 1 << pos
        c = Counter(s & m for s in n5)
        k5[m] = max(c.values())
    best1 = max(k5.values())
    best2 = max(k5[m] + k5[full ^ m] for m in k5)
    def vec(m):
        v = [0] * 5
        for pos in range(16):
            if (m >> pos) & 1:
                v[cls[pos]] += 1
        return tuple(v)
    w1 = sorted({vec(m) for m in k5 if k5[m] == best1})
    w2 = sorted({(vec(m), k5[m], k5[full ^ m]) for m in k5 if k5[m] + k5[full ^ m] == best2})
    print("sizes", L, ": |N_5| =", len(n5), "; sets X:", len(k5), "; largest K5(X) =", best1, "at X with vectors", w1[:6],
          "; largest K5(X)+K5(X') =", best2, "at (vector of X, K5(X), K5(X'))", w2[:6])
    return best2

if __name__ == "__main__":
    got = [run(L) for L in [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]]
    print("largest sums:", got, "; the text has 20, 32, 57; equal:", got == [20, 32, 57])
