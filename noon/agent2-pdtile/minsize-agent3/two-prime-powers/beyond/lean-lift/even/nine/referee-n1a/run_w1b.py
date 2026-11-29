# Referee, second look: the Z_315 example of change 1 once more, with the set comparisons the revised text states.
from ref_eng import *
B = [3, 168, 15, 117, 123, 51, 213, 213, 69]
n = 315
c = Ctx(n, 9)
f = c.badmat(B)
col = lambda d: f[:, c.dix[d]]
print('classes modulo 5:', sorted(len(v) for v in cls(range(9), B, 5).values()), '| modulo 7:',
      sorted(len(v) for v in cls(range(9), B, 7).values()), '| 3-split (level, sizes):', three_split(B, n)[:2])
print('bad signings by divisor (of 512):', {d: 2 * int(col(d).sum()) for d in c.divs})
print('bad at 15 = bad at 5:', bool((col(15) == col(5)).all()), '| bad at 21 = bad at 7:', bool((col(21) == col(7)).all()))
print('pairwise disjoint 9 / 5 / 7:', not (col(9) & col(5)).any(), not (col(9) & col(7)).any(), not (col(5) & col(7)).any(),
      '| all bad:', 2 * int(f.any(axis=1).sum()))
# the first text's own Z_1155 example and the brief's example: are they the same multiset up to x -> ux + t ?
E1 = [0, 210, 420, 630, 840, 225, 765, 381, 1152, 1153, 1154]
E2 = [0, 1, 2, 3, 315, 390, 525, 735, 774, 930, 945]
from math import gcd
same = any(sorted((u * b + t) % 1155 for b in E1) == sorted(E2) for u in range(1155) if gcd(u, 1155) == 1 for t in range(1155))
c11 = Ctx(1155, 11)
print('first text\'s example', E1, 'bad:', c11.count_exact(E1), '| brief\'s example bad:', c11.count_exact(E2),
      '| equal up to x -> ux + t:', same)
