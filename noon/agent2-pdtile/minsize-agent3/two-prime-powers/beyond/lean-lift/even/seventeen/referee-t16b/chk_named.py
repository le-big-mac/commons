# Named multisets met by my runs, recounted exactly by divisor (rfcore): the multiset with 2348 outside F_0 that is not
# made of eight pairs (walk.py, goal total, seed 43); the multiset of the row (12,2,2) with 2264 outside F_0 and the one
# with S = 34 (r1222.py, seed 21); the multiset with |S'| = 10 lifted nowhere (Z_15).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc
named = [
 ('15218 without eight pairs (walk, goal total, seed 43)', 945, [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 593, 620, 700, 700, 908, 935]),
 ('row (12,2,2), largest count outside F_0 (r1222, seed 21)', 945, [465, 780, 192, 867, 777, 462, 690, 690, 666, 666, 558, 243, 34, 34, 884, 884]),
 ('row (12,2,2), S = 34 and II outside N\' = 1618 (r1222, seed 21)', 1155, [936, 936, 960, 1065, 903, 1113, 996, 1101, 297, 507, 1035, 510, 214, 109, 599, 494]),
 ('row (12,2,2), largest count outside F_0 of the walk (walk1222, seed 51)', 945, [71, 144, 253, 348, 422, 438, 579, 579, 690, 711, 792, 807, 819, 820, 843, 852]),
 ('the text\'s named16: search run 301, Z_945 (text: 15218)', 945, [431, 431, 578, 578, 582, 582, 681, 681, 685, 685, 689, 689, 847, 847, 915, 915]),
 ('the text\'s named16: search run 301, Z_2835 (text: 15218)', 2835, [677, 677, 940, 940, 1348, 1348, 1644, 1644, 1716, 1716, 2062, 2062, 2135, 2135, 2733, 2733]),
 ('the text\'s named16: search run 302, Z_2835 (text: 15218)', 2835, [619, 619, 1017, 1017, 1406, 1406, 1533, 1533, 1919, 1919, 1951, 1951, 1960, 1960, 2580, 2580]),
 ('the text\'s named16: largest S, Z_405 (text: 14870, N\' 120, S\' 8)', 405, [28, 28, 190, 190, 191, 199, 199, 207, 207, 212, 212, 386, 387, 387, 396, 396]),
 ('the text\'s named16: largest N\', Z_385 (text: 13006, N\' 136)', 385, [77, 77, 121, 121, 132, 193, 200, 209, 264, 278, 297, 308, 330, 336, 358, 381]),
 ('|S\'| = 10 (exh15all)', 15, [10, 1, 7, 13, 4, 4, 5, 11, 2, 8, 14, 14, 0, 6, 12, 3]),
]
for name, n, B in named:
    tot, f0, least, each = rc.by_least_divisor(B, n)
    R = rc.analyse(B, n)
    print(name, ':', sorted(B), 'on Z_%d' % n)
    print('   bad signings of 65536:', tot, '; with sum 0:', f0, '; beyond:', tot - f0, '; by the least divisor at which bad:', least)
    print('   pieces:', {k: v for k, v in R.items() if k not in ('n',)})
    print('   first live level of 5:', rc.first_live(B, n, 5), '; of 7:', rc.first_live(B, n, 7), '; different elements:', len(set(B)))
    for p in (3, 9, 27, 5, 7):
        if n % p == 0:
            cl = {}
            for b in B: cl.setdefault(b % p, []).append(b)
            print('   classes modulo %d:' % p, sorted(cl.values(), key=lambda c: (-len(c), c)))
