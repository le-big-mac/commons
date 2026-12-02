# Referee r20aa: multisets that never part at 5 (one class modulo the whole 5-part), for Lemma SP (0) with S_5 empty;
# and multisets with random classes at 5 and structure at 7, 11 (the pairs with the same residues there).
import random, sys
import importlib.util
spec = importlib.util.spec_from_file_location('g3', 'gen3lib.py')
g3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3)
rng = random.Random(int(sys.argv[1]))
for t in range(int(sys.argv[2])):
    a3 = rng.choice([1, 2]); b5 = rng.choice([1, 2])
    mods = [3 ** a3, 5 ** b5, 7, 11]
    n = 3 ** a3 * 5 ** b5 * 77
    r3 = [((0 if k < 20 else (1 if k < 22 else 2)) + 3 * rng.choice([0, 1])) % 3 ** a3 for k in range(24)]
    if t % 2 == 0:
        r5 = [rng.randrange(5 ** b5)] * 24; kind = 'never parts at 5'
    else:
        r5 = [rng.randrange(5) for _ in range(24)]; kind = 'random classes at 5'
        r5[22], r5[23] = r5[20], r5[21]
    r7 = g3.deal7(rng); r11 = g3.deal11(rng)
    r7[22], r7[23] = (r7[20], r7[21]) if rng.random() < 0.5 else (r7[21], r7[20])
    r11[22], r11[23] = (r11[20], r11[21]) if rng.random() < 0.5 else (r11[21], r11[20])
    B = [g3.crt([r3[k], r5[k], r7[k], r11[k]], mods) for k in range(24)]
    g3.out('K%d %s, on Z_%d' % (t, kind, n), n, B)
