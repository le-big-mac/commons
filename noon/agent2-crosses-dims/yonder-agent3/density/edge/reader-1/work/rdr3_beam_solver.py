# Reader, third look: an attempt on Theorem 8 itself.  A beam of MA by MB columns that repeats with period P:
# does it hold more than a seventh of its cells?  (If one with MA >= 8, MB >= 10 did, boxes cut from it would
# have a surplus that grows with their length.)  CP-SAT, one worker, a time limit; "stopped" means not run to its end.
# usage: python -I -B rdr3_beam_solver.py OUT.json SECONDS MA MB P [P ...]
import sys, json
from ortools.sat.python import cp_model
OUT = sys.argv[1]; SECONDS = float(sys.argv[2]); MA = int(sys.argv[3]); MB = int(sys.argv[4]); PS = [int(a) for a in sys.argv[5:]]
recs = []
for P in PS:
    model = cp_model.CpModel(); X = {}
    for x in range(1, MA + 1):
        for y in range(1, MB + 1):
            for z in range(P):
                X[(x, y, z)] = model.NewBoolVar("")
    for c in X:
        nb = set([c] + [(c[0] + d[0], c[1] + d[1], (c[2] + d[2]) % P) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))])
        model.Add(sum(X[q] for q in nb if q in X) <= 1)
    if P <= 2:
        # with period 1 or 2 a cell meets its own copies: no centres at all can stand two steps apart along the beam
        pass
    for c in X:          # cells two steps apart along the beam (for P <= 4 a cell and its copy)
        q = (c[0], c[1], (c[2] + 2) % P)
        if q != c: model.Add(X[c] + X[q] <= 1)
        else: model.Add(X[c] == 0)
    model.Maximize(sum(X.values()))
    solver = cp_model.CpSolver(); solver.parameters.num_workers = 1; solver.parameters.max_time_in_seconds = SECONDS
    st = solver.Solve(model)
    C = sorted(c for c in X if solver.Value(X[c]))
    seventh = MA * MB * P / 7.0
    print("beam %d by %d, period %d: %s; centres %d; a seventh of the cells %.3f; bound of the solver %.1f; %s" % (
        MA, MB, P, solver.StatusName(st), len(C), seventh, solver.BestObjectiveBound(), "MORE THAN A SEVENTH" if 7 * len(C) > MA * MB * P else "not more"), flush=True)
    recs.append({"MA": MA, "MB": MB, "P": P, "status": solver.StatusName(st), "centres": [list(c) for c in C]})
    json.dump(recs, open(OUT, "w"))
