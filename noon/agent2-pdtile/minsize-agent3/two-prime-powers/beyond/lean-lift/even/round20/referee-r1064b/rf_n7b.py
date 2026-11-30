# Referee: fourteen elements with N_5 empty and many signings in N' (structures of 7 with single elements):
# W+(A) for EVERY choice of the four elements of Z, against 602 (Lemma B (2)) and 462 (road N); |N'(A)| against 30 and 22.
import sys, time, random, itertools
import numpy as np
from math import comb
import rfcount as rc, rfan
secs = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); t0 = time.time()
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        inv = pow(M, -1, m); x = x + M * (((r - x) * inv) % m); M *= m
    return x % M
ZS = list(itertools.combinations(range(14), 4))
ZMASK = np.array([sum(1 << k for k in z) for z in ZS])
def score(A, m):
    NA, bsA, sA = rc.nprime(A, m)
    tA = np.nonzero(NA)[0]
    i1 = rfan.live5(A, rfan.pow5(m))
    n5 = 0 if i1 is None else int((bsA[5 ** i1] & (sA != 0)).sum())
    if len(tA) == 0: return 0, 0, n5, None
    # tau for every Z: -(sum of signs on Z) = -(4 - 2*popcount(t & zmask))
    best = (0, None)
    for z, zm in zip(ZS, ZMASK):
        pc = np.array([bin(int(t) & int(zm)).count("1") for t in tA])
        tau = -(4 - 2 * pc)
        wp = int(sum(comb(6, (6 + int(x)) // 2) + 1 for x in tau))
        if wp > best[0]: best = (wp, z)
    return best[0], len(tA), n5, best[1]
structs = [(8, 1, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (4, 4, 2, 1, 1, 1, 1), (4, 3, 3, 1, 1, 1, 1), (7, 2, 1, 1, 1, 1, 1), (6, 2, 2, 1, 1, 1, 1), (3, 3, 3, 2, 1, 1, 1), (5, 2, 2, 2, 1, 1, 1)]
rec = {"Wp, N_5 empty": (0,), "N', N_5 empty": (0,), "Wp, any": (0,), "N', any": (0,)}
count = 0; fails = []
T14 = [1, 75, 78, 105, 135, 150, 170, 230, 232, 275, 305, 309, 310, 345]
def upd(A, m, sc):
    global count
    count += 1
    wp, nn, n5, z = sc
    if wp > 602: fails.append(("W+ > 602", A, m, sc))
    if nn > 34: fails.append(("|N'| > 34", A, m, sc))
    if n5 == 0 and nn > 30: fails.append(("N_5 empty, |N'| > 30", A, m, sc))
    if n5 == 0 and nn > 22: fails.append(("REMARK N14': N_5 empty, |N'| > 22", A, m, sc))
    if n5 == 0 and wp > 462: fails.append(("road N: N_5 empty, W+ > 462", A, m, sc))
    if wp > 536: fails.append(("road N: W+ > 536", A, m, sc))
    for key, v, ok in (("Wp, N_5 empty", wp, n5 == 0), ("N', N_5 empty", nn, n5 == 0), ("Wp, any", wp, True), ("N', any", nn, True)):
        if ok and v > rec[key][0]: rec[key] = (v, m, list(A), sc)
sc = score(T14, 385); upd(T14, 385, sc); print("T14's multiset on Z_385: W+ (best Z), |N'|, |N_5|, Z:", sc, flush=True)
while time.time() - t0 < secs:
    if rng.random() < 0.3:
        m = rng.choice([385, 385, 5005])
        A = [a if m == 385 else crt([(a, 385), (rng.randrange(2), 13)]) for a in T14]
        for _ in range(rng.randint(1, 2)): A[rng.randrange(14)] = rng.randrange(m)
    else:
        m = rng.choice([35, 385, 385, 1925, 5005])
        s7 = rng.choice(structs); cls = list(range(7)); rng.shuffle(cls)
        c0 = rng.randrange(5); A = []
        z11 = rng.random() < 0.5
        for size, c7 in zip(s7, cls):
            for k in range(size):
                if size == 1: r5 = c0 if rng.random() < 0.9 else rng.randrange(5)
                else: r5 = rng.choice([rng.randrange(5), (c0 + 1 + k) % 5, (c0 + 1 + k % 4) % 5])
                parts = [(c7, 7)]
                if m % 25 == 0: parts.append((r5 + 5 * rng.randrange(2), 25))
                else: parts.append((r5, 5))
                if m % 11 == 0: parts.append((0 if z11 else rng.randrange(3), 11))
                if m % 13 == 0: parts.append((rng.randrange(2), 13))
                A.append(crt(parts))
    cur = score(A, m); upd(A, m, cur)
    for step in range(25):
        if time.time() - t0 > secs: break
        A2 = list(A); i = rng.randrange(14); p = rng.choice([5, 7, 11]) if m % 11 == 0 else rng.choice([5, 7])
        A2[i] = (A2[i] + (m // p) * rng.randrange(1, p)) % m
        sc = score(A2, m); upd(A2, m, sc)
        if (sc[1], sc[0]) >= (cur[1], cur[0]): A, cur = A2, sc
print("multisets of fourteen elements counted:", count, "seconds %.0f" % (time.time() - t0))
for k, v in rec.items(): print(" largest", k, ":", v)
print("FAILS:", len(fails))
for f in fails[:20]: print("  FAIL", f)
