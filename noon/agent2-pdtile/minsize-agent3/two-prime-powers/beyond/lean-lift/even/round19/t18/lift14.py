"""T18: the first split (14,2,2) built from the fourteen-element text's multiset with 4046 bad signings.
C = 3 * (that multiset) on Z_2835 (all in the class 0 modulo 3; its own 3-tree one level deeper), and two pairs
{p, p}, {p', p'} with p = 1, p' = 2 modulo 3; the residues of p and p' modulo 5 and modulo 7 run over all values
(the digits of p, p' at 9, 27, 81 do not matter: the pairs are equal elements).  Exact counts (lib18.count).
usage: lift14.py PART NPARTS"""
import sys, itertools
import lib18
part, nparts = int(sys.argv[1]), int(sys.argv[2])
C14 = [97, 97, 127, 127, 298, 298, 469, 469, 481, 481, 500, 500, 870, 870]; n = 2835
assert lib18.count(C14, 945) == 4046
C = [(3 * c) % n for c in C14]
def crt(r3, r5, r7):
    for x in range(105):
        if x % 3 == r3 and x % 5 == r5 and x % 7 == r7: return x
best = (0, None); hist = {}; k = 0
for (a5, a7, b5, b7) in itertools.product(range(5), range(7), range(5), range(7)):
    k += 1
    if k % nparts != part: continue
    p, q = crt(1, a5, a7), crt(2, b5, b7); B = C + [p, p, q, q]
    c = lib18.count(B, n); hist[c] = hist.get(c, 0) + 1
    if c > best[0]:
        best = (c, sorted(B)); print('new best %d: p = %d, q = %d (residues modulo 5, 7: %d, %d and %d, %d)' % (c, p, q, a5, a7, b5, b7), flush=True)
tot, det = lib18.count(best[1], n, detail=True)
print('part %d of %d: %d placements counted; counts met: %s' % (part, nparts, sum(hist.values()), sorted(hist.items(), reverse=True)[:8]))
print('BEST: %d bad signings on Z_%d: %s  by the least divisor: %s  classes modulo 3, 5, 7: %s %s %s' % (tot, n, best[1], det, lib18.classes(best[1], 3), lib18.classes(best[1], 5), lib18.classes(best[1], 7)))
