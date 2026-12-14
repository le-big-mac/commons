# Reader, third look: check of a table for a corner region of two widths (WdA rows from the edge for face A,
# WdB for face B), made by putting the fillings of three slices together from the fillings of one slice
# (the way of rdr2_check_fast.py, with the two widths; the rows of slice 0 are taken in chunks to keep
# the memory small).  Whole numbers (int64).  Written from section 2 of the third addendum before opening
# mine/check_e.py.
# usage: python -I -B rdr3_check_fast.py TABLE.json [WdA WdB if the file has none]
import json, sys, time
import numpy as np

t0 = time.time()
T = json.load(open(sys.argv[1]))
S = T["scale"]
LAM = T["Lambda"]
if "WdA" in T:
    WDA, WDB = T["WdA"], T["WdB"]
elif "Wd" in T:
    WDA = WDB = T["Wd"]
else:
    WDA, WDB = int(sys.argv[2]), int(sys.argv[3])
WA, WB = WDA - 2, WDB - 2
assert type(S) is int and type(LAM) is int and type(WDA) is int and type(WDB) is int
G = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["G"].items()}
assert all(type(v) is int for v in G.values()) and all(type(v) is int for v in T["Phi"].values())
print("WdA", WDA, "WdB", WDB, "scale", S, "Lambda", LAM, "; entries G", len(G), "Phi", len(T["Phi"]),
      "; largest |G|", max(abs(v) for v in G.values()), "; Phi from", min(T["Phi"].values()), "to", max(T["Phi"].values()), flush=True)
w = {1: 7, 2: 7, 3: 6, 4: 1}
key = lambda cells: tuple(sorted(cells))

def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])
def fillings(cells):
    out = []; cur = []
    def rec(k):
        if k == len(cells):
            out.append(tuple(cur)); return
        rec(k + 1)
        if all(dist(cells[k], d) >= 3 for d in cur):
            cur.append(cells[k]); rec(k + 1); cur.pop()
    rec(0); return out
parts = fillings([(u, v, z) for u in (0, 1) for v in (0, 1, 2) for z in (1, 2, 3, 4)])
bad4 = sum(1 for p in parts if key(p) not in G or G[key(p)] != -G[key([(1 - u, v, z) for (u, v, z) in p])])
wins = fillings([(x, y, z) for x in (0, 1, 2) for y in (0, 1, 2) for z in (1, 2, 3, 4)])
bad5 = eq5 = 0
for c in wins:
    lhs = S * (7 * sum(w[z] for (x, y, z) in c) - 189)
    rhs = (G[key([(x - 1, y, z) for (x, y, z) in c if x >= 1])] - G[key([(x, y, z) for (x, y, z) in c if x <= 1])]
           + G[key([(y - 1, x, z) for (x, y, z) in c if y >= 1])] - G[key([(y, x, z) for (x, y, z) in c if y <= 1])])
    bad5 += lhs > rhs; eq5 += lhs == rhs
print("parts", len(parts), "entries of G that are no part", len(set(G) - set(key(p) for p in parts)), "(4) fails", bad4, "; windows", len(wins), "(5) fails", bad5, "equality", eq5, flush=True)

# ---- one slice
sc = [(x, z) for x in range(1, max(WDA, 4) + 1) for z in range(1, max(WDB, 4) + 1) if (x <= WDA and z <= 4) or (x <= 4 and z <= WDB)]
idx = {c: i for i, c in enumerate(sc)}
nc = len(sc)
sl = []
def rec1(k, cur):
    if k == nc:
        sl.append(list(cur)); return
    rec1(k + 1, cur)
    c = sc[k]
    if all(abs(c[0] - d[0]) + abs(c[1] - d[1]) >= 3 for d in cur):
        cur.append(c); rec1(k + 1, cur); cur.pop()
rec1(0, [])
n1 = len(sl)
mask = np.array([sum(1 << idx[c] for c in s) for s in sl], dtype=np.int64)
blk = np.array([sum(1 << idx[q] for q in set((x + dx, z + dz) for (x, z) in s for (dx, dz) in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))) if q in idx) for s in sl], dtype=np.int64)
print("cells in a slice", nc, "; fillings of one slice", n1, flush=True)

def nwin(r, W):          # how many of the windows i = 1..W (rows i, i+1, i+2) hold row r
    return sum(1 for i in range(1, W + 1) if i <= r <= i + 2)
