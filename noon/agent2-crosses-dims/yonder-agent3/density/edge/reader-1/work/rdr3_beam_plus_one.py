# Reader, third look: a sharper attempt on Theorem 8 for beams that repeat: starting from the tiling (given to the
# solver as a hint), is there an arrangement of the beam MA by MB with period P that has ONE centre more than a
# seventh of the cells allows (TARGET centres)?  CP-SAT, one worker.  FEASIBLE would break the theorem (for MA >= 8,
# MB >= 10); INFEASIBLE proves there is none with this period; UNKNOWN says nothing.
# usage: python -I -B rdr3_beam_plus_one.py SECONDS MA MB P TARGET
import sys
from ortools.sat.python import cp_model
SECONDS = float(sys.argv[1]); MA, MB, P, TARGET = (int(a) for a in sys.argv[2:6])
model = cp_model.CpModel(); X = {}
for x in range(1, MA + 1):
    for y in range(1, MB + 1):
        for z in range(P):
            X[(x, y, z)] = model.NewBoolVar("")
for c in X:
    nb = set([c] + [(c[0] + d[0], c[1] + d[1], (c[2] + d[2]) % P) for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))])
    model.Add(sum(X[q] for q in nb if q in X) <= 1)
model.Add(sum(X.values()) >= TARGET)
if P % 7 == 0:
    for c in X: model.AddHint(X[c], 1 if (c[0] + 2 * c[1] + 3 * c[2]) % 7 == 0 else 0)
solver = cp_model.CpSolver(); solver.parameters.num_workers = 1; solver.parameters.max_time_in_seconds = SECONDS
st = solver.Solve(model)
n = sum(solver.Value(v) for v in X.values()) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
print("beam %d by %d, period %d (a seventh of the cells: %.3f): is there an arrangement with %d centres?  %s%s" % (MA, MB, P, MA * MB * P / 7.0, TARGET, solver.StatusName(st), "" if n is None else " (%d centres)" % n), flush=True)
