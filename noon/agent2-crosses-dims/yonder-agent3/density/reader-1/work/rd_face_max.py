# Reader, second look: the step "One face" of Theorem 5, attacked.  In a box s x t x (6 or more) take the face z = 1.
# The most of (centres on the face) - (cells with z <= 3 in no cross), by CP-SAT with one worker, straight from
# the definition (a cell is uncovered if neither it nor a neighbour of it in the box is a centre).
# Centres with z >= 5 cover no cell with z <= 3 and only forbid other centres, so four layers of centres are enough.
# usage: rd_face_max.py s t SECONDS
import sys, time
from fractions import Fraction
from ortools.sat.python import cp_model
s, t, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
cells = [(x, y, z) for x in range(1, s + 1) for y in range(1, t + 1) for z in range(1, 5)]
m = cp_model.CpModel()
v = {c: m.NewBoolVar('') for c in cells}
def nbs(c):
    x, y, z = c
    return [e for e in [(x, y, z), (x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)] if e in v]
for i, c in enumerate(cells):
    for d in cells[:i]:
        if abs(c[0] - d[0]) + abs(c[1] - d[1]) + abs(c[2] - d[2]) <= 2:
            m.AddBoolOr([v[c].Not(), v[d].Not()])
u = {}
for c in cells:
    if c[2] <= 4:
        m.Add(sum(v[e] for e in nbs(c)) <= 1)
    if c[2] <= 3:
        u[c] = m.NewBoolVar('')
        m.Add(u[c] + sum(v[e] for e in nbs(c)) >= 1)
m.Maximize(sum(v[c] for c in cells if c[2] == 1) - sum(u.values()))
sv = cp_model.CpSolver(); sv.parameters.num_search_workers = 1; sv.parameters.max_time_in_seconds = secs
t0 = time.time(); st = sv.Solve(m)
C = [c for c in cells if sv.Value(v[c])]
# recount from the definition
assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3 for i, p in enumerate(C) for q in C[:i])
cov = set()
for c in C: cov.update(nbs(c))
UF = sum(1 for c in cells if c[2] <= 3 and c not in cov)
nF = sum(1 for c in C if c[2] == 1)
by = [sum(1 for c in C if c[2] == z) for z in (1, 2, 3, 4)]
K1 = Fraction(257, 3)
print('face %2d x %2d: %s: the most of (centres on the face) - U_F found: %d (solver bound %.0f); centres by layer %s, U_F %d; that is %.3f times s+t; the proof allows K_1(s+t) = %.0f; sec %.0f'
      % (s, t, sv.StatusName(st), nF - UF, sv.BestObjectiveBound(), by, UF, (nF - UF) / (s + t), float(K1 * (s + t)), time.time() - t0), flush=True)
if len(sys.argv) > 4:
    for z in (1, 2, 3, 4):
        print('   layer', z)
        for y in range(t, 0, -1):
            print('    ' + ' '.join('#' if (x, y, z) in C else ('.' if (z > 3 or (x, y, z) in cov) else 'o') for x in range(1, s + 1)))
