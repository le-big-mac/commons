# Second look at the (8,8,4) text: Statement Z15 and Remark Z15' on Z_15.
# Part A: multisets of the row on Z_15, S' from the DEFINITION (bad at 3 or at 15 by the exact zero test f8_t.bad_at,
#         sum not 0, three class sums not all equal) against the DESCRIPTION of Statement Z15 formed signing by signing
#         from the class sums; and against the product formula; N' and the union as well.
# Part B: the census by the formula over all multisets of five cells (x_t, y_t, z_t) with sums 8, 8, 4.
# usage: g8_z15.py seed seconds_for_part_A
import sys, time, random, itertools
import numpy as np
from math import comb
from f8_t import bad_at, signs
seed = int(sys.argv[1]); secs = float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
S10 = signs(10)
PAIRS = [(2, 0), (0, 2), (2, 2)]

def binom(r, s):
    return comb(r, (r + s) // 2) if (r + s) % 2 == 0 and abs(s) <= r else 0
def g(cell, d1, d2, s):
    x, y, z = cell
    return binom(x, s) * binom(y, s + d1) * binom(z, s + d2)
def formula(cells):
    """|S'|, |N'|, |S' and N'| on Z_15 by Statement Z15 and (F1)"""
    S = 0; SN = 0
    for d1, d2 in PAIRS:
        p = 1
        for c in cells: p *= sum(g(c, d1, d2, s) for s in range(-c[0], c[0] + 1, 2))
        S += 2 * p
        for s in range(-8, 9):
            q = 1
            for c in cells:
                q *= g(c, d1, d2, s)
                if q == 0: break
            SN += 2 * q
    N = 0
    for q in range(-20, 21):
        if q == 0: continue
        p = 1
        for c in cells:
            p *= binom(sum(c), q)
            if p == 0: break
        N += p
    return S, N, SN

def exact(cells):
    """from the definition; elements: X = 0 mod 3, Y = 1 mod 3, Z = 2 mod 3; class t mod 5"""
    el = []; cls5 = []
    for cls3, idx in ((0, 0), (1, 1), (2, 2)):
        for t, c in enumerate(cells):
            for _ in range(c[idx]):
                el.append((10 * cls3 + 6 * t) % 15); cls5.append(t)
    assert len(el) == 20 and [e % 3 for e in el] == [0] * 8 + [1] * 8 + [2] * 4
    def ssum(positions):
        a = np.zeros(1024, dtype=np.int64); b = np.zeros(1024, dtype=np.int64)
        for p in positions:
            if p < 10: a = a + S10[:, p]
            else: b = b + S10[:, p - 10]
        return a[:, None] + b[None, :]
    sX = ssum(range(0, 8)); sY = ssum(range(8, 16)); sZ = ssum(range(16, 20))
    TOT = sX + sY + sZ; F0 = TOT == 0
    EQ = (sX == sY) & (sY == sZ)
    b3 = bad_at(el, 3, 10); b15 = bad_at(el, 15, 10); b5 = bad_at(el, 5, 10)
    S = (b3 | b15) & ~F0 & ~EQ                      # the definition of S' (the split level is 1)
    NP = b5 & ~F0
    # the description of Statement Z15, signing by signing
    D1 = []; D2 = []
    for t in range(5):
        xs = ssum([p for p in range(0, 8) if cls5[p] == t]); ys = ssum([p for p in range(8, 16) if cls5[p] == t]); zs = ssum([p for p in range(16, 20) if cls5[p] == t])
        D1.append(ys - xs); D2.append(zs - xs)
    c1 = np.ones_like(F0); c2 = np.ones_like(F0)
    for t in range(1, 5):
        c1 &= D1[t] == D1[0]; c2 &= D2[t] == D2[0]
    d1 = D1[0]; d2 = D2[0]
    DESC = c1 & c2 & (np.abs(d1) <= 2) & (np.abs(d2) <= 2) & (d1 % 2 == 0) & (d2 % 2 == 0) & ((d1 != 0) | (d2 != 0)) & ~F0
    ok_set = bool((S == DESC).all())
    # the author's last two sentences
    pairs_seen = set(zip(d1[S].tolist(), d2[S].tolist()))
    ok_pairs = pairs_seen <= {(2, 0), (-2, 0), (0, 2), (0, -2), (2, 2), (-2, -2)}
    three_diff = int((S & (sX != sY) & (sY != sZ) & (sX != sZ)).sum())
    desc_no_sum = c1 & c2 & (np.abs(d1) <= 2) & (np.abs(d2) <= 2) & ((d1 != 0) | (d2 != 0))     # the description without "sum not 0"
    sum0_in_desc = int((desc_no_sum & F0).sum())
    bad15_not_desc = int((b15 & ~(c1 & c2)).sum()) + int(((c1 & c2) & ~b15).sum())                # "bad at 15 exactly if the differences are constant"
    return int(S.sum()), int(NP.sum()), int((S & NP).sum()), ok_set, ok_pairs, three_diff, sum0_in_desc, bad15_not_desc

def random_cells():
    def vec(total):
        v = [0] * 5
        u = rng.random()
        for _ in range(total):
            v[rng.randrange(5) if u < 0.5 else rng.choice([0, 0, 1, 1, 2, 3, 4])] += 1
        return v
    kx, ky, kz = vec(8), vec(8), vec(4)
    return [(kx[t], ky[t], kz[t]) for t in range(5)]

# Part B first (fast): the census
CELLS = [(x, y, z) for x in range(9) for y in range(9) for z in range(5)]
def enum(slots, rx, ry, rz, start):
    if slots == 0:
        if rx == 0 and ry == 0 and rz == 0: yield ()
        return
    for i in range(start, len(CELLS)):
        x, y, z = CELLS[i]
        if x > rx or y > ry or z > rz: continue
        for rest in enum(slots - 1, rx - x, ry - y, rz - z, i):
            yield (CELLS[i],) + rest
HEAVY = [(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2), (12,2,2,2,2)]
count = 0; lists = {}; bestS = {}; bestU = {}; vals = {}
n44 = 0; s44 = []
for cells in enum(5, 8, 8, 4, 0):
    count += 1
    L = tuple(sorted((sum(c) for c in cells), reverse=True))
    S, N, SN = formula(cells)
    lists[L] = lists.get(L, 0) + 1
    if S > bestS.get(L, (-1,))[0]: bestS[L] = (S, cells)
    if S + N - SN > bestU.get(L, (-1,))[0]: bestU[L] = (S + N - SN, cells, S, N)
    vals.setdefault(S, set()).add(L)
    if L == (4,4,4,4,4):
        n44 += 1
        if S: s44.append(S)
top = sorted(vals, reverse=True)[:4]
print("census on Z_15: multisets of five cells with sums 8, 8, 4 (up to the order of the classes):", count, "; lists of class sizes:", len(lists))
print("   largest |S'|:", top[0], "under", sorted(vals[top[0]]), "; next values:", [(v, sorted(vals[v])) for v in top[1:]])
print("   by heavy list, largest |S'|:", [(L, bestS[L][0]) for L in HEAVY])
print("   largest |S'| outside the seven heavy lists:", max((v[0], L) for L, v in bestS.items() if L not in HEAVY))
print("   largest |S' u N'|: under (4,4,4,4,4):", bestU[(4,4,4,4,4)][0], "; under (12,2,2,2,2):", bestU[(12,2,2,2,2)][0], "; over all lists:", max((v[0], L) for L, v in bestU.items()))
print("   by heavy list, largest |S' u N'| and largest |S'| + |N'| (same multiset as the union):", [(L, bestU[L][0], bestU[L][2] + bestU[L][3]) for L in HEAVY])
print("   under (4,4,4,4,4):", n44, "multisets;", len(s44), "with S' not empty:", sorted(s44))
print("   seconds for the census:", int(time.time() - t0), flush=True)

# Part A: the definition against the description
tested = 0; bad = []
maxS = (0, None)
named = [bestS[L][1] for L in HEAVY] + [bestU[(4,4,4,4,4)][1], bestU[(12,2,2,2,2)][1], bestS[max((v[0], L) for L, v in bestS.items() if L not in HEAVY)[1]][1]]
t1 = time.time()
k = 0
while time.time() - t1 < secs:
    cells = list(named[k]) if k < len(named) else random_cells(); k += 1
    S, N, SN, ok_set, ok_pairs, three_diff, sum0, b15 = exact(cells)
    fS, fN, fSN = formula(cells)
    tested += 1
    if not (ok_set and ok_pairs and three_diff == 0 and sum0 == 0 and b15 == 0 and (S, N, SN) == (fS, fN, fSN)):
        bad.append((cells, S, N, SN, fS, fN, fSN, ok_set, ok_pairs, three_diff, sum0, b15))
    if S > maxS[0]: maxS = (S, cells)
    if k <= len(named): print("   exact:", cells, "|S'|, |N'|, |S' and N'| =", (S, N, SN), "; by the formula", (fS, fN, fSN), flush=True)
print("Statement Z15 against the definition:", tested, "multisets of the row on Z_15 (", len(named), "chosen, the others random); failures:", len(bad))
for b in bad[:10]: print("   FAILURE", b)
print("   asserted for each: S' (definition) = the description, as sets; bad at 15 exactly if the differences are constant; only +-(2,0), +-(0,2), +-(2,2) occur;",
      "no signing of S' has three different sums; the description never has sum 0; |S'|, |N'|, |S' and N'| equal the formulas. Largest |S'| in this sample:", maxS)
