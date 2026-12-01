# Referee, second look: Lemma H22 (b+) against exact counts.  C = eighteen elements on Z_525 = Z_(3*25*7) that fill
# four classes modulo 5 with (6,6,4,2) elements (the fifth class is missed), with a second level of 5 inside the
# classes of six; its 3-split at level 1.  Y(C), Z(C) from the definitions.  usage: fh.py SEED SECONDS
import sys, time, random
import numpy as np
from rl import *

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
n = 525
M = 18
sig = sums(M)
cap = {(6, 6, 6): 0, (8, 6, 4): 24, (10, 4, 4): 22, (14, 2, 2): 32}
capZ = {(6, 6, 6): 8432, (8, 6, 4): 8424, (10, 4, 4): 8422, (14, 2, 2): 8422}
stat = {}; mx = {}; fails = 0
def cnt(k, v=1): stat[k] = stat.get(k, 0) + v
def big(k, v):
    if k not in mx or v > mx[k]: mx[k] = v

def build():
    row = rng.choice([(6, 6, 6), (8, 6, 4), (8, 6, 4), (10, 4, 4), (10, 4, 4), (14, 2, 2), (14, 2, 2), (12, 4, 2), (10, 6, 2), (8, 8, 2)])
    # numbers of elements of the three 3-classes in the classes c, c', d, t of 5 (sizes 6, 6, 4, 2)
    mode = rng.choice(["h", "h", "h", "rand"])
    while True:
        if mode == "h" and row in cap and row != (6, 6, 6):
            inc = [[4, 4], [1, 1], [1, 1]]          # the structure of step (2): K has 4 + 4, the others 1 + 1
            if row == (14, 2, 2) and rng.random() < 0.5:
                inc = [[5, 5], [1, 1], [0, 0]]      # kind h on C_14 u Q: five and five there, Q' has one and one
        else:
            inc = [[0, 0], [0, 0], [0, 0]]
            for col in range(2):
                for _ in range(6): inc[rng.randrange(3)][col] += 1
        rest = [row[k] - inc[k][0] - inc[k][1] for k in range(3)]
        if min(rest) < 0:
            mode = "rand"; continue
        # the rest over d (4) and t (2)
        slots = [2] * 4 + [3] * 2
        rng.shuffle(slots) if rng.random() < 0.6 else None
        dist = []; pos = 0; ok = True
        for k in range(3):
            dist.append(slots[pos:pos + rest[k]]); pos += rest[k]
        if pos == 6: break
    els = []   # (3-class, class of 5, y)
    for col in range(2):
        ys_mode = rng.choice(["h", "h", "rand", "one"])
        # y of the elements of this class of six, by 3-class
        num = [inc[k][col] for k in range(3)]
        if ys_mode == "h":
            big_k = max(range(3), key=lambda k: num[k])
            free = list(range(5)); rng.shuffle(free)
            ys = {}
            taken = [free.pop() for _ in range(min(num[big_k], 5))]
            ys[big_k] = taken + [rng.randrange(5) for _ in range(num[big_k] - len(taken))]
            last = free.pop() if free else rng.randrange(5)
            for k in range(3):
                if k != big_k: ys[k] = [last] * num[k] if rng.random() < 0.85 else [rng.randrange(5) for _ in range(num[k])]
        elif ys_mode == "one":
            y0 = rng.randrange(5); ys = {k: [y0] * num[k] for k in range(3)}
        else:
            ys = {k: [rng.randrange(5) for _ in range(num[k])] for k in range(3)}
        for k in range(3):
            for y in ys[k]: els.append((k, col, y))
    yd = rng.randrange(5); yt = rng.randrange(5)
    same = rng.random() < 0.8
    for k in range(3):
        for cl in dist[k]:
            y = (yd if cl == 2 else yt) if same else rng.randrange(5)
            els.append((k, cl, y))
    m7 = rng.choice(["zero", "zero", "byclass", "rand"])
    r7c = [rng.randrange(7) for _ in range(5)]
    C = []; cls3 = []
    for k, cl, y in els:
        x7 = 0 if m7 == "zero" else (r7c[cl] if m7 == "byclass" else rng.randrange(7))
        C.append(crt([k, cl + 5 * y, x7], [3, 25, 7])); cls3.append(k)
    return row, C, cls3

nms = 0
es = [e for e in divisors(175)]
while time.time() - t0 < secs:
    row, C, cls3 = build()
    assert len(C) == 18 and sorted(sum(1 for b in C if b % 5 == t) for t in range(5)) == [0, 2, 4, 6, 6]
    nms += 1
    rr = tuple(sorted((cls3.count(k) for k in range(3)), reverse=True))
    assert rr == row
    bad = bad_all(C, n)
    ks = [subsum(M, [j for j in range(M) if cls3[j] == k]) for k in range(3)]
    noteq = ~((ks[0] == ks[1]) & (ks[1] == ks[2]))
    Z = np.zeros(1 << M, dtype=bool)
    for e in es:
        z = bad[3 * e].copy()
        for g in divisors(e): z &= ~bad[g]
        Z |= z
    Y = Z & noteq
    ny = int(Y.sum()); nz = int(Z.sum())
    cnt("multisets"); cnt("multisets in the row %s" % (row,))
    big("|Y(C)| in the row %s" % (row,), ny)
    big("|Z(C)| in the row %s" % (row,), nz)
    if ny: cnt("multisets with Y not empty in the row %s" % (row,))
    if row in cap:
        cnt("asserted |Y(C)| <= %d in the row %s" % (cap[row], row))
        if ny > cap[row]:
            fails += 1; print("FAIL Y", row, ny, C, flush=True)
        if ny == cap[row] and ny > 0: cnt("the cap of the row %s MET" % (row,))
        if nz > capZ[row]:
            fails += 1; print("FAIL Z", row, nz, C, flush=True)
    cnt("asserted |Z(C)| <= 8432")
    if nz > 8432:
        fails += 1; print("FAIL Z 8432", row, nz, C, flush=True)
print("SUMMARY seed", seed, "seconds", int(time.time() - t0), "multisets", nms, "failures", fails)
for k in sorted(stat): print("STAT", k, stat[k])
for k in sorted(mx): print("MAX", k, mx[k])
