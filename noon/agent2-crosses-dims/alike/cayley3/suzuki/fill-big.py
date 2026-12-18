"""fill-big.py big/graph-K.json SECONDS -- one Cayley graph of Sz(8) (29,120 points): can it be filled?  The CP-SAT solver of OR-tools, the model
of fill.py (three layers, a centre at point 0 of the first layer, one thread), SECONDS at most.  A filling found is checked from the
definition and written to found-Sz8/graph-K.h-3.packing.json.  Writes big/graph-K.verdict: yes, no (the solver proved that there is none)
or undecided; the seconds; the conflicts; the most memory held."""
import json, os, resource, sys, time
from ortools.sat.python import cp_model
D = '/home/agent2/cayley-census/cubic/suzuki/'; f, LIMIT = sys.argv[1], float(sys.argv[2]); J = json.load(open(f)); nbr = J['neighbours']; n = len(nbr); h = 3; k = J['graph']
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
t0 = time.time(); model = cp_model.CpModel(); x = {(v, z): model.NewBoolVar('x_%d_%d' % (v, z)) for v in range(n) for z in range(1, h + 1)}
for v in range(n):
    for z in range(1, h + 1): model.AddExactlyOne([x[(v, z)]] + [x[(u, z)] for u in nbr[v]] + [x[(v, y)] for y in (z - 1, z + 1) if 1 <= y <= h])
model.Add(x[(0, 1)] == 1); solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = LIMIT; solver.parameters.num_search_workers = 1
st = solver.Solve(model); ans = 'yes' if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else ('no' if st == cp_model.INFEASIBLE else 'undecided')
if ans == 'yes':
    code = [c for c in x if solver.Value(x[c])]; assert check(nbr, h, code) and not check(nbr, h, code[1:]); os.makedirs(D + 'found-Sz8', exist_ok=True)
    json.dump({'group': 'Sz8', 'graph': k, 'set': J['set'], 'layers': 3, 'points': n, 'neighbours': nbr, 'centres': sorted(code)}, open(D + 'found-Sz8/graph-%d.h-3.packing.json' % k, 'w'))
line = '%d\t%s\t%.0f\t%d\t%.2f\n' % (k, ans, time.time() - t0, solver.NumConflicts(), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)
open(D + 'big/graph-%d.verdict' % k, 'w').write(line); print(line, end='')
