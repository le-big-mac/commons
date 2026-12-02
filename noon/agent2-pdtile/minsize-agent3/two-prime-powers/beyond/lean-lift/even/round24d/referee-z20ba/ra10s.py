# ra10s.py -- referee z20ba: Statement 4, structure (c) with the seven elements at the SECOND level of 7 (one class modulo 7,
# seven classes modulo 49), and near misses of it; checks of ra10.py.  Moduli 25*49, 125*49, 25*49*11; i = 1.
import sys, random
import ra10
from ra10 import crt
def gen_s(rng, control=False):
    mods = rng.choice([[25, 49], [25, 49], [125, 49], [25, 49, 11]])
    lev = 2 if mods[0] == 25 else 3
    ds = list(range(5)); rng.shuffle(ds)
    d2 = [ds[0]] * 6 + ds[1:5]
    if lev == 3 and rng.random() < 0.5: r5 = [25 * a for a in d2]          # (6,1,1,1,1) at 125, one class modulo 25
    else: r5 = [5 * a + (25 * rng.choice([0, 0, 1]) if lev == 3 else 0) for a in d2]
    npair = rng.choice([0, 1, 2, 3])
    cl = [1, 2, 3, 1]
    for z in range(npair):
        x = cl[z] + 5 * rng.randrange(5) + (25 * rng.randrange(5) if lev == 3 else 0)
        y = x if rng.random() < 0.85 else cl[z] + 5 * rng.randrange(5)
        r5 += [x, y]
    N = len(r5)
    c0 = rng.randrange(7); t = list(range(7)); rng.shuffle(t)
    mode = rng.choice(['two', 'two', 'two', 'one', 'mixed'])
    if mode == 'two': r7 = [c0 + 7 * t[1 + z] for z in range(6)] + [c0 + 7 * t[0]] * (N - 6)          # seven classes modulo 49 inside one class modulo 7
    elif mode == 'one': r7 = [t[1 + z] + 7 * rng.randrange(7) for z in range(6)] + [t[0] + 7 * rng.choice([0, 0, 1])] * 1 + [t[0]] * (N - 7)
    else: r7 = [c0 + 7 * t[1 + z] for z in range(6)] + [rng.choice([c0, c0, t[3]]) + 7 * t[0] for _ in range(N - 6)]
    if rng.random() < 0.2: r7[rng.randrange(N)] = rng.randrange(49)
    for z in range(10, N, 2):
        if rng.random() < 0.85: r7[z + 1] = r7[z]
    res = [r5, r7]
    if len(mods) == 3:
        pal = [rng.randrange(11) for _ in range(rng.choice([1, 1, 2]))]; res.append([rng.choice(pal) for _ in range(N)])
    n = 1
    for q in mods: n *= q
    U = [crt([res[z][k] for z in range(len(mods))], mods) for k in range(N)]
    return n, U, list(range(10)), 's', 10, 1
if __name__ == '__main__':
    ra10.gen = gen_s
    ra10.run(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), False)
