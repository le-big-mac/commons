# Referee: from V1 (Z_42525) change the residues modulo 7 of the twelve pairs: the structure (4,4,4,4,4,2,2) on B
# with A = X u Z as (4,4,2,2,2,2,2), then a climb by moves of one pair modulo 7 (exact counts of all signings).
import sys, time, random
import numpy as np
import cnt24
from cnt24 import crt, bad_idx, divisors

n = 42525
V1 = [1950, 6319, 7050, 16049, 17502, 27704, 29403, 29909, 34776, 34803, 39126, 40339]
cls = {0: [], 1: [], 2: []}
by = {}
for b in V1:
    by.setdefault(b % 3, []).append(b)
groups = sorted(by.values(), key=len, reverse=True)
X, Y, Z = groups
assert (len(X), len(Y), len(Z)) == (7, 3, 2), (X, Y, Z)
DS = divisors(n)

def total(pairs):
    B = [b for b in pairs for _ in (0, 1)]
    bad = np.zeros(1 << 24, dtype=bool)
    for d in DS:
        bad[bad_idx(B, d)] = True
    return int(bad.sum())

def with7(pairs, r7):
    return [crt([b % 6075, r], [6075, 7]) for b, r in zip(pairs, r7)]

order = X + Y + Z
t0 = time.time()
base = total(order)
print("V1 by my counter: %d (text 3197260); X %s Y %s Z %s; residues modulo 7: %s" % (base, X, Y, Z, [b % 7 for b in order]))
# classes at 7: {X,X},{X,X},{Z1,Y1},{Z2,Y2},{X,Y3},{X},{X}
starts = {"B (4,4,4,4,4,2,2) at 7, A (4,4,2,2,2,2,2), Z two pairs each with a pair of Y": [0, 0, 1, 1, 4, 5, 6, 2, 3, 4, 2, 3],
          "B (4,4,4,4,4,2,2) at 7, A (4,4,2,2,2,2,2), Z one class of four of A, Y on three pairs of X": [0, 0, 1, 2, 3, 5, 6, 1, 2, 3, 4, 4]}
rnd = random.Random(int(sys.argv[1])); limit = int(sys.argv[2])
best_all = base
for name, r7 in starts.items():
    cur = total(with7(order, r7)); cnt = 1
    print("%s: %d (%+d against V1)" % (name, cur, cur - base)); sys.stdout.flush()
    start = cur; improved = True
    while improved and time.time() - t0 < limit:
        improved = False
        moves = [(i, r) for i in range(12) for r in range(7) if r != r7[i]]
        rnd.shuffle(moves)
        for i, r in moves:
            if time.time() - t0 >= limit:
                break
            t = list(r7); t[i] = r
            c = total(with7(order, t)); cnt += 1
            if c > cur:
                cur, r7 = c, t; improved = True
                break
    print("   climb by one pair modulo 7: %d counts, from %d to %d (%+d against V1); residues modulo 7 at the end: %s; classes modulo 7: %s; %d s" % (
        cnt, start, cur, cur - base, r7, sorted([2 * r7.count(x) for x in set(r7)], reverse=True), time.time() - t0))
    best_all = max(best_all, cur)
    sys.stdout.flush()
print("largest count met: %d (%+d against V1's %d)" % (best_all, best_all - base, base))
