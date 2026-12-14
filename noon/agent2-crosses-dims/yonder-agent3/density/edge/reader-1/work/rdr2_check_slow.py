# Reader, second look: own check of a table for the corner region of width Wd, written from
# section 2 of the second addendum and sections 3 to 5 of the first (before opening mine/check5.py).
# Whole numbers only.  Every filling is listed from the definition, cell after cell, and judged as it comes
# (nothing is kept), so the memory stays small.
# usage: python -I -B rdr2_check_slow.py TABLE.json [Wd if the file has none]
import json, sys, time

t0 = time.time()
T = json.load(open(sys.argv[1]))
S = T["scale"]
LAM = T["Lambda"]
WD = T["Wd"] if "Wd" in T else int(sys.argv[2])
W = WD - 2
assert type(S) is int and type(LAM) is int and WD >= 4
G = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["G"].items()}
PHI = {tuple(sorted(tuple(c) for c in json.loads(k))): v for k, v in T["Phi"].items()}
assert len(G) == len(T["G"]) and len(PHI) == len(T["Phi"])
assert all(type(v) is int for v in G.values()) and all(type(v) is int for v in PHI.values())
print("Wd", WD, "W", W, "scale", S, "Lambda", LAM, "(true number %s/%s)" % (LAM, S), "entries G", len(G), "entries Phi", len(PHI))
print("largest |G| in file", max(abs(v) for v in G.values()), "; Phi from", min(PHI.values()), "to", max(PHI.values()))
w = {1: 7, 2: 7, 3: 6, 4: 1}


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def fillings(cells):
    cells = list(cells)
    n = len(cells)
    out = []
    cur = []

    def rec(k):
        if k == n:
            out.append(tuple(cur))
            return
        rec(k + 1)
        c = cells[k]
        if all(dist(c, d) >= 3 for d in cur):
            cur.append(c)
            rec(k + 1)
            cur.pop()

    rec(0)
    return out


def key(cells):
    return tuple(sorted(cells))


# ---------- parts, (4)
parts = fillings([(u, v, z) for u in (0, 1) for v in (0, 1, 2) for z in (1, 2, 3, 4)])
miss = sum(1 for p in parts if key(p) not in G)
pk = set(key(p) for p in parts)
bad4 = sum(1 for p in parts if G[key(p)] != -G[key([(1 - u, v, z) for (u, v, z) in p])])
print("parts listed:", len(parts), " not in the file:", miss, " keys of G that are no part:", len([k for k in G if k not in pk]), " (4) fails for:", bad4)

# ---------- windows, (5)
wins = fillings([(x, y, z) for x in (0, 1, 2) for y in (0, 1, 2) for z in (1, 2, 3, 4)])
bad5 = eq5 = 0
for c in wins:
    val = sum(w[z] for (x, y, z) in c)
    L = [(x, y, z) for (x, y, z) in c if x <= 1]
    R = [(x - 1, y, z) for (x, y, z) in c if x >= 1]
    B = [(y, x, z) for (x, y, z) in c if y <= 1]
    Tt = [(y - 1, x, z) for (x, y, z) in c if y >= 1]
    lhs = S * (7 * val - 189)
    rhs = G[key(R)] - G[key(L)] + G[key(Tt)] - G[key(B)]
    if lhs > rhs:
        bad5 += 1
    if lhs == rhs:
        eq5 += 1
print("fillings of the window:", len(wins), " (5) fails for:", bad5, " equality for:", eq5)

# ---------- the corner region of width Wd
slice_cells = [(x, z) for x in range(1, WD + 1) for z in range(1, WD + 1) if (x <= WD and z <= 4) or (x <= 4 and z <= WD)]
print("cells of the corner region in one slice:", len(slice_cells))
region = [(x, t, z) for t in (0, 1, 2) for (x, z) in slice_cells]
n = len(region)
conf = []
for i, a in enumerate(region):
    m = 0
    for j, b in enumerate(region):
        if j < i and dist(a, b) < 3:
            m |= 1 << j
    conf.append(m)

# states listed from the definition, to count them and to see that the file has each
st_cells = [(x, t, z) for t in (0, 1) for (x, z) in slice_cells]
nst = 0
stmiss = 0


def rec_states(k, mask, cur):
    global nst, stmiss
    if k == len(st_cells):
        nst += 1
        if key(cur) not in PHI:
            stmiss += 1
        return
    rec_states(k + 1, mask, cur)
    if not (mask & conf[k]):
        cur.append(st_cells[k])
        rec_states(k + 1, mask | (1 << k), cur)
        cur.pop()


assert st_cells == region[:len(st_cells)]
rec_states(0, 0, [])
print("states listed:", nst, " not in the file:", stmiss, " entries of Phi:", len(PHI))


def a_side(cc):
    """S * a(j) of the new (7); cc = cells (row from the wall, place t, depth), only depths 4 or less count"""
    cc = [(r, t, d) for (r, t, d) in cc if d <= 4]
    W1 = sum(w[d] for (r, t, d) in cc if r == 1 and t == 1)
    W2 = sum(w[d] for (r, t, d) in cc if r == 2 and t == 1)
    n1 = sum(1 for (r, t, d) in cc if r == 1 and t == 1 and d <= 3)
    tot = -189 + 42 * W1 + 21 * W2 - 63 * n1
    for i in range(1, W + 1):
        tot += 7 * sum(w[d] for (r, t, d) in cc if i <= r <= i + 2) - 189
    cut = key([(r - W - 1, t, d) for (r, t, d) in cc if r >= W + 1])
    return S * tot - G[cut]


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
worst_c = None


def judge(c):
    global count, bad9, eq9, worst, worst_c
    count += 1
    L63 = a_side(c) + a_side([(z, t, x) for (x, t, z) in c]) + S * 63 * uncovered(set(c))
    s = key([p for p in c if p[1] <= 1])
    s2 = key([(x, t - 1, z) for (x, t, z) in c if t >= 1])
    lhs = L63 + PHI[s] - PHI[s2]
    if lhs > LAM:
        bad9 += 1
        if worst is None or lhs > worst:
            worst_c = list(c)
    elif lhs == LAM:
        eq9 += 1
    if worst is None or lhs > worst:
        worst = lhs
    if count % 2000000 == 0:
        print("  ...", count, "fillings judged,", bad9, "failing,", eq9, "with equality (%.0f s)" % (time.time() - t0), flush=True)


def rec(k, mask, cur):
    if k == n:
        judge(cur)
        return
    rec(k + 1, mask, cur)
    if not (mask & conf[k]):
        cur.append(region[k])
        rec(k + 1, mask | (1 << k), cur)
        cur.pop()


sys.setrecursionlimit(10000)
rec(0, 0, [])
print("fillings of the corner region in three slices:", count, " (9) fails for:", bad9, " equality for:", eq9, " largest left side:", worst, "against", LAM)
if worst_c:
    print("a failing filling:", worst_c)
ok = (miss == 0 and bad4 == 0 and bad5 == 0 and bad9 == 0 and stmiss == 0)
print("RESULT:", "passes" if ok else "FAILS", "(%.0f s)" % (time.time() - t0))
