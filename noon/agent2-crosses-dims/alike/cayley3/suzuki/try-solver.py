"""try-solver.py PACKING.json SECONDS -- before the sheet on Sz(8) is sealed: how long, and with how much memory, does the CP-SAT solver
take on a graph of about the size of the Cayley graphs of Sz(8) (29,120 points) that is NOT one of them?  The graph is read from a kept
packing's file (its list of neighbours; the kept centres are not given to the solver).  The model is fill.py's: three layers, a centre at
point 0 of the first layer, one thread.  Prints the answer, the seconds and the most memory held."""
import json, lzma, resource, sys, time
from ortools.sat.python import cp_model
f, LIMIT = sys.argv[1], float(sys.argv[2])
J = json.load(lzma.open(f, 'rt') if f.endswith('.xz') else open(f)); nbr = J['neighbours']; n = len(nbr); h = 3
assert all(len(set(x)) == 3 and v not in x for v, x in enumerate(nbr))
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
t0 = time.time(); model = cp_model.CpModel(); x = {(v, z): model.NewBoolVar('x_%d_%d' % (v, z)) for v in range(n) for z in range(1, h + 1)}
for v in range(n):
    for z in range(1, h + 1): model.AddExactlyOne([x[(v, z)]] + [x[(u, z)] for u in nbr[v]] + [x[(v, y)] for y in (z - 1, z + 1) if 1 <= y <= h])
model.Add(x[(0, 1)] == 1); solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = LIMIT; solver.parameters.num_search_workers = 1
st = solver.Solve(model); ans = 'A PERFECT PACKING' if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else ('NONE' if st == cp_model.INFEASIBLE else 'NOT DECIDED')
if ans == 'A PERFECT PACKING': assert check(nbr, h, [c for c in x if solver.Value(x[c])])
print('%s: %d points; the solver: %s after %.0f s (limit %.0f s), %d conflicts; the most memory held: %.2f GB' % (f.split('/')[-1], n, ans, time.time() - t0, LIMIT, solver.NumConflicts(), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6))
