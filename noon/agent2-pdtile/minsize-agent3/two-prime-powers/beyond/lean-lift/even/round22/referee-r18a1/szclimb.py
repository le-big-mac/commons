# Referee's search: climb on |Z(D)| (from its definition) with the 3-split held, from given starts.
# usage: szclimb.py SEED SECONDS WHICH     (WHICH: 18 or 14)
import sys, time, random
import numpy as np
import reflib as L
import refgen as G

seed, budget, which = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
t0 = time.time()

def zcount(D, n):
    pc = L.pieces(D, n)
    return int(pc['Z'].sum()), tuple(len(c) for c in pc['cls'])

def move(D, n, rng):
    D = list(D)
    atoms = sorted(set(D))
    fac = L.factor(n)
    a = rng.choice(atoms)
    p = rng.choice(list(fac.keys()))
    q = p ** fac[p]
    unit = (n // q) * pow(n // q, -1, q)     # 1 modulo q, 0 modulo n/q
    r = rng.random()
    if p == 3:
        lev = rng.randrange(fac[p])
        a2 = (a + rng.randrange(1, 3) * 3 ** lev * unit) % n
    elif r < 0.5:
        a2 = (a + rng.randrange(1, q) * unit) % n
    else:
        b = rng.choice(atoms)
        a2 = (a + ((b - a) % q) * unit) % n
    k = 2 if rng.random() < 0.85 else 1
    done = 0
    for i in range(len(D)):
        if D[i] == a and done < k:
            D[i] = a2
            done += 1
    return D

if which == '18':
    BOUND = {(6, 6, 6): 8528, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}
    REC = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    B = sorted(REC + REC)
    j0, cl = L.split3(B)
    recC = [B[i] % 8505 for i in cl[0]]
    STARTS = [
        (2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
        (2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
        (4725, [235, 235, 955, 955, 1595, 1595, 1675, 1675, 1701, 1701, 2703, 2703, 3354, 3354, 3402, 3402, 3890, 3890]),
        (2835, [648, 648, 489, 489, 2112, 2112, 1297, 1297, 820, 820, 424, 424, 1298, 1298, 596, 596, 380, 380]),
        (8505, recC),
    ]
    default = 8412
elif which == '18o':
    # outside the four special 3-splits: starts are the largest met by my random and named families
    BOUND = {(6, 6, 6): 8528, (14, 2, 2): 8462, (10, 4, 4): 8498, (8, 6, 4): 8482}
    STARTS = [
        (2835, [244, 244, 252, 252, 651, 651, 2755, 2755, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
        (2835, [655, 655, 670, 670, 175, 175, 355, 355, 760, 760, 1450, 1450, 1865, 1865, 1325, 1325, 1785, 1785]),
        (1215, [858, 858, 261, 261, 498, 498, 249, 249, 3, 3, 2, 2, 542, 542, 758, 758, 973, 973]),
        (2835, [1956, 1956, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 443, 443, 2184, 2184, 2468, 2468]),
        (31185, [14241, 14241, 5907, 5907, 2730, 2730, 27840, 27840, 9942, 9942, 17583, 17583, 30786, 30786, 23928, 23928, 16038, 16038]),
    ]
    default = 8412
else:
    BOUND = {(10, 2, 2): 580}
    default = 570
    STARTS = []
    for k in range(6):
        gm = [[2, 2, 2, 2, 2], [2], [2]]
        m = [35, 35, 5, 55, 175, 35][k]
        STARTS.append((81 * m, G.build(gm, 4, m, rng, j0=1, pskip=0.1)))

per = budget / len(STARTS)
tot = 0
for (n, D0) in STARTS:
    z0, split0 = zcount(D0, n)
    cur, D = z0, list(D0)
    best, bestD = z0, list(D0)
    t1 = time.time()
    ev = 0
    while time.time() - t1 < per:
        D2 = move(D, n, rng)
        z2, s2 = zcount(D2, n)
        ev += 1
        bd = BOUND.get(s2, default)
        if z2 > bd:
            print("STATEMENT FAILS: Z_%d %s 3-split %s |Z| = %d > %d" % (n, D2, s2, z2, bd), flush=True)
        if which.startswith('18') and s2 not in BOUND and z2 > 8300:
            print("  high outside the special 3-splits: Z_%d %s 3-split %s |Z| = %d" % (n, D2, s2, z2), flush=True)
        if s2 != split0:
            continue
        if z2 >= cur or (z2 >= cur - 24 and rng.random() < 0.03):
            cur, D = z2, D2
            if z2 > best:
                best, bestD = z2, list(D2)
    tot += ev
    print("start Z_%d 3-split %s |Z| = %d; after %d moves the largest |Z| = %d (bound %d) at %s" % (
        n, split0, z0, ev, best, BOUND.get(split0, default), sorted(bestD)), flush=True)
print("done: %d multisets counted, seed %d, seconds %.0f" % (tot, seed, time.time() - t0))
