"""R1266: Lemma S1266 (c).  B one full group at a level i of 5 with both unions X u Y, X u Z large (one full group with five
even sizes: an order of (4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2), (10,2,2,2,2)).
k_X, k_Y, k_Z = the numbers of elements of X (twelve), Y, Z (six each) in the five classes.
FF(k_X,k_Y,k_Z) = the number of signings e of B for which (e|X, -e|Y) and (e|X, -e|Z) both have five equal class sums +-2
              = sum over u, u' = +-1 of prod over classes c of sum_s p(k_X(c), s) p(k_Y(c), s - 2u) p(k_Z(c), s - 2u'),
p(k, s) = the number of signings of k elements of sum s.  (The terms u != u' are 0: asserted.)
Goes through all k_X and all pairs (k_Y, k_Z), and for every list s = k_X + k_Y + k_Z (sorted) prints the largest FF and the
largest bound  FF + 20 (x_XY + x_XZ) + 4 (n_XY + n_XZ) + NB(s)  for |S'| + |N'(B)|, where for a large union A:
n_A = 544, 512, 482, 480, 484 (T18's Lemma N18 (b)), x_A = 32 (64 for (10,2,2,2,2)) = the most signings of N'(A) outside
'five equal sums'; NB(s) = N24's number (Lemma N24 (b)) for a heavy s, 17440 (H24's Statement 6) otherwise.
ASSERTS: every bound is at most 45378 = 501954 - 392480 - 64096."""
import itertools
from math import comb
def p(k, s):
    if (k + s) % 2 or abs(s) > k: return 0
    return comb(k, (k + s) // 2)
LARGE = {(4, 4, 4, 4, 2): (544, 32), (6, 4, 4, 2, 2): (512, 32), (6, 6, 2, 2, 2): (482, 32), (8, 4, 2, 2, 2): (480, 32), (10, 2, 2, 2, 2): (484, 64)}
NB = {(6, 6, 4, 4, 4): 30928, (8, 4, 4, 4, 4): 30784, (10, 4, 4, 4, 2): 29800, (6, 6, 6, 4, 2): 29056, (8, 6, 4, 4, 2): 28936,
      (12, 4, 4, 2, 2): 28552, (10, 6, 4, 2, 2): 28216, (14, 4, 2, 2, 2): 27616, (16, 2, 2, 2, 2): 26984, (8, 6, 6, 2, 2): 27256,
      (8, 8, 4, 2, 2): 27144, (12, 6, 2, 2, 2): 27096, (10, 8, 2, 2, 2): 26696}
assert len(NB) == 13 and all(sum(s) == 24 for s in NB)
def vecs(total, n=5):
    if n == 1:
        yield (total,); return
    for a in range(total + 1):
        for r in vecs(total - a, n - 1): yield (a,) + r
def key(v): return tuple(sorted(v, reverse=True))
VX = list(vecs(12)); V6 = list(vecs(6))
TARGET = 501954 - 392480 - 64096
assert TARGET == 45378
best = {}; ntri = 0; top = (0, None)
for kX in VX:
    part = [kY for kY in V6 if key(tuple(a + b for a, b in zip(kX, kY))) in LARGE]
    for kY in part:
        for kZ in part:
            ntri += 1
            ff = 0
            for u in (1, -1):
                for u2 in (1, -1):
                    t = 1
                    for c in range(5):
                        t *= sum(p(kX[c], s) * p(kY[c], s - 2 * u) * p(kZ[c], s - 2 * u2) for s in range(-kX[c], kX[c] + 1))
                        if t == 0: break
                    if u != u2: assert t == 0, (kX, kY, kZ)
                    ff += t
            lXY = key(tuple(a + b for a, b in zip(kX, kY))); lXZ = key(tuple(a + b for a, b in zip(kX, kZ)))
            s = key(tuple(a + b + c for a, b, c in zip(kX, kY, kZ)))
            nb = NB.get(s, 17440)
            sp = ff + 20 * (LARGE[lXY][1] + LARGE[lXZ][1]) + 4 * (LARGE[lXY][0] + LARGE[lXZ][0])
            bound = sp + nb
            assert bound <= TARGET, (kX, kY, kZ, ff, bound)
            b = best.get(s)
            if b is None or bound > b[0]: best[s] = (bound, ff, sp, nb, kX, kY, kZ, max(ff, b[5] if b else 0)) if False else (bound, ff, sp, nb, (kX, kY, kZ), max(ff, b[5] if b else 0))
            else: best[s] = b[:5] + (max(ff, b[5]),)
            if ff > top[0]: top = (ff, (kX, kY, kZ))
print("triples of vectors with both unions large: %d; lists s: %d" % (ntri, len(best)))
print("list s | heavy | largest FF | largest bound for |S'|+|N'(B)| = (bound for |S'|) + NB(s) | at k_X, k_Y, k_Z (FF there)")
for s in sorted(best, key=lambda s: -best[s][0]):
    b = best[s]
    print("%-18s %-5s %6d   %6d = %5d + %5d   %s (FF %d)" % (s, 'yes' if s in NB else 'no', b[5], b[0], b[2], b[3], b[4], b[1]))
print("largest FF of all: %d at %s" % top)
print("ASSERTED: every bound is at most %d; the terms u != u' are 0" % TARGET)
print("largest bound: %d; largest bound for |S'| alone: %d" % (max(b[0] for b in best.values()), max(b[2] for b in best.values())))
