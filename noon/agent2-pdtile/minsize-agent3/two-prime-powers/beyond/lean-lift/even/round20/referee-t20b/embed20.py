# Referee: the best pairs / triples of classes met by test_tuples.py, put into whole multisets of twenty elements
# (class c: b -> c + 3 b on the 3-part, the same residue on the part prime to 3); exact counts of all 2^20 signings.
import exactlib as X

def embed(classes, n):
    k = X.v3(n)
    p3 = 3 ** k
    m = n // p3
    N = 3 * n
    B = []
    for c, cl in enumerate(classes):
        for b in cl:
            t = (c + 3 * (b % p3)) % (3 * p3)
            for x in range(t, N, 3 * p3):
                if x % m == b % m:
                    B.append(x)
                    break
            else:
                raise ValueError
    return B, N

CASES = [
    ('(10,8,2): pair with 3084, a pair of equal elements', 2835,
     [[2769, 1149, 672, 672, 1086, 2031, 975, 975, 1728, 2673], [2674, 1054, 649, 1594, 2754, 2754, 164, 1109], [0, 0]], 7008, 33786, 2 * 3084),
    ('(12,6,2): pair with 3072, a pair of equal elements', 2835,
     [[1841, 1841, 1028, 1595, 1439, 494, 1621, 1621, 28, 28, 81, 81], [2106, 216, 1413, 909, 1071, 1413], [0, 0]], 7408, 34026, 2 * 3072),
    ('(8,6,6): triple with 4544', 243,
     [[0, 0, 0, 0, 90, 90, 18, 18], [162, 162, 27, 27, 54, 54], [0, 0, 81, 81, 162, 162]], 5120, 35380, 4544),
    ('(10,6,4): pair with 864, four equal elements', 2835,
     [[1134, 2205, 1863, 1386, 1638, 819, 2352, 2271, 1302, 735], [0, 0, 1890, 1890, 945, 945], [0, 0, 0, 0]], 5856, 35558, 6 * 864),
    ('(8,8,4): pair with 752, four equal elements', 405,
     [[90, 90, 90, 90, 135, 135, 261, 261], [191, 56, 324, 324, 331, 331, 331, 331], [0, 0, 0, 0]], 4896, 34850, 6 * 752),
]
for name, n, classes, lemma, row, expect in CASES:
    t = X.tuples_common(classes[:2] if len(classes[2]) in (2, 4) and len(set(classes[2])) == 1 else classes, n)
    B, N = embed(classes, n)
    a = X.analyse(B, N)
    assert a['IIIout'] <= lemma and a['out'] <= row, ('FAILS', name, a, B, N)
    print('%s\n   tuples of the classes alone on Z_%d: %d; whole multiset on Z_%d %s:\n   first split %s, |III \\ F_0| %d (lemma %d; %s the %d expected), bad outside F_0 %d (row %d), bad %d'
          % (name, n, t, N, B, a['split'], a['IIIout'], lemma, 'EQUAL to' if a['IIIout'] == expect else 'DIFFERENT from', expect, a['out'], row, a['bad']))
