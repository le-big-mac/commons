# Reader, second look: crowded arrangements from a solver (CP-SAT, one worker) in boxes with every side 8 or more.
# usage: python -I -B rdr2_solver.py OUT.json SECONDS
import sys, json
from ortools.sat.python import cp_model

OUT = sys.argv[1]
SECONDS = float(sys.argv[2])
w = {1: 7, 2: 7, 3: 6, 4: 1}
W = 3          # width 5


def solve(dims, objective, name, seed=0):
    m, n, h = dims
    model = cp_model.CpModel()
    X = {}
    for x in range(1, m + 1):
        for y in range(1, n + 1):
            for z in range(1, h + 1):
                X[(x, y, z)] = model.NewBoolVar("x%d_%d_%d" % (x, y, z))
    cover = {}
    for c in X:
        nb = [c] + [(c[0] + d[0], c[1] + d[1], c[2] + d[2]) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        nb = [q for q in nb if q in X]
        cover[c] = sum(X[q] for q in nb)
        model.Add(cover[c] <= 1)
    model.Maximize(objective(dims, X, cover))
    solver = cp_model.CpSolver()
    solver.parameters.num_workers = 1
    solver.parameters.max_time_in_seconds = SECONDS
    solver.parameters.random_seed = seed
    st = solver.Solve(model)
    C = sorted(c for c in X if solver.Value(X[c]))
    print(name, dims, "status", solver.StatusName(st), "objective", solver.ObjectiveValue(), "bound", solver.BestObjectiveBound(), "centres", len(C))
    sys.stdout.flush()
    return {"name": name + ("" if st == cp_model.OPTIMAL else "(stopped)"), "dims": list(dims), "centres": [list(c) for c in C]}


def obj_count(dims, X, cover):
    return sum(X.values())


def obj_faces(dims, X, cover):
    return sum(X[c] * sum((c[k] == 1) + (c[k] == dims[k]) for k in range(3)) for c in X)


def obj_edges(dims, X, cover):
    return sum(X[c] * max(0, sum((c[k] == 1) + (c[k] == dims[k]) for k in range(3)) - 1) for c in X)


def obj_one_face(dims, X, cover):
    M, N = dims[0], dims[1]
    tot = 0
    for c in X:
        d = c[2]
        if d <= 4:
            tot += w[d] * X[c]
            if d <= 3:
                tot -= ((c[0] == 1) + (c[0] == M) + (c[1] == 1) + (c[1] == N)) * X[c]
    return tot


def obj_one_edge(dims, X, cover):
    """the sum along the edge x = 1, z = 1 (it runs along y) of a_A(j) + a_B(j) + 63u of width 5, without the G terms"""
    tot = 0
    N = dims[1]
    for j in range(1, N - 1):
        k = j + 1
        for (ra, da) in ((0, 2), (2, 0)):
            for c in X:
                r, d, pl = c[ra], c[da], c[1]
                if r > W + 2 or d > 4:
                    continue
                if pl == k and r == 1:
                    tot += 42 * w[d] * X[c]
                    if d <= 3:
                        tot -= 63 * X[c]
                if pl == k and r == 2:
                    tot += 21 * w[d] * X[c]
                for i in range(1, W + 1):
                    if j <= pl <= j + 2 and i <= r <= i + 2:
                        tot += 7 * w[d] * X[c]
        for x in (1, 2, 3):
            for z in (1, 2, 3):
                tot += 63 * (1 - cover[(x, k, z)])
    return tot


def obj_fourth_row(dims, X, cover):
    """centres in the fourth and fifth rows from the twelve edges (where the cut of width 5 lies), with the sum of phi"""
    tot = obj_faces(dims, X, cover)
    for c in X:
        dd = sorted(min(c[k], dims[k] + 1 - c[k]) for k in range(3))
        if dd[0] <= 4 and dd[1] in (4, 5):
            tot += 2 * X[c]
    return tot


def obj_surplus_near_edges(dims, X, cover):
    tot = obj_faces(dims, X, cover)
    for c in X:
        near = sum(1 for k in range(3) if c[k] <= 3 or c[k] >= dims[k] - 2)
        if near >= 2:
            tot -= (1 - cover[c])
    return tot


jobs = [
    ((8, 8, 8), obj_count, "most"), ((8, 8, 9), obj_count, "most"), ((8, 9, 10), obj_count, "most"), ((10, 10, 10), obj_count, "most"),
    ((8, 8, 8), obj_faces, "most-on-faces"), ((9, 10, 11), obj_faces, "most-on-faces"), ((12, 12, 12), obj_faces, "most-on-faces"),
    ((8, 8, 8), obj_edges, "most-on-edges"), ((10, 9, 8), obj_edges, "most-on-edges"), ((14, 14, 14), obj_edges, "most-on-edges"),
    ((8, 8, 8), obj_one_face, "one-face"), ((10, 10, 8), obj_one_face, "one-face"), ((8, 12, 9), obj_one_face, "one-face"),
    ((8, 8, 8), obj_one_edge, "one-edge"), ((8, 14, 8), obj_one_edge, "one-edge"), ((9, 24, 9), obj_one_edge, "one-edge"), ((10, 36, 10), obj_one_edge, "one-edge"),
    ((8, 8, 8), obj_fourth_row, "fourth-row"), ((9, 9, 12), obj_fourth_row, "fourth-row"), ((11, 11, 11), obj_fourth_row, "fourth-row"),
    ((8, 8, 8), obj_surplus_near_edges, "near-edges"), ((9, 9, 9), obj_surplus_near_edges, "near-edges"), ((8, 8, 24), obj_surplus_near_edges, "near-edges"),
    ((11, 11, 11), obj_surplus_near_edges, "near-edges"),
]
recs = []
for (dims, obj, name) in jobs:
    recs.append(solve(dims, obj, name))
    json.dump(recs, open(OUT, "w"))
print("written", len(recs), "arrangements to", OUT)
