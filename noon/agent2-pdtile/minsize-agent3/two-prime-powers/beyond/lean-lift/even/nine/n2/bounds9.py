"""List I of result.md: every triple (first split of the 3-tree; structure of the first live level of 5 or none;
structure of the live level of 7 or none) for nine elements, with the sum of the three bounds of the third text.
Exact rationals.  Two variants of the numbers BB(r) in lambda: 'table' = the table of Theorem 6 of the third text
(BB(3..6) = 1/4, 3/8, 1/4, 3/8), which is what the proof in result.md uses; 'exact' = beta(6) = 11/32 in place of 3/8.
With an argument: also a cross-check of lib.py's counter against eng.values."""
import sys
from fractions import Fraction as Fr
from lib import *

print('E3(1..9) recomputed by the recursion of the third text:', [str(E3[m]) for m in range(1, 10)])
assert [E3[m] for m in range(3, 10)] == [Fr(1, 4), 0, Fr(3, 16), Fr(1, 32), Fr(5, 32), Fr(1, 32), Fr(35, 256)]
two, three = splits(9)
s3 = [(9,)] + two + three
print('first splits of the 3-tree (%d kinds) with the term of Proposition 3, in 1/256:' % len(s3))
for s in s3: print('   ', s, T3(s) * 256)

def structs(q):
    out = [(None, None)]
    for R in range(0, 9 - q + 1):
        for sizes in partitions_into(9 - R, q): out.append((sizes, R))
    return out
s5, s7 = structs(5), structs(7)
def L(st): return Fr(0) if st[0] is None else lam(*st)
H3, H5 = (7, 1, 1), ((5, 1, 1, 1, 1), 0)
for variant, bb6 in (('table', Fr(3, 8)), ('exact', Fr(11, 32))):
    BBx[6] = bb6
    print('=== variant %s: BB(1..6) =' % variant, [str(BBx[r]) for r in range(1, 7)])
    for q, ss in ((5, s5), (7, s7)):
        print('structures of a live level of %d (%d kinds, "none" = no live level), lambda in 1/256:' % (q, len(ss)))
        for sizes, R in ss:
            if sizes is None: print('    none 0')
            else:
                assert min(sizes) == 1          # nine elements: a full group of 5 or 7 has a subclass of one element
                assert max(sizes) + 1 <= 6      # so lambda uses BB(r) for r <= 6 only
                print('   ', sizes, 'R =', R, lam(sizes, R) * 256)
    rows = []
    for a in s3:
        for b in s5:
            for cc in s7:
                rows.append((T3(a) + L(b) + L(cc), a, b, cc))
    rows.sort(key=lambda r: -r[0])
    heavy = [r for r in rows if r[1] == H3 and r[2] == H5]; rest = [r for r in rows if not (r[1] == H3 and r[2] == H5)]
    print('number of triples gone through:', len(rows), '; with first split (7,1,1) and the structure (5,1,1,1,1), R = 0 of 5:', len(heavy), '; the others:', len(rest))
    print('largest sum over the others (in 1/256):', max(r[0] for r in rest) * 256, 'at', [r[1:] for r in rest if r[0] == rest[0][0]])
    assert max(r[0] for r in rest) == Fr(47, 256)
    print('lambda of the structures of 7 (in 1/512), used for the %d triples with the heavy pair:' % len(heavy), [(str(cc), str(L(cc) * 512)) for cc in s7])
    print('the ten largest sums of all (in 1/256):')
    for r in rows[:10]: print('   ', r[0] * 256, r[1:])
BBx[6] = Fr(11, 32)

if len(sys.argv) > 1:
    from eng import values
    import random
    rng = random.Random(1); nchk = 0
    for n in (105, 45, 315, 75, 63, 225, 147, 525):
        for _ in range(12):
            m = rng.randint(5, 9); B = [rng.randrange(n) for _ in range(m)]
            if rng.random() < 0.5: B = [rng.choice(B[:4]) if rng.random() < 0.4 else b for b in B]
            mine = int(union(bad_all(B, n).values(), m).sum()); cnt, r = values(B, n)
            assert mine == cnt.get(0, 0), (B, n, mine, cnt.get(0, 0)); nchk += 1
    for B, n, want in (([0, 0, 0, 1, 2, 3, 39, 75, 90], 105, 96), ([0, 1, 2, 3, 39, 75, 90], 105, 28), ([0, 1, 2, 3, 9], 15, 8)):
        got = int(union(bad_all(B, n).values(), len(B)).sum()); print(B, 'on Z_%d:' % n, got, 'bad signings of', 2 ** len(B)); assert got == want
    print('counter of lib.py equal to eng.values (bad signings) on', nchk, 'random multisets')
