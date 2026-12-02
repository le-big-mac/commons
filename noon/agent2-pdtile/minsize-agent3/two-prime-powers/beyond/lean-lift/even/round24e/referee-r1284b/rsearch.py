# rsearch.py seed seconds -- a walk over the residues modulo 7 of the 24 single elements of the multiset of Remark L (2),
# everything else held (the residues modulo 3^5 * 25 * 11).  The walk counts at level 1 only: the bad signings on Z_105
# (the residues modulo 3, 5 and 7), exactly; the sets bad at 1, 3, 5, 15 do not move and are formed once.
# Every multiset that the walk ends at is then counted whole on Z_467775 by rcount.pieces.
import sys, time, random
import numpy as np
import rcount

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
P = [145827, 334125, 254475, 275079, 302052, 122478, 324406, 241786, 320041, 64171, 204851, 362801]
N = 467775
j0, cls = rcount.split3(N, [p for p in P for _ in (0, 1)])
assert [len(c) for c in cls] == [12, 8, 4]
full = cls[0] + cls[1] + cls[2]                 # 24 elements, X then Y then Z
r15 = [b % 15 for b in full]
r7 = [b % 7 for b in full]


def el105(i, r7i):
    return next(x for x in range(r15[i], 105, 15) if x % 7 == r7i)


def groups_idx(B, d):
    U = rcount.rootmatrix(B, d)
    out = []
    for I1, I2 in rcount.matches(U, 12):
        out.append((I1[:, None] + (I2[None, :] << 12)).ravel())
    return np.concatenate(out) if out else np.zeros(0, dtype=np.int64)


B0 = [el105(i, r7[i]) for i in range(24)]
A0 = np.zeros(1 << 24, dtype=bool)
for d in (1, 3, 5, 15):
    A0[groups_idx(B0, d)] = True
c0 = int(A0.sum())
tmp = np.zeros(1 << 24, dtype=bool)
nev = 0


def value(r7v):
    global nev
    nev += 1
    B = [el105(i, r7v[i]) for i in range(24)]
    parts = []
    for d in (7, 21, 35, 105):
        idx = groups_idx(B, d)
        parts.append(idx[~A0[idx]])
    allidx = np.concatenate(parts)
    c = int(np.unique(allidx).size)
    return c0 + c


def whole(r7v):
    B = []
    for i in range(24):
        b = full[i]
        m = N // 7
        B.append(next(x for x in range(b % m, N, m) if x % 7 == r7v[i]))
    return B, rcount.pieces(N, B)


v0 = value(r7)
print("start: the multiset of Remark L (2); on Z_105 %d bad signings (%d at 1, 3, 5, 15)" % (v0, c0), flush=True)
cur = list(r7); vcur = v0
best = (v0, list(r7))
ends = []
while time.time() - t0 < secs:
    cand = list(cur)
    mv = rng.random()
    if mv < 0.7:
        i, j = rng.sample(range(24), 2)
        if cand[i] == cand[j]:
            continue
        cand[i], cand[j] = cand[j], cand[i]
    elif mv < 0.9:
        # move a pair of elements together (two elements with the same residues modulo 15 and modulo 7 now)
        i, j = rng.sample(range(24), 2)
        k = rng.randrange(24)
        cand[i], cand[j], cand[k] = cand[j], cand[k], cand[i]
    else:
        i = rng.randrange(24)
        cand[i] = rng.randrange(7)
    v = value(cand)
    if v >= vcur or rng.random() < 0.02:
        if v > best[0]:
            best = (v, list(cand))
            print("   level 1: %d (+%d) after %d counts, %d s; residues modulo 7: %s" % (v, v - v0, nev, time.time() - t0, cand), flush=True)
        cur, vcur = cand, v
print("walk: %d exact counts on Z_105; largest %d (start %d)" % (nev, best[0], v0))
B, R = whole(best[1])
print("the end of the walk, whole: " + rcount.line(R))
print("   multiset on Z_%d: %s" % (N, sorted(B)))
print("   first bad at: " + ", ".join("%d: %d" % (d, c) for d, c in sorted(R['first'].items())))
print("%d s" % (time.time() - t0))
