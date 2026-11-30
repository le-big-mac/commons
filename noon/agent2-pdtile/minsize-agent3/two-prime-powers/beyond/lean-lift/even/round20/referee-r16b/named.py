# Referee of R16b: the named multisets: the brief's record, R16a's A_X (eighteen elements) and B_X.
import sys, time
import numpy as np
from math import gcd
import pc

t0 = time.time()
REC = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
info, fails = pc.pieces(REC, 2835)
print('RECORD Z_2835:', info, 'FAILS', fails, 'total', info['BAD'] + info['F0'], flush=True)
print('seconds', round(time.time() - t0, 1), flush=True)

AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
n = 5005
tab = pc.bad_table(AX, n)
divs = pc.divisors(n)
H = 1 << 17
full = np.arange(H, dtype=np.int64) << 1
# the signing + on the first twelve, - on the last six: bits 12..17 set
x = (0b111111 << 12) >> 1
print('A_X: the signing + on twelve, - on six is bad at', [d for d in divs if tab[d][x]])
print('A_X: eighteen equal signs: bad at', [d for d in divs if tab[d][0]])
F0 = tab[1]
NA = np.zeros(H, dtype=bool)
for d in divs: NA |= tab[d]
NA &= ~F0
print("A_X: |N'| =", 2 * int(NA.sum()))
pat = {}
for h in np.nonzero(NA)[0]:
    ds = tuple(d for d in divs if tab[d][h])
    pat[ds] = pat.get(ds, 0) + 2
for ds in sorted(pat):
    g = 0
    for d in ds: g = gcd(g, d)
    print('   divisors', ds, 'signings', pat[ds], 'one divides all:', g in ds)
print('seconds', round(time.time() - t0, 1), flush=True)

BX = [13860, 7140, 420, 8715, 1995, 10290, 3570, 11865, 5145, 13440, 6720, 10725, 6435, 9867, 11583, 13299, 11935, 13156, 12155, 7931]
info, fails = pc.pieces(BX, 15015)
print('B_X Z_15015:', info, 'FAILS', fails, flush=True)
print('seconds', round(time.time() - t0, 1), flush=True)
