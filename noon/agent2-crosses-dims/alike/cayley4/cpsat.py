"""cpsat.py S6-FILE LINE H [SECONDS] [WORKERS] [nofix] : the search for a packing given to a solver of another kind (OR-tools' CP-SAT, a solver that
learns from conflicts): a yes/no unknown for every cell of the pile (is it a centre), and for every cell the rule that exactly one of
the cells of its cross-shaped neighbourhood is a centre.  Exhaustive when the solver says INFEASIBLE.  A packing that it gives is
checked from the definition.  As in cover-census.py one centre is put at point 0 of the first layer (the census's graphs have all
points alike), unless "nofix" is said.  The census file is DATA: read, never run."""
import json, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import s6
from ortools.sat.python import cp_model
SRC, LINE, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); LIMIT = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0; WORKERS = int(sys.argv[5]) if len(sys.argv) > 5 else 1; FIX = not (len(sys.argv) > 6 and sys.argv[6] == 'nofix')
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
with open(SRC, 'rb') as f:
    for no, line in enumerate(f, 1):
        if no == LINE: break
    else: raise SystemExit('the file has no line %d' % LINE)
nbr = s6.neighbours(line); n = len(nbr); t0 = time.time(); model = cp_model.CpModel(); x = {(v, z): model.NewBoolVar('x_%d_%d' % (v, z)) for v in range(n) for z in range(1, H + 1)}
for v in range(n):
    for z in range(1, H + 1): model.AddExactlyOne([x[(v, z)]] + [x[(u, z)] for u in nbr[v]] + [x[(v, y)] for y in (z - 1, z + 1) if 1 <= y <= H])
if FIX: model.Add(x[(0, 1)] == 1)
solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = LIMIT; solver.parameters.num_search_workers = WORKERS
st = solver.Solve(model); name = '%s line %d, %d points, %d layers' % (SRC.split('/')[-1], LINE, n, H)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    code = [c for c in x if solver.Value(x[c])]; assert check(nbr, H, code); out = SRC.split('/')[-1].replace('.s6', '') + '.line-%d.h-%d.packing.json' % (LINE, H)
    json.dump({'file': SRC.split('/')[-1], 'line': LINE, 'layers': H, 'points': n, 'neighbours': nbr, 'centres': sorted(code)}, open('/home/agent2/cayley-census/found/' + out, 'w'))
    print('%s: A PERFECT PACKING by the CP-SAT solver, checked from the definition; written to found/%s (%.0f s)' % (name, out, time.time() - t0), flush=True)
elif st == cp_model.INFEASIBLE: print('%s: NONE by the CP-SAT solver (infeasible%s; %d conflicts, %d branches) (%.0f s)' % (name, ', with a centre put at point 0 of the first layer' if FIX else '', solver.NumConflicts(), solver.NumBranches(), time.time() - t0), flush=True)
else: print('%s: NOT DECIDED by the CP-SAT solver in %.0f s (%s; %d conflicts)' % (name, LIMIT, solver.StatusName(st), solver.NumConflicts()), flush=True)
