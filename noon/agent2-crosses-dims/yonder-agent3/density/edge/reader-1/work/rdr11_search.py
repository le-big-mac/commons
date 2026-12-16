# Reader, eleventh look: a plain try from below on whole boxes with sides of 10 or more: a solver (CP-SAT, one
# worker) is asked for the most centres of the box, begun from the tiling's best shift.  What it finds is recounted
# from the definition; "found" means at least, and the solver's own ceiling is the solver's word.
# usage: python -I -B rdr11_search.py SECONDS m,n,h [m,n,h ...]
import sys, time, itertools, json, os
from ortools.sat.python import cp_model
SECS = float(sys.argv[1])
for arg in sys.argv[2:]:
    N = tuple(int(v) for v in arg.split(","))
    cells = list(itertools.product(range(N[0]), range(N[1]), range(N[2])))
    best_s = max(range(7), key=lambda s: sum(1 for c in cells if (c[0] + 2 * c[1] + 3 * c[2]) % 7 == s))
    til = {c for c in cells if (c[0] + 2 * c[1] + 3 * c[2]) % 7 == best_s}
    m = cp_model.CpModel(); x = {c: m.NewBoolVar("x%d_%d_%d" % c) for c in cells}
    for v in cells:
        ball = [v]
        for i in range(3):
            for s in (1, -1):
                d = list(v); d[i] += s
                if 0 <= d[i] < N[i]: ball.append(tuple(d))
        m.Add(sum(x[c] for c in ball) <= 1)
    m.Maximize(sum(x.values()))
    for c in cells: m.AddHint(x[c], 1 if c in til else 0)
    sv = cp_model.CpSolver(); sv.parameters.num_search_workers = 1; sv.parameters.max_time_in_seconds = SECS
    t0 = time.time(); st = sv.Solve(m)
    C = sorted(c for c in cells if sv.Value(x[c])) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else []
    assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3 for p, q in itertools.combinations(C, 2))
    vol = N[0] * N[1] * N[2]
    print("box %s: the tiling's best shift has %d; the solver found %d in %.0f s (%s; its own ceiling %.1f); a seventh of the cells %.2f; Theorem 11 allows %d" % (
        arg, len(til), len(C), time.time() - t0, sv.StatusName(st), sv.BestObjectiveBound(), vol / 7, int(vol / 7 + 8.3112)), flush=True)
    json.dump([list(c) for c in C], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rdr11_search-%s.json" % arg.replace(",", "-")), "w"))
