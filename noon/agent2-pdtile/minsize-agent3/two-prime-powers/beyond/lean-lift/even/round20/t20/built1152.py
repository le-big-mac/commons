"""T20: one built multiset that is not a heavy group of 5: ((4,4,4,4,2); 2) at level 2 of 5 and one full group
(4,4,4,2,2,2,2) at 7, on Z_175; its |N'| by exact count (fast20), by divisor."""
import numpy as np, fast20, lib20
r25 = [0, 0, 5, 5, 10, 10, 15, 15, 20, 1]; r7 = [0, 1, 2, 0, 1, 2, 3, 4, 5, 6]
P = []
for a, b in zip(r25, r7):
    x = next(v for v in range(175) if v % 25 == a and v % 7 == b); P += [x, x]
bs = fast20.bad_sets(P, 175); F0 = bs[1]
tot = np.zeros(len(F0), dtype=bool)
for d in bs:
    if d > 1: tot |= bs[d]
print('B =', sorted(P), 'on Z_175; classes modulo 5:', lib20.classes(P, 5), 'modulo 25:', lib20.classes(P, 25), 'modulo 7:', lib20.classes(P, 7))
print('|N\'(B)| =', 2 * int((tot & ~F0).sum()), '; outside F_0 by divisor (not disjoint):', {d: 2 * int((bs[d] & ~F0).sum()) for d in bs if d > 1})
