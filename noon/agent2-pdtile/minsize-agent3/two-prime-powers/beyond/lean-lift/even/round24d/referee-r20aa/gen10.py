# Referee r20aa: multisets with many signings of S that have tau = 0 (for the second sentence of Lemma Q and for
# Lemma I24): A = C u P is (4,4,4,4,2,2,2) at 7, the two elements of P in two different classes modulo 7, and P'
# with the residues of P modulo 7 (equal or crossed against the other primes).
import random, sys
import importlib.util
spec = importlib.util.spec_from_file_location('g3', 'gen3lib.py')
g3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3)
rng = random.Random(int(sys.argv[1]))
for t in range(int(sys.argv[2])):
    lab = list(range(7)); rng.shuffle(lab)
    sizes = [4, 4, 4, 4, 2, 2, 2]
    a, b = rng.sample(range(7), 2)
    sizes[a] -= 1; sizes[b] -= 1
    Cc = []
    for c, k in zip(lab, sizes):
        Cc += [c] * k
    rng.shuffle(Cc)
    r7 = Cc + [lab[a], lab[b]] + ([lab[a], lab[b]] if t % 2 == 0 else [lab[b], lab[a]])
    kind5 = ['one', 'rand', 'cross'][t % 3]
    if kind5 == 'one':
        r5 = [0] * 24
    elif kind5 == 'rand':
        r5 = [rng.randrange(5) for _ in range(24)]; r5[22], r5[23] = r5[20], r5[21]
    else:
        r5 = [rng.choice([0, 1]) for _ in range(20)] + [0, 1, 1, 0]
    r11 = [0] * 24 if t % 4 < 2 else ([rng.choice([0, 1]) for _ in range(20)] + [0, 1, 0, 1])
    a3 = rng.choice([1, 2])
    r3 = [((0 if k < 20 else (1 if k < 22 else 2)) + 3 * rng.choice([0, 1])) % 3 ** a3 for k in range(24)]
    mods = [3 ** a3, 5, 7, 11]
    n = 3 ** a3 * 385
    B = [g3.crt([r3[k], r5[k], r7[k], r11[k]], mods) for k in range(24)]
    g3.out('T%d P in two classes modulo 7 (A = (4,4,4,4,2,2,2) at 7), 5: %s, on Z_%d' % (t, kind5, n), n, B)
