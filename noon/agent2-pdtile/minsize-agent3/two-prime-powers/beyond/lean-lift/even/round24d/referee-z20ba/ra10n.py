# ra10n.py -- referee z20ba: Statement 4's consequence "at most nine elements of D in U: every signing of N'(U) is of the kind E",
# with the checks of ra10.py, on sub-multisets U of 14 or 16 elements with six to nine elements of D (i = 1) whose residues
# modulo 7 are laid as a full group of even sizes ((2^7) or (4,2^6)), so that N'(U) is mostly not empty.
import sys, random
import ra10
from ra10 import crt
from ra10d import partitions

def gen_nine(rng, control=False):
    mods = rng.choice([[25, 7], [25, 7], [25, 7, 11], [125, 7], [25, 49], [25, 7, 13]])
    lev = 2 if mods[0] == 25 else 3
    nD = rng.choice([6, 7, 8, 9, 9])
    part = rng.choice([p for p in partitions(nD, 5) if rng.random() < 0.3 or p[4] > 0] or partitions(nD, 5))
    ds = list(range(5)); rng.shuffle(ds); d2 = []
    for s, d in zip(part, ds): d2 += [d] * s
    d3 = [rng.choice([0, 0, 1, 2, 3, 4]) for _ in range(nD)]
    r5 = [5 * a + (25 * b if lev == 3 else 0) for a, b in zip(d2, d3)]
    tot = rng.choice([14, 16])
    rest = tot - nD
    opts = [s for s in ([4, 4, 2], [4, 4, 1], [4, 3, 2], [4, 4], [4, 3], [4, 2], [2, 2, 2], [4, 1], [3, 2], [4, 2, 2], [3, 3, 2], [4, 4, 0]) if sum(s) == rest]
    if not opts: return None
    sz = rng.choice(opts); cls = [1, 2, 3]; rng.shuffle(cls)
    for s, c in zip(sz, cls):
        hi = rng.randrange(5)
        for _ in range(s):
            r5.append(c + 5 * (hi if rng.random() < 0.85 else rng.randrange(5)) + (25 * rng.choice([0, 0, 1]) if lev == 3 else 0))
    N = len(r5); res = [r5]
    for q in mods[1:]:
        p = 7 if q in (7, 49) else q
        if p == 7:
            s7 = [2] * 7 if N == 14 else rng.choice([[4, 2, 2, 2, 2, 2, 2], [2, 2, 2, 2, 2, 2, 2, 2][:7] + [0]])[:7]
            r = []
            for c7, s in enumerate(s7): r += [c7] * s
            while len(r) < N: r.append(rng.randrange(7))
            r = r[:N]; rng.shuffle(r)
            if rng.random() < 0.15: r[rng.randrange(N)] = rng.randrange(7)
            if q == 49: r = [x + 7 * rng.choice([0, 0, 0, 1]) for x in r]
        else:
            pal = [rng.randrange(q) for _ in range(rng.choice([1, 1, 2]))]; r = [rng.choice(pal) for _ in range(N)]
        res.append(r)
    n = 1
    for q in mods: n *= q
    U = [crt([res[z][t] for z in range(len(mods))], mods) for t in range(N)]
    return n, U, list(range(nD)), 'nine', nD, 1

if __name__ == '__main__':
    ra10.gen = gen_nine
    ra10.run(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), False)
