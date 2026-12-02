# One-off: triples whose class of eight has 3-split (3,3,2) with signings of O on two levels (2 at j_Y, 4 at the split
# level of the classes of three), to test the sum over the signings of O(Y) in Lemma F86; and the triple with 60656.
import itertools
from rlib86 import crt
from tri86r import show, fam

n = 243 * 5
q = 243


def el(r3, r5):
    return crt([(r3, q), (r5, 5)])


cnt = 0
for (jY, jT) in [(1, 2), (1, 3), (2, 3), (2, 4), (1, 4)]:
    a, b = 3 ** (jY - 1), 3 ** (jT - 1)
    T = [el(0, 0), el(b, 1), el(2 * b, 2)]
    T2 = [el(a, 0), el(a + b, 1), el(a + 2 * b, 2)]
    P = [el(2 * a, 3), el(2 * a, 4)]
    Y = T + T2 + P
    for (jX, v6, vZ) in [(1, 2, 3), (2, 3, 4), (3, 4, 5), (4, 5, 1), (3, 5, 2), (2, 4, 1), (1, 3, 2), (2, 5, 3)]:
        X, _, Z = fam(jX, v6, 1, vZ, 5, 5, [0, 1, 2, 3, 4], [0] * 8, [0] * 6)
        r = show('Y (3,3,2) with j_Y = %d, j_T = %d' % (jY, jT), X, Y, Z, n)
        assert r['nOY'] == 6 and len(r['aY']) == 2, r
        cnt += 1
print('%d triples with a class of eight on two levels; every assertion of Lemma F86 held' % cnt)
