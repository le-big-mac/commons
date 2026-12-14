# Reader's own check of the table, written from (4), (5), (7), (8), (9) of the addendum
# before opening mine/edge_check.py.  Whole numbers only.  The file holds twice the numbers.
import json, sys, itertools

TABLE = sys.argv[1]
T = json.load(open(TABLE))
S = T["scale"]
LAM = T["Lambda"]
G = T["G"]
PHI = T["Phi"]
print("scale", S, "Lambda", LAM, "entries G", len(G), "entries Phi", len(PHI))
assert S == 2 and LAM == 42
assert all(isinstance(v, int) and not isinstance(v, bool) for v in G.values())
assert all(isinstance(v, int) and not isinstance(v, bool) for v in PHI.values())
print("largest |G| in file", max(abs(v) for v in G.values()), " largest |Phi| in file", max(abs(v) for v in PHI.values()))

w = {1: 7, 2: 7, 3: 6, 4: 1}


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def fillings(cells):
    """every set of the given cells that are pairwise three or more steps apart"""
    cells = list(cells)
    n = len(cells)
    out = []
    cur = []

    def rec(k):
        if k == n:
            out.append(tuple(cur))
            return
        # without cell k
        rec(k + 1)
        c = cells[k]
        if all(dist(c, d) >= 3 for d in cur):
            cur.append(c)
            rec(k + 1)
            cur.pop()

    rec(0)
    return out


def key(cells):
    return json.dumps(sorted([list(c) for c in cells]))


# ---------- parts, (4)
part_cells = [(u, v, z) for u in (0, 1) for v in (0, 1, 2) for z in (1, 2, 3, 4)]
parts = fillings(part_cells)
print("parts listed:", len(parts))
miss = [p for p in parts if key(p) not in G]
print("parts not in the file:", len(miss))
pk = set(key(p) for p in parts)
print("keys of G that are no part:", len([k for k in G if k not in pk]))
bad4 = 0
for p in parts:
    mir = [(1 - u, v, z) for (u, v, z) in p]
    if G[key(mir)] != -G[key(p)]:
        bad4 += 1
print("(4) fails for:", bad4)

# ---------- windows, (5)
win_cells = [(x, y, z) for x in (0, 1, 2) for y in (0, 1, 2) for z in (1, 2, 3, 4)]
wins = fillings(win_cells)
print("fillings of the window:", len(wins))
bad5 = 0
eq5 = 0
slack5min = None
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
print("(5) fails for:", bad5, " equality for:", eq5)

# ---------- corner beams, (7), (8), (9)
beam_cells = [(x, t, z) for x in (1, 2, 3, 4) for t in (0, 1, 2) for z in (1, 2, 3, 4)]
beams = fillings(beam_cells)
print("fillings of the corner beam:", len(beams))

state_cells = [(x, t, z) for x in (1, 2, 3, 4) for t in (0, 1) for z in (1, 2, 3, 4)]
states = fillings(state_cells)
print("states listed:", len(states))
sk = set(key(s) for s in states)
print("states not in the file:", len([s for s in sk if s not in PHI]), " keys of Phi that are no state:", len([k for k in PHI if k not in sk]))


def a_scaled(c, face):
    """S times a(j) of (7) for the corner beam c seen from face 'A' (wall x = 1, depth z)
    or from face 'B' (wall z = 1, depth x)."""
    if face == "A":
        cc = [(x, t, z) for (x, t, z) in c]          # (row from the wall, place, depth)
    else:
        cc = [(z, t, x) for (x, t, z) in c]
    W1 = sum(w[d] for (r, t, d) in cc if r == 1 and t == 1)
    W2 = sum(w[d] for (r, t, d) in cc if r == 2 and t == 1)
    n1 = sum(1 for (r, t, d) in cc if r == 1 and t == 1 and d <= 3)
    v1 = sum(w[d] for (r, t, d) in cc if 1 <= r <= 3)
    v2 = sum(w[d] for (r, t, d) in cc if 2 <= r <= 4)
    cut = [(r - 3, 2 - t, d) for (r, t, d) in cc if r >= 3]
    return S * (-189 + 42 * W1 + 21 * W2 - 63 * n1 + (7 * v1 - 189) + (7 * v2 - 189)) - G[key(cut)]


def uncovered(c):
    cs = set(c)
    u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            cell = (x, 1, z)
            nb = [cell, (x - 1, 1, z), (x + 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z - 1), (x, 1, z + 1)]
            if not any(q in cs for q in nb):
                u += 1
    return u


bad9 = 0
eq9 = 0
worst = None
for c in beams:
    L63 = a_scaled(c, "A") + a_scaled(c, "B") + S * 63 * uncovered(c)
    s = [(x, t, z) for (x, t, z) in c if t <= 1]
    s2 = [(x, t - 1, z) for (x, t, z) in c if t >= 1]
    lhs = L63 + PHI[key(s)] - PHI[key(s2)]
    if lhs > LAM:
        bad9 += 1
    if lhs == LAM:
        eq9 += 1
    if worst is None or lhs > worst:
        worst = lhs
print("(9) fails for:", bad9, " equality for:", eq9, " largest left side (scaled):", worst, "against", LAM)
ok = (len(miss) == 0 and bad4 == 0 and bad5 == 0 and bad9 == 0)
print("RESULT:", "passes" if ok else "FAILS")
