# Referee r20aa: case (delta=) with signings of S at multiples of 5^i, built on purpose (my own construction; see report):
# both pairs split over the two classes of six; A = B minus P' has the classes (5,5,4,4,4); each class of five of A is
# (1^5) at the second level of 5, q = p_1 and q' = p_2 modulo 25, and each class of four lies in one class modulo 25.
import random, sys
import importlib.util
spec = importlib.util.spec_from_file_location('g3', 'gen3lib.py')
g3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3)
rng = random.Random(int(sys.argv[1]))
r25 = [0, 5, 10, 15, 1, 6, 11, 16, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 20, 21, 20, 21]
r3 = [0] * 20 + [1, 1, 2, 2]
B = [g3.crt([r3[k], r25[k]], [3, 25]) for k in range(24)]
g3.out('D0 delta= built for the kind k > i, on Z_75', 75, B)
# the classes of four as two pairs modulo 25
r25b = [0, 5, 10, 15, 1, 6, 11, 16, 2, 2, 7, 7, 3, 3, 8, 8, 4, 4, 9, 9, 20, 21, 20, 21]
B = [g3.crt([r3[k], r25b[k]], [3, 25]) for k in range(24)]
g3.out('D1 delta= built for the kind k > i, fours as two pairs modulo 25, on Z_75', 75, B)
# P' crossed at 25 against 5: q = p_2 modulo ... (not the same residues modulo 25): S_5 should lose them
r25c = list(r25); r25c[22], r25c[23] = 15, 16
B = [g3.crt([r3[k], r25c[k]], [3, 25]) for k in range(24)]
g3.out('D2 the same with q, q\' moved to other digits (pairs not congruent modulo 25)', 75, B)
for t in range(int(sys.argv[2])):
    r7 = g3.deal7(rng); r11 = g3.deal11(rng)
    rr = list(r25 if t % 2 == 0 else r25b)
    # the pairs keep the same residues modulo 7 and 11 with probability 1/2
    if rng.random() < 0.5:
        r7[22], r7[23] = r7[20], r7[21]; r11[22], r11[23] = r11[20], r11[21]
    a3 = rng.choice([1, 2])
    r3x = [(c + 3 * rng.choice([0, 1])) % 3 ** a3 for c in r3]
    mods = [3 ** a3, 25, 7, 11]
    n = 3 ** a3 * 25 * 77
    B = [g3.crt([r3x[k], rr[k], r7[k], r11[k]], mods) for k in range(24)]
    g3.out('D%d delta= built for the kind k > i, with residues modulo 7 and 11 dealt, on Z_%d' % (t + 3, n), n, B)
