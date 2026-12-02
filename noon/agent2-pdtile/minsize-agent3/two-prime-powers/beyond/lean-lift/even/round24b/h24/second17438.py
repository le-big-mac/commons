"""H24: the second value.  ((6,4,4,4,4); 2) at the second level of 5, one full group (4,4,4,4,4,2,2) at 7, and at 11 the form
(3,1^10), (1^11) of N24's Lemma A24 (A11) (two full groups at the second level of 11: 6 signings, sum 22 or -22):
|A(B)| = 2048 + 6 = 2054 and |N'(B)| = 15384 + 2054 = 17438.  On Z_21175 = Z_(25*7*121).  Every clause of h24lib.check is asserted too."""
import random, sys
import h24lib
n = 25 * 7 * 121; rng = random.Random(int(sys.argv[1])); K = int(sys.argv[2])
def crt3(x, y, z):
    return next(t for t in range(x, n, 25) if t % 7 == y and t % 121 == z)
for run in range(K):
    # 5: H in the class 0 modulo 5 with sizes (6,4,4,4,4) modulo 25; the pair in the class 1 modulo 5, one class modulo 25
    r5 = []
    for size, dg in zip([6, 4, 4, 4, 4], rng.sample(range(5), 5)): r5 += [5 * dg] * size
    r5 += [1 + 5 * rng.randrange(5)] * 2
    r7 = []
    for size, c in zip([4, 4, 4, 4, 4, 2, 2], rng.sample(range(7), 7)): r7 += [c] * size
    rng.shuffle(r7)
    c1, c2 = rng.sample(range(11), 2); d = rng.sample(range(11), 11)
    r11 = [c1 + 11 * d[0]] * 3 + [c1 + 11 * x for x in d[1:]] + [c2 + 11 * x for x in range(11)]
    rng.shuffle(r11)
    B = sorted(crt3(x, y, z) for x, y, z in zip(r5, r7, r11))
    o = h24lib.check(B, n)
    print('Z_%d: case %s, structure of level %d: %s ; |A(B)| = %d ; |N\'(B)| = %d ; B = %s' % (n, o['case'], o['i'], o['struct'], o['A'], o['NP'], B))
    assert o['case'] == 'E24' and o['struct'] == (((6, 4, 4, 4, 4),), (2,), 1) and o['A'] == 2054 and o['NP'] == 17438
print('17438 = 15384 + 2054 on each of the %d multisets (asserted)' % K)
