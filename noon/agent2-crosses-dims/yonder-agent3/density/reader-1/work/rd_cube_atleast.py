# Reader: is there a set of T cells of the cube of side n, pairwise three or more steps apart?  (CP-SAT, one worker)
# usage: rd_cube_atleast.py n T SECONDS
import sys, time
from ortools.sat.python import cp_model
n, T, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
cells = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
m = cp_model.CpModel()
v = {c: m.NewBoolVar('') for c in cells}
for i, c in enumerate(cells):
    for d in cells[:i]:
        if abs(c[0] - d[0]) + abs(c[1] - d[1]) + abs(c[2] - d[2]) <= 2:
            m.AddBoolOr([v[c].Not(), v[d].Not()])
for (x, y, z) in cells:
    nb = [(x, y, z), (x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)]
    m.Add(sum(v[c] for c in nb if c in v) <= 1)
m.Add(sum(v.values()) >= T)
s = cp_model.CpSolver(); s.parameters.num_search_workers = 1; s.parameters.max_time_in_seconds = secs
t0 = time.time(); st = s.Solve(m)
print('cube of side', n, ': a set of', T, 'cells three steps apart:', s.StatusName(st), '(INFEASIBLE = there is none) sec %.0f' % (time.time() - t0), flush=True)
