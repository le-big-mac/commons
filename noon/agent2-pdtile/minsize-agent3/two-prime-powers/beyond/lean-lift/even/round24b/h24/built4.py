"""H24: four numbers that the text calls attained, each on built multisets of Z_1925: one full group H at the second level of 5 with the
other elements in one class, one full group (4,4,4,4,4,2,2) at 7, one full group (4,2^10) at 11.  |N'(B)| = P(S) + 2056.
Every clause of h24lib.check is asserted too."""
import random, sys
import h24lib
n = 25 * 7 * 11; rng = random.Random(int(sys.argv[1])); K = int(sys.argv[2])
def crt3(x, y, z):
    return next(t for t in range(x, n, 25) if t % 7 == y and t % 11 == z)
LIST = [((6, 4, 4, 4, 4), 2, 17440, 'E24'), ((6, 6, 4, 4, 2), 2, 16456, 'E24'), ((8, 4, 4, 4, 2), 2, 16392, 'E24'), ((4, 4, 4, 2, 2), 8, 11016, 'E+')]
for H, R, want, case in LIST:
    for run in range(K):
        r5 = []
        for size, dg in zip(H, rng.sample(range(5), 5)): r5 += [5 * dg] * size                   # H in the class 0 modulo 5
        r5 += [1 + 5 * rng.randrange(5)] * R                                                     # the others: one class modulo 25
        r7 = []
        for size, c in zip([4, 4, 4, 4, 4, 2, 2], rng.sample(range(7), 7)): r7 += [c] * size
        rng.shuffle(r7)
        r11 = []
        for size, c in zip([4] + [2] * 10, rng.sample(range(11), 11)): r11 += [c] * size
        rng.shuffle(r11)
        B = sorted(crt3(x, y, z) for x, y, z in zip(r5, r7, r11))
        o = h24lib.check(B, n)
        print('Z_%d: case %s, level %d: %s with a class of %d outside ; |A(B)| = %d ; |N\'(B)| = %d ; B = %s' % (n, o['case'], o['i'], H, R, o['A'], o['NP'], B))
        assert o['case'] == case and o['struct'] == ((H,), (R,), 1) and o['A'] == 2056 and o['NP'] == want
print('17440, 16456, 16392 and 11016, each on %d built multiset(s) (asserted)' % K)
