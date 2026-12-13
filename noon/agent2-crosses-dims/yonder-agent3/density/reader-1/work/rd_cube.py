# Reader: the most cells of a cube of side n that are pairwise three or more steps apart (CP-SAT, one worker).
# usage: rd_cube.py n SECONDS
import sys, time
from ortools.sat.python import cp_model
n = int(sys.argv[1]); secs = float(sys.argv[2])
cells = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
m = cp_model.CpModel()
v = {c: m.NewBoolVar('') for c in cells}
for i, c in enumerate(cells):
    for d in cells[:i]:
        if abs(c[0] - d[0]) + abs(c[1] - d[1]) + abs(c[2] - d[2]) <= 2:
            m.AddBoolOr([v[c].Not(), v[d].Not()])
for (x, y, z) in cells:   # implied: a cell and its neighbours in the cube hold at most one chosen cell
    nb = [(x, y, z), (x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)]
    m.Add(sum(v[c] for c in nb if c in v) <= 1)
m.Maximize(sum(v.values()))
s = cp_model.CpSolver(); s.parameters.num_search_workers = 1; s.parameters.max_time_in_seconds = secs
t0 = time.time(); st = s.Solve(m)
C = [c for c in cells if s.Value(v[c])]
least = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) for i, p in enumerate(C) for q in C[:i])
print('cube of side', n, ':', s.StatusName(st), 'found', len(C), '(least distance %d)' % least, 'solver bound', s.BestObjectiveBound(), 'cells/7 =', round(n ** 3 / 7, 2), 'sec %.1f' % (time.time() - t0), flush=True)
