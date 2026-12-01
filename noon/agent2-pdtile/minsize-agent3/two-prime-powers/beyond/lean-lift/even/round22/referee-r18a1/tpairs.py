# T18's three lemmas behind the second numbers of its table (the text's 8412 rests on them), against exact counts:
#   P106: C (ten), K (six): pairs of bad signings, both bad at one common divisor, not both of sum 0: at most 976
#   P88:  C, K (eight each): at most 816
#   L153 (a): C (fifteen), T (three): pairs both bad at one common divisor (III \ F_0 of (15,3)): at most 8316
# usage: tpairs.py SEED SECONDS
import sys, time, random
import numpy as np
import reflib as L
import refgen as G

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
CAP = {(10, 6): 976, (8, 8): 816, (15, 3): 8316}
mx = {k: (-1, None) for k in CAP}
cnt = {k: 0 for k in CAP}

def pairs(C, K, n, row153=False):
    tc = L.bad_table(C, n)
    tk = L.bad_table(K, n)
    M = np.zeros((1 << len(C), 1 << len(K)), dtype=bool)
    for d in tc:
        if row153 and d % 9:
            continue        # III of the eighteen elements (split level 1): divisors with 9 | d
        a = np.flatnonzero(tc[d]); b = np.flatnonzero(tk[d])
        if len(a) and len(b):
            M[np.ix_(a, b)] = True
    if row153:
        tot = L.sigma(len(C), range(len(C)))[:, None] + L.sigma(len(K), range(len(K)))[None, :]
        return int((M & (tot != 0)).sum())
    both0 = np.outer(tc[1], tk[1])
    return int((M & ~both0).sum())

def embed(Cp, depth, m, dig):
    out = []
    for c in Cp:
        r3 = dig + 3 * (c % 3 ** depth)
        out.append(G.crt(r3, 3 ** (depth + 1), c % m, m) if m > 1 else r3)
    return out

def one(size, depth, m, rng, shape):
    if shape == 'pairs' and size % 2 == 0:
        gm = [2] * (size // 2)
    elif shape == 'pairs':
        gm = [2] * (size // 2) + [1]
    else:
        gm = G.mults(size, rng, 0.3)
    # a 3-split of the class chosen at random among two or three groups of atoms
    k = rng.choice([1, 2, 3, 3, 3]) if len(gm) >= 3 else rng.choice([1, 2])
    rng.shuffle(gm)
    cuts = sorted(rng.sample(range(1, len(gm)), k - 1)) if k > 1 else []
    groups = [gm[i:j] for i, j in zip([0] + cuts, cuts + [len(gm)])]
    return G.build(groups, depth, m, rng, j0=rng.choice([1, 1, 2]) if depth >= 3 else 1, pskip=rng.choice([0.1, 0.3]),
                   shapes=(['d'] * len(groups) if rng.random() < 0.4 else None))

while time.time() - t0 < budget:
    key = rng.choice([(10, 6), (10, 6), (8, 8), (15, 3)])
    depth, m = rng.choice([(3, 1), (4, 1), (4, 1), (3, 5), (4, 5), (3, 35), (3, 7), (4, 35)])
    n = 3 ** depth * m
    shape = rng.choice(['pairs', 'pairs', 'mix'])
    C = one(key[0], depth, m, rng, shape)
    K = one(key[1], depth, m, rng, shape)
    if key == (15, 3) and rng.random() < 0.7:
        # three elements that are bad at some 3^j e: y, y + n'/3, y + 2n'/3
        j = rng.randrange(1, depth + 1)
        y = rng.randrange(n)
        K = [(y + t * (3 ** (j - 1)) * (n // 3 ** depth) * pow(n // 3 ** depth, -1, 3 ** depth)) % n for t in range(3)]
    if key == (15, 3):
        # the two classes of eighteen elements with 3-split (15,3) at level 1, on Z_(3n)
        C = embed(C, depth, m, 0); K = embed(K, depth, m, 1); n = 3 * n
        v = pairs(C, K, n, row153=True)
    else:
        v = pairs(C, K, n)
    assert v <= CAP[key], ("LEMMA FAILS", key, n, C, K, v)
    cnt[key] += 1
    if v > mx[key][0]:
        mx[key] = (v, (n, C, K))
print("done: seed %d; no assertion failed; seconds %.0f" % (seed, time.time() - t0))
for k in CAP:
    print("  %s: %d pairs of classes, largest count %d (cap %d) at %s" % (k, cnt[k], mx[k][0], CAP[k], mx[k][1]))
