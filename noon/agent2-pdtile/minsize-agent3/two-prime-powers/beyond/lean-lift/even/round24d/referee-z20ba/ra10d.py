# ra10d.py -- referee z20ba: a denser search around Statement 4 with the checks of ra10.py: U = D (ten elements, the class 0
# modulo 5) alone or with one pair or two pairs of the class 1, i = 1; the residues of D modulo 25 follow EVERY partition of ten
# into at most five parts in turn (and modulo 125 a second random partition inside the largest class or random digits); the
# residues modulo 7 (49), 11, 13: a small palette, or the largest class modulo 25 (or 125) in different classes and the rest in one.
import sys, random
import ra10
from ra10 import crt

def partitions(n, k, mx=None):
    if mx is None: mx = n
    if k == 0: return [[]] if n == 0 else []
    out = []
    for a in range(min(n, mx), -1, -1):
        for rest in partitions(n - a, k - 1, a): out.append([a] + rest)
    return out
PARTS = [p for p in partitions(10, 5)]
state = {'k': 0}

def gen_dense(rng, control=False):
    mods = rng.choice([[25, 7], [25, 7], [125, 7], [25, 49], [25, 7, 11], [25, 7, 13], [125, 7, 11]])
    lev = 2 if mods[0] == 25 else 3
    part = PARTS[state['k'] % len(PARTS)]; state['k'] += 1
    ds = list(range(5)); rng.shuffle(ds)
    d2 = []
    for s, d in zip(part, ds): d2 += [d] * s
    big = d2[0]
    d3 = [0] * 10
    if lev == 3:
        u = rng.random()
        if u < 0.4:
            p3 = rng.choice(partitions(part[0], 5)); e3 = list(range(5)); rng.shuffle(e3); seq = []
            for s, d in zip(p3, e3): seq += [d] * s
            for z in range(part[0]): d3[z] = seq[z]
        elif u < 0.7: d3 = [z % 5 for z in range(10)]
        else: d3 = [rng.randrange(5) for _ in range(10)]
    r5 = [5 * a + (25 * b if lev == 3 else 0) for a, b in zip(d2, d3)]
    npair = rng.choice([0, 0, 1, 1, 2, 3])
    # (H10): every class of B modulo 5 other than D has at most four elements: at most two pairs in one class
    # (the first version put up to three pairs into the class 1: its run is kept as ra10d-GENERATOR-BROKE-H10.out)
    cl = [1, 1, 2] if rng.random() < 0.5 else [1, 2, 3]
    for z in range(npair):
        c = cl[z]
        x = c + 5 * rng.randrange(5) + (25 * rng.randrange(5) if lev == 3 else 0)
        y = x if rng.random() < 0.8 else c + 5 * rng.randrange(5)
        r5 += [x, y]
    cnt5 = {}
    for x in r5: cnt5[x % 5] = cnt5.get(x % 5, 0) + 1
    assert cnt5.get(0, 0) == 10 and all(v <= 4 for k, v in cnt5.items() if k != 0) and 4 not in cnt5
    N = len(r5); res = [r5]
    for q in mods[1:]:
        p = 7 if q in (7, 49) else q
        mode = rng.choice(['pal1', 'pal2', 'pal3', 'big', 'big', 'rand']) if p == 7 else rng.choice(['pal1', 'pal1', 'pal2', 'big'])
        if mode.startswith('pal'):
            pal = [rng.randrange(q) for _ in range(int(mode[-1]))]; r = [rng.choice(pal) for _ in range(N)]
        elif mode == 'big':
            fr = list(range(p)); rng.shuffle(fr); r = []; kk = 0
            for t in range(N):
                if t < 10 and d2[t] == big and kk < p - 1: r.append(fr[1 + kk]); kk += 1
                else: r.append(fr[0])
            if rng.random() < 0.15: r[rng.randrange(N)] = rng.randrange(p)
            if q == 49: r = [x + 7 * rng.choice([0, 0, 1]) for x in r]
        else: r = [rng.randrange(q) for _ in range(N)]
        # the two elements of a pair congruent, mostly
        for z in range(10, N, 2):
            if rng.random() < 0.8: r[z + 1] = r[z]
        res.append(r)
    n = 1
    for q in mods: n *= q
    U = [crt([res[z][t] for z in range(len(mods))], mods) for t in range(N)]
    Didx = list(range(10))
    return n, U, Didx, 'dense', 10, 1

if __name__ == '__main__':
    ra10.gen = gen_dense
    ra10.run(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), False)
