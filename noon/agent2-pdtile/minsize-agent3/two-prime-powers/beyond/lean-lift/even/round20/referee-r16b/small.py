# Referee of R16b (main copy): two short checks with my own counter (pc.py).
# (1) copy B's multiset on Z_1001 with the kinds 11 and 13 together; (2) its eighteen elements: the sums of the
# signings of the kinds 11 and 13 (the referee's fact: +-4 or +-18 for 11, +-6 for 13).
import numpy as np
import pc
B = [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286]
tot, by = pc.total_bad(B, 1001)
print('twenty on Z_1001: bad in all', tot, 'by divisor', by)
A = B[2:]
tab = pc.bad_table(A, 1001)
m = len(A)
for d in sorted(tab):
    if d > 1 and tab[d].any():
        idx = np.nonzero(tab[d] & ~tab[1])[0]
        full = idx << 1
        s = m - 2 * pc.popc(full)
        print('eighteen on Z_1001: bad at', d, 'outside sum 0:', 2 * len(idx), 'sums (up to sign):', sorted(set(abs(int(x)) for x in s)))
AX = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289]
tab = pc.bad_table(AX, 5005)
for d in sorted(tab):
    if d > 1 and tab[d].any():
        idx = np.nonzero(tab[d] & ~tab[1])[0]
        s = 18 - 2 * pc.popc(idx << 1)
        print('A_X: bad at', d, 'outside sum 0:', 2 * len(idx), 'sums (up to sign):', sorted(set(abs(int(x)) for x in s)),
              'top levels live:', pc.top_live(AX, d))
R2 = [1025, 1025, 1265, 1265, 2672, 2672, 2828, 2828, 3914, 3914, 4493, 4493, 4846, 4846, 4881, 4881, 5072, 5072, 7319, 7319]
R3 = [1579, 1579, 1795, 1795, 4042, 4042, 6490, 6490, 8966, 8966, 10348, 10348, 10348, 10348, 10401, 10401, 10612, 10612, 11569, 11569]
for nm, R, n in (('Z_8505', R2, 8505), ('Z_14175', R3, 14175)):
    info, fails = pc.pieces(R, n)
    print('RECORD', nm, {k: info[k] for k in ('BAD', 'T', 'S', 'W', 'NP', 'E', 'XW', 'Y', 'splitC', 'case', 'least', 'A_dbl', 'A1_dbl', 'A_EX', 'A1_EX')}, 'FAILS', fails, 'total', info['BAD'] + info['F0'])
# the author's nearest count outside (4,4,4,4,4)
NB = [1782, 1782, 1305, 1305, 2691, 2691, 165, 165, 2217, 2217, 2001, 2001, 1059, 1059, 2031, 2031, 1183, 1183, 413, 413]
info, fails = pc.pieces(NB, 2835)
print('NEAREST', {k: info[k] for k in ('BAD', 'T', 'S', 'W', 'NP', 'E', 'XW', 'Y', 'splitC', 'case', 'A_g44442', 'A1_g44442', 'A_dbl', 'A1_dbl')}, 'FAILS', fails, 'total', info['BAD'] + info['F0'])
