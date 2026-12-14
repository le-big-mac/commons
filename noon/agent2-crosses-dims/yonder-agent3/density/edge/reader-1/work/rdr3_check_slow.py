# Reader, third look: own check of a table for a corner region of two widths, the slow way: every filling
# of the three slices is listed from the definition, cell after cell, and judged as it comes; a(j) of each
# face, u and L are computed from the cells as (7) and (8) say, with face A's own number of windows and cut
# part and face B's.  Whole numbers only.  Written from section 2 of the third addendum (on section 2 of
# the second and sections 3 to 5 of the first) before opening mine/check_e.py.
# The work may be shared among several runs: run PART of NPARTS takes the fillings whose first cells
# (the first 10 of slice 0) are its share; the counts of the runs are to be added.
# usage: python -I -B rdr3_check_slow.py TABLE.json PART NPARTS [WdA WdB if the file has none]
import json, sys, time

t0 = time.time()
T = json.load(open(sys.argv[1]))
PART, NPARTS = int(sys.argv[2]), int(sys.argv[3])
S = T["scale"]
LAM = T["Lambda"]
if "WdA" in T:
    WDA, WDB = T["WdA"], T["WdB"]
elif "Wd" in T:
    WDA = WDB = T["Wd"]
else:
    WDA, WDB = int(sys.argv[4]), int(sys.argv[5])
WA, WB = WDA - 2, WDB - 2
assert type(S) is int and type(LAM) is int
G = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["G"].items()}
assert all(type(v) is int for v in G.values()) and all(type(v) is int for v in T["Phi"].values())
w = {1: 7, 2: 7, 3: 6, 4: 1}


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def key(cells):
    return tuple(sorted(cells))


slice_cells = [(x, z) for x in range(1, max(WDA, 4) + 1) for z in range(1, max(WDB, 4) + 1) if (x <= WDA and z <= 4) or (x <= 4 and z <= WDB)]
nc = len(slice_cells)
region = [(x, t, z) for t in (0, 1, 2) for (x, z) in slice_cells]
n = len(region)
bit = {c: i for i, c in enumerate(region)}
conf = []
for i, a in enumerate(region):
    m = 0
    for j in range(i):
        if dist(a, region[j]) < 3:
            m |= 1 << j
    conf.append(m)

# Phi by the cells of the state: a whole number for the set of cells (slice 0 and slice 1)
PHI = {}
for k, v in T["Phi"].items():
    m = 0
    for (x, t, z) in json.loads(k):
        assert t in (0, 1)
        m |= 1 << bit[(x, t, z)]
    assert m not in PHI
    PHI[m] = v
nphi = len(T["Phi"])
del T
LOW2 = (1 << (2 * nc)) - 1
print("WdA", WDA, "WdB", WDB, "scale", S, "Lambda", LAM, "; cells a slice", nc, "; entries of Phi", nphi, "; part", PART, "of", NPARTS, "(%.0f s)" % (time.time() - t0), flush=True)


def a_side(cc, W):
    """S * a(j) of (7) with W windows; cc = cells (row from the wall, place t, depth), depths 4 or less only"""
    W1 = W2 = n1 = 0
    win = 0
    cut = []
    for (r, t, d) in cc:
        wd = w[d]
        if t == 1:
            if r == 1:
                W1 += wd
                if d <= 3:
                    n1 += 1
            elif r == 2:
                W2 += wd
        for i in range(1, W + 1):
            if i <= r <= i + 2:
                win += wd
        if r >= W + 1:
            cut.append((r - W - 1, t, d))
    tot = -189 + 42 * W1 + 21 * W2 - 63 * n1 + 7 * win - 189 * W
    cut.sort()
    return S * tot - G[tuple(cut)]


def uncovered(cs):
    u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            if not ((x, 1, z) in cs or (x - 1, 1, z) in cs or (x + 1, 1, z) in cs or (x, 0, z) in cs or (x, 2, z) in cs
                    or (x, 1, z - 1) in cs or (x, 1, z + 1) in cs):
                u += 1
    return u


count = 0
bad9 = 0
eq9 = 0
worst = None
bad_c = None


def judge(c, mask):
    global count, bad9, eq9, worst, bad_c
    count += 1
    aA = a_side([p for p in c if p[2] <= 4], WA)                              # face A: rows x, depth z
    aB = a_side([(z, t, x) for (x, t, z) in c if x <= 4], WB)                 # face B: rows z, depth x
    lhs = aA + aB + S * 63 * uncovered(set(c)) + PHI[mask & LOW2] - PHI[mask >> nc]
    if lhs > LAM:
        bad9 += 1
        bad_c = list(c)
    elif lhs == LAM:
        eq9 += 1
    if worst is None or lhs > worst:
        worst = lhs
    if count % 5000000 == 0:
        print("  ...", count, "judged,", bad9, "failing,", eq9, "with equality (%.0f s)" % (time.time() - t0), flush=True)


def rec(k, mask, cur):
    if k == n:
        judge(cur, mask)
        return
    rec(k + 1, mask, cur)
    if not (mask & conf[k]):
        cur.append(region[k])
        rec(k + 1, mask | (1 << k), cur)
        cur.pop()


# the shares: the fillings of the first K cells, in the order they are listed
K = 10
heads = []


def rec_head(k, mask, cur):
    if k == K:
        heads.append((mask, list(cur)))
        return
    rec_head(k + 1, mask, cur)
    if not (mask & conf[k]):
        cur.append(region[k])
        rec_head(k + 1, mask | (1 << k), cur)
        cur.pop()


sys.setrecursionlimit(10000)
rec_head(0, 0, [])
mine = [h for i, h in enumerate(heads) if i % NPARTS == PART]
print("heads (fillings of the first %d cells): %d; of them in this part: %d" % (K, len(heads), len(mine)), flush=True)
for (mask, cur) in mine:
    rec(K, mask, cur)
print("PART %d of %d: fillings judged: %d  (9) fails for: %d  equality for: %d  largest left side: %s against %d  (%.0f s)" % (
    PART, NPARTS, count, bad9, eq9, worst, LAM, time.time() - t0))
if bad_c:
    print("a failing filling:", bad_c)
