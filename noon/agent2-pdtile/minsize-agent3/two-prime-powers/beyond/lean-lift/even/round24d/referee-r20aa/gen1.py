# Referee r20aa: multisets of twenty-four elements with first split (20,2,2), built by residues (my own builder).
import random, sys
from math import gcd

def crt(res, mods):
    x, M = 0, 1
    for r, m in zip(res, mods):
        # solve x = r mod m with current x mod M
        inv = pow(M, -1, m)
        x = x + M * (((r - x) * inv) % m)
        M *= m
    return x % M

def deal(sizes, p, rng, k=24):
    cl = []
    resid = list(range(p)); rng.shuffle(resid)
    for s, r in zip(sizes, resid):
        cl += [r] * s
    while len(cl) < k:
        cl.append(rng.randrange(p))
    cl = cl[:k]
    rng.shuffle(cl)
    return cl

L5 = [(6,6,4,4,4), (6,6,4,4,4), (6,6,4,4,4), (8,4,4,4,4), (6,6,6,4,2), (7,6,4,4,3), (6,6,5,4,3), (10,4,4,4,2), (12,12,0,0,0), (24,0,0,0,0)]
L7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (4,4,4,4,3,3,2), (8,8,8,0,0,0,0), (24,), (12,12)]
L11 = [(4,2,2,2,2,2,2,2,2,2,2), (3,3,2,2,2,2,2,2,2,2,2), (24,), (12,12), (8,8,8)]
L13 = [(24,), (12,12), (2,)*12, (8,8,8)]
L17 = [(24,), (8,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1), (12,12)]
LISTS = {5: L5, 7: L7, 11: L11, 13: L13, 17: L17}

def build(n3, j0, pps, rng, cross_prob=0.75, equal_pairs=False):
    # n = 3^n3 * prod(pps); pps a list of (p, k)
    mods = [3 ** n3] + [p ** k for p, k in pps]
    n = 1
    for m in mods: n *= m
    # residues modulo 3^n3: all in one class modulo 3^(j0-1); C in class 0, P in 1, P' in 2 at level j0
    base = 3 ** (j0 - 1)
    r3 = []
    hi = 3 ** n3 // (3 ** j0)
    pool = [rng.randrange(hi) for _ in range(rng.choice([1, 2, 3, 4]))]
    for k in range(24):
        c = 0 if k < 20 else (1 if k < 22 else 2)
        r3.append((base * c + 3 ** j0 * rng.choice(pool)) % 3 ** n3)
    cols = [r3]
    for p, k in pps:
        cl = deal(rng.choice(LISTS[p]), p, rng)
        if k > 1:
            pool2 = [rng.randrange(p ** (k - 1)) for _ in range(rng.choice([1, 2, 5]))]
            cl = [c + p * rng.choice(pool2) for c in cl]
        if equal_pairs:
            cl[21] = cl[20]
        # P' against P: equal residues, crossed, or free
        u = rng.random()
        if u < cross_prob / 2:
            cl[22], cl[23] = cl[20], cl[21]
        elif u < cross_prob:
            cl[22], cl[23] = cl[21], cl[20]
        if equal_pairs:
            cl[23] = cl[22]
        cols.append(cl)
    B = [crt([col[k] for col in cols], mods) for k in range(24)]
    return n, B

def main():
    rng = random.Random(int(sys.argv[1]))
    count = int(sys.argv[2])
    specs = [ (1,1,[(5,1),(7,1)]), (2,1,[(5,1),(7,1)]), (2,2,[(5,1),(7,1)]), (1,1,[(5,1),(7,1),(11,1)]),
              (2,1,[(5,1),(7,1),(11,1)]), (1,1,[(5,1),(7,1),(17,1)]), (1,1,[(5,2),(7,1)]), (1,1,[(5,1),(7,1),(11,1),(13,1)]),
              (1,1,[(5,1),(7,2)]), (2,1,[(5,2),(7,1)]), (1,1,[(5,1),(11,1)]), (1,1,[(7,1),(11,1)]) ]
    for t in range(count):
        n3, j0, pps = specs[t % len(specs)]
        eq = (t % 5 == 4)
        n, B = build(n3, j0, pps, rng, equal_pairs=eq)
        print('G%d seed %s spec %s j0=%d%s | %d | %s' % (t, sys.argv[1], '.'.join('%d^%d' % pk for pk in pps), j0, ' equal pairs' if eq else '', n, ' '.join(map(str, B))))
main()
