# Reader, second look: a beam: m by n columns, the third direction wrapped with period L (so: an arrangement of the
# infinite beam m x n x Z that repeats with period L).  The most centres in one period, CP-SAT with one worker.
# If this is more than m*n*L/7, boxes m x n x h hold more than mnh/7 by an amount that grows with h.
# usage: rd_beam.py m n L SECONDS [show]
import sys, time
from fractions import Fraction
from ortools.sat.python import cp_model
m_, n_, L, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
assert L >= 3
cells = [(x, y, z) for x in range(m_) for y in range(n_) for z in range(L)]
def dist(p, q):
    dz = abs(p[2] - q[2]); dz = min(dz, L - dz)
    return abs(p[0] - q[0]) + abs(p[1] - q[1]) + dz
M = cp_model.CpModel()
v = {c: M.NewBoolVar('') for c in cells}
for i, c in enumerate(cells):
    for d in cells[:i]:
        if dist(c, d) <= 2:
            M.AddBoolOr([v[c].Not(), v[d].Not()])
for (x, y, z) in cells:
    nb = [(x, y, z), (x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, (z + 1) % L), (x, y, (z - 1) % L)]
    M.Add(sum(v[c] for c in set(nb) if c in v) <= 1)
M.Maximize(sum(v.values()))
s = cp_model.CpSolver(); s.parameters.num_search_workers = 1; s.parameters.max_time_in_seconds = secs
t0 = time.time(); st = s.Solve(M)
C = sorted(c for c in cells if s.Value(v[c]))
least = min(dist(p, q) for i, p in enumerate(C) for q in C[:i])
lim = Fraction(m_ * n_ * L, 7)
print('beam %d x %d, period %d: %s: centres %d (least distance %d with wrapping along the beam), solver bound %.0f; a seventh of the cells = %s = %.2f: %s; a unit of length: %.4f against %.4f; sec %.0f'
      % (m_, n_, L, s.StatusName(st), len(C), least, s.BestObjectiveBound(), lim, float(lim), 'MORE THAN A SEVENTH' if len(C) > lim else 'not more', len(C) / L, m_ * n_ / 7, time.time() - t0), flush=True)
if len(sys.argv) > 5:
    print('centres (x, y, z):', C)
