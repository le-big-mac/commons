# Second look: the clause of Remark Z18' (3) that no program asserted: for the 3-split (10,4,4),
#   |Z(C)| <= 6960 + 130 + 1368 = 8458 if a union of the class of ten with a class of four is one full group
#   (4,4,2,2,2) at its first live level of 5 (and then |S'(C)| <= 130);  8468 and 140 for (6,2,2,2,2).
# usage: t1044s.py SEED SECONDS
import sys, time, random
import numpy as np
import reflib as L
import refgen as G

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()

def full5(A, n):
    """the sizes of A as one full group at a level of 5 (level 1 or 2), or None"""
    for q in (5, 25):
        if n % q:
            break
        if len(set(x % (q // 5) for x in A)) != 1:
            break
        d = {}
        for x in A:
            d[x % q] = d.get(x % q, 0) + 1
        if len(d) == 5:
            return tuple(sorted(d.values(), reverse=True))
        if len(d) > 1:
            break
    return None

NAMED = (2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468])
cnt = 0
hit = {}
it = 0
while time.time() - t0 < budget:
    it += 1
    if it == 1:
        n, C = NAMED
    elif it % 4 == 0:
        # around the named multiset: one or two atoms moved modulo 5 or 7
        n, C = NAMED
        C = list(C)
        for rep in range(rng.choice([1, 2])):
            a = rng.choice(sorted(set(C)))
            q = rng.choice([5, 7])
            a2 = (a + rng.randrange(1, q) * (n // q) * pow(n // q, -1, q)) % n
            C = [a2 if x == a else x for x in C]
    else:
        depth = rng.choice([4, 4, 5])
        m = rng.choice([35, 35, 5, 175])
        n = 3 ** depth * m
        # 3-parts: the class of ten (five pairs) with 3-split (6,2,2) and its class of six (2,2,2); two classes of four
        t3 = [0 + 0 * 3 + 0 * 9, 0 + 0 * 3 + 1 * 9, 0 + 0 * 3 + 2 * 9, 0 + 1 * 3, 0 + 2 * 3]
        if rng.random() < 0.3:
            t3 = [0, 0, 9, 3, 6]            # another tree of the class of ten
        y3 = [1 + 3 * rng.randrange(3 ** (depth - 1))] * 2 if rng.random() < 0.7 else [1 + 3 * rng.randrange(3 ** (depth - 1)) for _ in range(2)]
        z3 = [2 + 3 * rng.randrange(3 ** (depth - 1))] * 2 if rng.random() < 0.7 else [2 + 3 * rng.randrange(3 ** (depth - 1)) for _ in range(2)]
        three = t3 + y3 + z3                 # nine atoms, each twice
        # residues modulo 5 (or 25): the seven atoms of the class of ten and Y on (2,2,1,1,1) or (3,1,1,1,1) or at random
        r = rng.random()
        if r < 0.5:
            v = [0, 0, 1, 1, 2, 3, 4]
        elif r < 0.7:
            v = [0, 0, 0, 1, 2, 3, 4]
        else:
            v = [rng.randrange(5) for _ in range(7)]
        rng.shuffle(v)
        v = v + [rng.randrange(5), rng.randrange(5)]
        if rng.random() < 0.5:
            v[7], v[8] = v[5], v[6]          # Z on the classes of Y
        q5 = 25 if m % 25 == 0 else 5
        hi = rng.randrange(5)
        res = []
        for k in range(9):
            x = G.crt(three[k], 3 ** depth, v[k] + (5 * hi if q5 == 25 else 0), q5)
            mod = 3 ** depth * q5
            if m % 7 == 0:
                x = G.crt(x, mod, rng.randrange(7), 7)
            res.append(x)
        C = [x for x in res for _ in range(2)]
    pc = L.pieces(C, n)
    cl = pc['cls']
    if tuple(len(c) for c in cl) != (10, 4, 4):
        continue
    cnt += 1
    s = [L.sigma(18, c) for c in cl]
    eq = (s[0] == s[1]) & (s[1] == s[2])
    nS = int((pc['II'] & ~pc['F0'] & ~eq).sum())
    nZ = int(pc['Z'].sum())
    assert nZ <= 8498 and nS <= 170, ("Lemma Z18 / R10 W (2)", n, C, nZ, nS)
    ten = [C[i] for i in cl[0]]
    f = [full5(ten + [C[i] for i in cl[1]], n), full5(ten + [C[i] for i in cl[2]], n)]
    for key, capS, capZ in (((4, 4, 2, 2, 2), 130, 8458), ((6, 2, 2, 2, 2), 140, 8468)):
        if key in f:
            assert nS <= capS and nZ <= capZ, ("REMARK Z18' (3) FAILS", key, n, C, nS, nZ)
            h = hit.setdefault(key, [0, -1, -1])
            h[0] += 1
            h[1] = max(h[1], nS)
            h[2] = max(h[2], nZ)
print("done: %d multisets with 3-split (10,4,4), seed %d; no assertion failed; seconds %.0f" % (cnt, seed, time.time() - t0))
for key in hit:
    print("   a union of fourteen one full group %s at a level of 5: %d multisets, largest |S'| %d, largest |Z(C)| %d" % (key, hit[key][0], hit[key][1], hit[key][2]))