lin_side = np.zeros(n1, dtype=np.int64); lin_mid = np.zeros(n1, dtype=np.int64)
m9 = np.zeros(n1, dtype=np.int64); cov9 = np.zeros(n1, dtype=np.int64)
bit9 = {(x, z): 3 * (x - 1) + (z - 1) for x in (1, 2, 3) for z in (1, 2, 3)}
cutA_of = []; cutB_of = []
for i, s in enumerate(sl):
    side = 0; mid = 0
    for (x, z) in s:
        if z <= 4:          # face A: row x (up to WdA), depth z
            side += 7 * w[z] * nwin(x, WA)
            mid += (42 * w[z] if x == 1 else 0) + (21 * w[z] if x == 2 else 0) - (63 if x == 1 and z <= 3 else 0)
        if x <= 4:          # face B: row z (up to WdB), depth x
            side += 7 * w[x] * nwin(z, WB)
            mid += (42 * w[x] if z == 1 else 0) + (21 * w[x] if z == 2 else 0) - (63 if z == 1 and x <= 3 else 0)
        if (x, z) in bit9:
            m9[i] |= 1 << bit9[(x, z)]
        for q in ((x, z), (x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1)):
            if q in bit9:
                cov9[i] |= 1 << bit9[q]
    lin_side[i] = side; lin_mid[i] = side + mid
    cutA_of.append(tuple(sorted((x - WA - 1, z) for (x, z) in s if x >= WA + 1 and z <= 4)))
    cutB_of.append(tuple(sorted((z - WB - 1, x) for (x, z) in s if z >= WB + 1 and x <= 4)))
CONST = -189 * (2 + WA + WB)
POP = np.array([bin(v).count("1") for v in range(512)], dtype=np.int64)
BIG = 10 ** 15

def cut_tables(cut_of):
    kinds = sorted(set(cut_of)); num = {k: i for i, k in enumerate(kinds)}
    code = np.array([num[k] for k in cut_of], dtype=np.int64)
    n = len(kinds)
    G3 = np.full((n, n, n), BIG, dtype=np.int64)
    for i0, k0 in enumerate(kinds):
        for i1, k1 in enumerate(kinds):
            for i2, k2 in enumerate(kinds):
                part = key([(u, 0, d) for (u, d) in k0] + [(u, 1, d) for (u, d) in k1] + [(u, 2, d) for (u, d) in k2])
                if part in G:
                    G3[i0, i1, i2] = G[part]
    return code, G3
cA, G3A = cut_tables(cutA_of)
cB, G3B = cut_tables(cutB_of)

# ---- Phi on the pairs of slices
NOPHI = -10 ** 15
num_of_mask = {int(m): i for i, m in enumerate(mask)}
PH = np.full((n1, n1), NOPHI, dtype=np.int64)
nphi = len(T["Phi"])
for k, v in T["Phi"].items():
    m0 = m1 = 0
    for (x, t, z) in json.loads(k):
        assert t in (0, 1)
        if t == 0: m0 |= 1 << idx[(x, z)]
        else: m1 |= 1 << idx[(x, z)]
    PH[num_of_mask[m0], num_of_mask[m1]] = v
del T
compat = (mask[:, None] & blk[None, :]) == 0
assert (compat == compat.T).all()
nstates = int(compat.sum())
nostate = int((compat & (PH == NOPHI)).sum())
print("states (pairs of slices that may be neighbours):", nstates, "; entries of Phi:", nphi, "; states without an entry:", nostate,
      "; entries that are no state:", int(((~compat) & (PH != NOPHI)).sum()), "(%.0f s)" % (time.time() - t0), flush=True)

count = 0; bad9 = 0; eq9 = 0; worst = None; nopart = 0
CH = 256
for b in range(n1):
    A = np.nonzero(compat[:, b])[0]
    mA = mask[A]; m9A = m9[A]; cAA = cA[A]; cBA = cB[A]; lsA = lin_side[A]
    phin = PH[A, b]; phout = PH[b, A]
    for i0 in range(0, A.size, CH):
        r = slice(i0, i0 + CH)
        ok = (mA[r][:, None] & mA[None, :]) == 0          # slices 0 and 2 have no cell over the same place
        u = 9 - POP[cov9[b] | m9A[r][:, None] | m9A[None, :]]
        gA = G3A[cAA[r][:, None], cA[b], cAA[None, :]]
        gB = G3B[cBA[r][:, None], cB[b], cBA[None, :]]
        nopart += int((ok & ((gA >= BIG // 10) | (gB >= BIG // 10))).sum())
        lhs = S * (CONST + lin_mid[b] + lsA[r][:, None] + lsA[None, :] + 63 * u) - gA - gB + phin[r][:, None] - phout[None, :]
        v = lhs[ok]
        count += v.size
        bad9 += int((v > LAM).sum()); eq9 += int((v == LAM).sum())
        if v.size:
            mx = int(v.max()); worst = mx if worst is None or mx > worst else worst
print("fillings of the corner region in three slices:", count, " (9) fails for:", bad9, " equality for:", eq9, " largest left side:", worst, "against", LAM, "; cut parts not in the file:", nopart)
good = bad4 == 0 and bad5 == 0 and bad9 == 0 and nopart == 0 and nostate == 0
print("RESULT:", "passes" if good else "FAILS", "(%.0f s)" % (time.time() - t0))
