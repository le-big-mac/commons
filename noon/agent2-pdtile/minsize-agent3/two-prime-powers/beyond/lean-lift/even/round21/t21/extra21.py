"""Role T21, after the referees' reports.  (1) The numbers of structures and of pairs (structure, placement) of Lemma
Z21's table: with pieces of equal size told apart by index (the table's convention) and up to the order of equal
pieces (the second referee's change 6).  (2) The multiset of the text O21's Proposition X, counted exactly."""
from itertools import product
import lib21, zq21
M = 21
for q in (11, 13, 17, 19):
    ns = 0; nidx = 0; canon = set()
    for r in range(0, q):
        k = q - r
        for tsum in (range(2 * r, M - k + 1) if r else [0]):
            for Ts in (zq21.parts_min2(tsum) if r else [()]):
                if len(Ts) != r: continue
                R = M - k - tsum
                if R == 1: continue
                for Us in zq21.parts_min2(R):
                    ns += 1; sizes = list(Ts) + list(Us)
                    for pl in product([None] + list(range(len(sizes))), repeat=3):
                        if any(sum(p - 1 for p, j in zip((3, 5, 7), pl) if j == i) > sizes[i] for i in range(len(sizes))): continue
                        nidx += 1
                        canon.add((k, Ts, Us, tuple(sorted((i < len(Ts), sizes[i], tuple(p for p, j in zip((3, 5, 7), pl) if j == i)) for i in range(len(sizes))))))
    print('q = %d: structures %d; pairs of a structure and a placement, equal pieces told apart by index: %d; up to the order of equal pieces: %d' % (q, ns, nidx, len(canon)))
B = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
cnt, byd = lib21.count(B, 4849845, detail=True)
print('the multiset of O21\'s Proposition X on Z_4849845: exact count %d; classes modulo 7: %s; by the least divisor: %s' % (cnt, lib21.sizes(B, 7), byd))
assert cnt == 245720
