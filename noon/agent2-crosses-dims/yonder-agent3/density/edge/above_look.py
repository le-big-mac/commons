"""agent3, 16 Dec 2026.  My own count, after the reader's eighteenth report (its finding 1): how far above a seventh of the
cells does the best shift of the tiling x + 2y + 3z = s (mod 7) lie in a box?  Counted from the definition, cell by
cell, for every box with sides from 10 to 16 (every case of the three sides' remainders by seven), and for the two
boxes that the reader names.   usage: above_look.py"""
import itertools
from fractions import Fraction as F
def shifts(m, n, h):
    cnt = [0] * 7
    for x in range(m):
        for y in range(n):
            for z in range(h): cnt[(x + 2 * y + 3 * z) % 7] += 1
    return cnt
for box in ((10, 12, 13), (12, 13, 17)):
    c = shifts(*box); v = box[0] * box[1] * box[2]; print('box %dx%dx%d: %d cells, a seventh %.3f; the seven shifts hold %s; the best %d, which is %s above a seventh' % (box + (v, v / 7, c, max(c), max(c) - F(v, 7))))
worst = F(0); cases = {}; n87 = 0
for m, n, h in itertools.product(range(10, 17), repeat=3):
    v = m * n * h; ex = max(shifts(m, n, h)) - F(v, 7); cases[(m % 7, n % 7, h % 7)] = ex; worst = max(worst, ex)
assert len(cases) == 343
n87 = sum(1 for e in cases.values() if e == F(8, 7)); uns = set(tuple(sorted(k)) for k, e in cases.items() if e == F(8, 7)); anyorder = sum(1 for k in cases if any(cases[p] == F(8, 7) for p in itertools.permutations(k)))
print('over the 343 cases of the three sides\' remainders by seven (boxes with sides 10 to 16): the best shift is at most %s above a seventh; it is exactly 8/7 above in %d cases; in %d cases if the axes may be taken in another order' % (worst, n87, anyorder))
print('how far above a seventh the best shift lies, and in how many cases: %s' % sorted(((str(e), sum(1 for x in cases.values() if x == e)) for e in set(cases.values())), key=lambda t: F(t[0])))
more1 = sum(1 for e in cases.values() if e > 1); print('cases in which the best shift is more than 1 above a seventh: %d' % more1)
