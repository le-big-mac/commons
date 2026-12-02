# Referee r20aa: more structured multisets (my own builder): the list (6,6,4,4,4) at the SECOND level of 5
# (B in one class modulo 5), case by case; and the record's residues with the classes modulo 5 dealt again.
import random, sys
import importlib.util
spec = importlib.util.spec_from_file_location('g3', 'gen3lib.py')
g3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3)

def fam_list2(rng, count):
    for t in range(count):
        a3, j0 = [(1, 1), (2, 1), (2, 2)][t % 3]
        case = g3.CASES[t % len(g3.CASES)]
        mods = [3 ** a3, 25, 7, 11]
        n = mods[0] * 25 * 77
        base = 3 ** (j0 - 1)
        hi = 3 ** a3 // 3 ** j0
        pool = [rng.randrange(hi) for _ in range(rng.choice([1, 2, 3]))]
        r3 = [(base * (0 if k < 20 else (1 if k < 22 else 2)) + 3 ** j0 * rng.choice(pool)) % 3 ** a3 for k in range(24)]
        c0 = rng.randrange(5)
        r5 = [c0 + 5 * c for c in g3.deal5(case, rng)]
        r7 = g3.deal7(rng)
        r11 = g3.deal11(rng)
        B = [g3.crt([r3[k], r5[k], r7[k], r11[k]], mods) for k in range(24)]
        g3.out('M%d case %s at level 2 of 5 on Z_%d (3^%d j0=%d)' % (t, case, n, a3, j0), n, B)

what = sys.argv[1]
rng = random.Random(int(sys.argv[2]))
if what == 'list2':
    fam_list2(rng, int(sys.argv[3]))
