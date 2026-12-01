# Second look: Remark H22' (1), (2), (3) of the revised text against exact counts, classes of eighteen (pairs):
#   classes (6,4,4,4) modulo 5 (case alpha): |Z(C)| <= 8432, 8302, 8330, 8304 for (6,6,6), (14,2,2), (10,4,4), (8,6,4),
#       8412 otherwise; S'(C) empty for (6,6,6);
#   classes (4,4,4,4,2) modulo 5 (cases beta, beta') and 3-split (6,6,6): |S'(C)| <= 8, |Z(C)| <= 8440.
# usage: t2nd.py SEED SECONDS
import sys, time, random
import numpy as np
import reflib as L
import refgen as G

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
ALPHA = {(6, 6, 6): 8432, (14, 2, 2): 8302, (10, 4, 4): 8330, (8, 6, 4): 8304}

def sizes(els, q):
    d = {}
    for x in els:
        d[x % q] = d.get(x % q, 0) + 1
    return sorted(d.values(), reverse=True)

def three_parts(split, depth, rng):
    """nine atoms (pairs): residues modulo 3^depth with the 3-split at level 1"""
    r = rng.random()
    if split == (14, 2, 2) and r < 0.6:
        # (14,2,2) over (10,2,2) over (6,2,2) over (2,2,2)
        t = [0, 27, 54, 9, 18, 3, 6]
        return t + [1 + 3 * rng.randrange(3 ** (depth - 1))] + [2 + 3 * rng.randrange(3 ** (depth - 1))]
    if split == (10, 4, 4) and r < 0.6:
        t = [0, 9, 18, 3, 6]
        y = 1 + 3 * rng.randrange(3 ** (depth - 1)); z = 2 + 3 * rng.randrange(3 ** (depth - 1))
        return t + [y, y] + [z, z]
    if split == (6, 6, 6) and r < 0.7:
        # three classes of six that part into pairs at three different levels
        lv = rng.sample([1, 2, 3], 3) if depth >= 4 else [1, 1, 1]
        out = []
        for g in range(3):
            for k in range(3):
                out.append(g + k * 3 ** lv[g])
        return out
    gm = [[2] * (s // 2) for s in split]
    B = G.build(gm, depth, 1, rng, j0=1, pskip=rng.choice([0.1, 0.3]))
    return B[0::2]

cnt = {'alpha': {}, 'beta': {}}
mx = {}
while time.time() - t0 < budget:
    depth = rng.choice([4, 5])
    n = 3 ** depth * 35
    kind = rng.choice(['alpha', 'alpha', 'beta'])
    if kind == 'alpha':
        split = rng.choice([(14, 2, 2), (14, 2, 2), (10, 4, 4), (8, 6, 4), (6, 6, 6), (10, 6, 2), (12, 4, 2)])
        v5 = [0, 0, 0, 1, 1, 2, 2, 3, 3]
    else:
        split = (6, 6, 6)
        v5 = [0, 0, 1, 1, 2, 2, 3, 3, 4]
    rng.shuffle(v5)
    perm = rng.sample(range(5), 5)
    t3 = three_parts(split, depth, rng)
    assert len(t3) == 9
    style7 = rng.choice(['rand', 'few', 'one', 'seven'])
    C = []
    for k in range(9):
        x = G.crt(t3[k] % 3 ** depth, 3 ** depth, perm[v5[k]], 5)
        r7 = {'rand': rng.randrange(7), 'few': rng.randrange(3), 'one': 0, 'seven': k % 7}[style7]
        x = G.crt(x, 3 ** depth * 5, r7, 7)
        C += [x, x]
    pc = L.pieces(C, n)
    cl = pc['cls']
    sp = tuple(len(c) for c in cl)
    s5 = sizes(C, 5)
    nZ = int(pc['Z'].sum())
    nS = 0
    if len(sp) == 3:
        s = [L.sigma(18, c) for c in cl]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        nS = int((pc['II'] & ~pc['F0'] & ~eq).sum())
    if s5 == [6, 4, 4, 4]:
        cap = ALPHA.get(sp, 8412)
        assert nZ <= cap, ("LEMMA H22 (a) / REMARK H22' (1) FAILS", n, C, sp, nZ, cap)
        if sp in ((6, 6, 6), (8, 6, 4)):
            assert nS == 0, ("S'(C) not empty in case alpha", n, C, sp, nS)
        if sp == (10, 4, 4):
            assert nS <= 2
        d = cnt['alpha'].setdefault(sp, [0, -1])
        d[0] += 1
        d[1] = max(d[1], nZ)
    elif s5 == [4, 4, 4, 4, 2] and sp == (6, 6, 6):
        assert nS <= 8 and nZ <= 8440, ("REMARK H22' (3) FAILS", n, C, nS, nZ)
        d = cnt['beta'].setdefault(sp, [0, -1, -1])
        d[0] += 1
        d[1] = max(d[1], nZ)
        d[2] = max(d[2], nS)
print("done: seed %d; no assertion failed; seconds %.0f" % (seed, time.time() - t0))
for sp, d in sorted(cnt['alpha'].items()):
    print("   classes (6,4,4,4) modulo 5, 3-split %s: %d multisets, largest |Z(C)| %d (cap %d)" % (sp, d[0], d[1], ALPHA.get(sp, 8412)))
for sp, d in sorted(cnt['beta'].items()):
    print("   classes (4,4,4,4,2) modulo 5, 3-split %s: %d multisets, largest |Z(C)| %d (cap 8440), largest |S'(C)| %d (cap 8)" % (sp, d[0], d[1], d[2]))
