# Reader, third look: crowded arrangements from a solver (CP-SAT, one worker) in boxes with every side 10 or more.
# usage: python -I -B rdr3_solver.py OUT.json SECONDS
import sys, json
from ortools.sat.python import cp_model
OUT = sys.argv[1]; SECONDS = float(sys.argv[2])
w = {1: 7, 2: 7, 3: 6, 4: 1}

def solve(dims, objective, name, seed=0):
    m, n, h = dims
    model = cp_model.CpModel(); X = {}
    for x in range(1, m + 1):
        for y in range(1, n + 1):
            for z in range(1, h + 1):
                X[(x, y, z)] = model.NewBoolVar("")
    cover = {}
    for c in X:
        nb = [c] + [(c[0] + d[0], c[1] + d[1], c[2] + d[2]) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        cover[c] = sum(X[q] for q in nb if q in X); model.Add(cover[c] <= 1)
    model.Maximize(objective(dims, X, cover))
    solver = cp_model.CpSolver(); solver.parameters.num_workers = 1; solver.parameters.max_time_in_seconds = SECONDS; solver.parameters.random_seed = seed
    st = solver.Solve(model)
    C = sorted(c for c in X if solver.Value(X[c]))
    print(name, dims, "status", solver.StatusName(st), "objective", solver.ObjectiveValue(), "bound", solver.BestObjectiveBound(), "centres", len(C)); sys.stdout.flush()
    return {"name": name + ("" if st == cp_model.OPTIMAL else "(stopped)"), "dims": list(dims), "centres": [list(c) for c in C]}

def obj_count(dims, X, cover): return sum(X.values())
def obj_faces(dims, X, cover): return sum(X[c] * sum((c[k] == 1) + (c[k] == dims[k]) for k in range(3)) for c in X)
def obj_edges(dims, X, cover): return sum(X[c] * max(0, sum((c[k] == 1) + (c[k] == dims[k]) for k in range(3)) - 1) for c in X)
def obj_surplus_near_edges(dims, X, cover):
    tot = obj_faces(dims, X, cover)
    for c in X:
        if sum(1 for k in range(3) if c[k] <= 3 or c[k] >= dims[k] - 2) >= 2: tot -= (1 - cover[c])
    return tot
def obj_one_edge(dims, X, cover):
    """the sum along the edge y = 1, z = 1 (it runs along x; face A across z with 4 windows, face B across y with 3)
    of a_A(j) + a_B(j) + 63u without the G terms"""
    tot = 0; Ln = dims[0]
    for j in range(1, Ln - 1):
        k = j + 1
        for c in X:
            pl = c[0]; dB = c[1]; dA = c[2]          # x of the corner region = distance from B = y; z = distance from A = z
            if dA <= 4 and dB <= 6:                  # face A: rows dB, depth dA, 4 windows
                if pl == k and dB == 1:
                    tot += 42 * w[dA] * X[c]
                    if dA <= 3: tot -= 63 * X[c]
                if pl == k and dB == 2: tot += 21 * w[dA] * X[c]
                for i in range(1, 5):
                    if j <= pl <= j + 2 and i <= dB <= i + 2: tot += 7 * w[dA] * X[c]
            if dB <= 4 and dA <= 5:                  # face B: rows dA, depth dB, 3 windows
                if pl == k and dA == 1:
                    tot += 42 * w[dB] * X[c]
                    if dB <= 3: tot -= 63 * X[c]
                if pl == k and dA == 2: tot += 21 * w[dB] * X[c]
                for i in range(1, 4):
                    if j <= pl <= j + 2 and i <= dA <= i + 2: tot += 7 * w[dB] * X[c]
        for a in (1, 2, 3):
            for b in (1, 2, 3):
                tot += 63 * (1 - cover[(k, a, b)])
    return tot
def obj_corner_columns(dims, X, cover):
    """the centres within six of two faces, with the sum of phi: crowding in the corner regions"""
    tot = obj_faces(dims, X, cover)
    for c in X:
        dd = sorted(min(c[k], dims[k] + 1 - c[k]) for k in range(3))
        if dd[1] <= 6: tot += X[c]
    return tot

jobs = [((10, 10, 10), obj_count, "most"), ((10, 10, 11), obj_count, "most"), ((10, 11, 12), obj_count, "most"),
        ((10, 10, 10), obj_faces, "most-on-faces"), ((11, 12, 13), obj_faces, "most-on-faces"),
        ((10, 10, 10), obj_edges, "most-on-edges"), ((12, 11, 10), obj_edges, "most-on-edges"), ((16, 16, 16), obj_edges, "most-on-edges"),
        ((10, 10, 10), obj_one_edge, "one-edge"), ((16, 10, 10), obj_one_edge, "one-edge"), ((30, 10, 10), obj_one_edge, "one-edge"), ((60, 10, 10), obj_one_edge, "one-edge"),
        ((10, 10, 10), obj_corner_columns, "corner-columns"), ((10, 10, 24), obj_corner_columns, "corner-columns"), ((13, 13, 13), obj_corner_columns, "corner-columns"),
        ((10, 10, 10), obj_surplus_near_edges, "near-edges"), ((11, 11, 11), obj_surplus_near_edges, "near-edges"), ((10, 10, 30), obj_surplus_near_edges, "near-edges")]
recs = []
for (dims, obj, name) in jobs:
    recs.append(solve(dims, obj, name)); json.dump(recs, open(OUT, "w"))
print("written", len(recs), "arrangements to", OUT)
