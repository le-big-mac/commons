# The scan of part 7 formed again: every family (y, z) of two odd classes, y >= z >= 3, y + z <= 200, beside one large even class,
# at every even size of the ranges given; exact integers; the fast loop is held against row_even_mixed on a sample.
import sys, time
from rules_lib import *
from rules_lib import _c
fam = [(y, z) for z in range(3, 100, 2) for y in range(z, 198, 2) if y + z <= 200]
assert len(fam) == 2450
# constants of a family that do not depend on m
K = {}
for (y, z) in fam:
    s = y + z
    cz = min(M(z) + NP(s) // 2, 2 ** z); cy = min(M(y) + NP(s) // 2, 2 ** y)
    K[(y, z)] = (cz, cy, M(z), M(y), NP(s), PP(y, z), O(y) * O(z))
def scan(m):
    assert m % 2 == 0 and m > 600
    NPm = NP(m); Zm = Z(m)
    NUo = {t: NU(m - t) for t in range(3, 198, 2)}
    best = (-1, None)
    for (y, z) in fam:
        cz, cy, Mz, My, NPs, pp, oo = K[(y, z)]
        x = m - y - z
        a = NUo[z]; c = NUo[y]          # NU(x+y) = NU(m-z), NU(x+z) = NU(m-y)
        # floor(NU(x+z)/2) and floor(NU(x+y)/2) are far above 2^z, 2^y here (x + z > 400): asserted on the sample below
        R6 = min(a * cz, c * cy)
        R6pp = min(a * Mz, c * My) + (NPs << x)
        Zx = Z(x)
        num = NPm + min(R6, R6pp) + Zx * pp + (Zx // 4) * oo
        if num > best[0]: best = (num, (x, y, z))
    return best, Zm
t0 = time.time()
# sample against the general function
for m in (602, 1098, 1182, 1302, 4000):
    for (y, z) in fam[::97]:
        x = m - y - z
        assert NU(x + z) // 2 > 2 ** z and NU(x + y) // 2 > 2 ** y
    (num, row), Zm = scan(m)
    assert num == row_even_mixed(*row)
    assert all(row_even_mixed(m - y - z, y, z) <= num for (y, z) in fam[::61])
print('sample of the fast loop against the general function: equal (5 sizes)')
def rng(lo, hi, label):
    top = None
    for m in range(lo, hi + 1, 2):
        (num, row), Zm = scan(m)
        if top is None or num * top[2] > top[0] * Zm: top = (num, row, Zm, m)
        _c.clear()
    num, row, Zm, m = top
    print('%s: even sizes %d..%d (%d sizes), 2450 families each: largest %s (down) %s (up) at %d, the row %s' % (label, lo, hi, (hi - lo) // 2 + 1, dec(num, Zm, 9), dec(num, Zm, 6, up=True), m, row)); sys.stdout.flush()
    return top
a = rng(602, 1098, 'A'); b_ = rng(1100, 1300, 'B'); c = rng(1302, 4000, 'C')
for m in (6000, 10000, 20000, 50000):
    (num, row), Zm = scan(m); print('size %d: largest of the 2450 families %s (down, nine places), the row %s' % (m, dec(num, Zm, 9), row)); _c.clear(); sys.stdout.flush()
print('largest over 602..4000 is at 1182:', all(b_[0] * t[2] > t[0] * b_[2] for t in (a, c)), '| seconds %.0f' % (time.time() - t0))
# the odd row (m-202, 190, 12) against its form beyond 24919
def form(m): return NU(m) + NU(m - 12) * 2**12 + b(m - 202) * b(190) * b(12)
ne = 0; n = 0
for m in list(range(24921, 60002, 400)) + [100001, 300001]:
    r, R6, R6pp = row_odd_mixed(m - 202, 190, 12); n += 1
    if r != form(m): ne += 1
    _c.clear()
print('odd row (m-202,190,12) against the form at %d sizes from 24921 to 60001 (every 400th), 100001, 300001: unequal at %d' % (n, ne))
# does the row rise at every odd m from 601 to 24517?
prev = None; falls = 0; n = 0
for m in range(601, 24520, 2):
    r, R6, R6pp = row_odd_mixed(m - 202, 190, 12); Mm = M(m); n += 1
    if prev is not None and not r * prev[1] > prev[0] * Mm: falls += 1
    prev = (r, Mm)
    if m % 2000 < 2: _c.clear()
print('odd row (m-202,190,12): every odd m from 601 to 24519 (%d sizes): steps at which it does not rise: %d | seconds %.0f' % (n, falls, time.time() - t0))
