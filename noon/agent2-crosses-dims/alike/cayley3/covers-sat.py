"""cubic/covers-sat.py N INDEX SECONDS FILE... : does the graph of each filling's file COVER the graph Z = CVT[N, INDEX] of the census of graphs
with three neighbours and all points alike?  The same question as covers-target.py, asked of the CP-SAT solver instead of my search
by maps (which is slow on some large graphs): a variable for every pair (point y of the graph, point c of Z); every y has exactly
one image; and if y goes to c, then for each of the three neighbours c' of c exactly one neighbour of y goes to c'.  Point 0 goes
to Z's point 0 (Z has all points alike).  A map that the solver finds is CHECKED from the definition of a covering (the three
neighbours of every point go onto the three neighbours of its image, and every point of Z is reached); "does NOT cover" is the
solver's word that there is none (infeasible); GAVE UP is said when the time is spent.  One thread a graph."""
import json, os, sys, time
sys.path.insert(0, '/home/agent2/crosses-dims/groups'); import importlib; cr = importlib.import_module('census-read')
from ortools.sat.python import cp_model
TN, TI, LIMIT = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); DD = '/home/agent2/crosses-dims-data/cvt-census/'; TABLE = DD + ('main_Graph.txt' if os.path.exists(DD + 'main_Graph.txt') else 'main_Graph.first120MB.txt')
C = None
for n, idx, cay, g, nb in cr.rows(TABLE):
    if (n, idx) == (TN, TI): C = nb
    if n > TN: break
assert C is not None; m = len(C)
for f in sys.argv[4:]:
    g = json.load(open(f)); X = g['neighbours']; n = len(X); t0 = time.time()
    if n % m: print('%s line %d (%d points): does NOT cover CVT[%d,%d] (its number of points is no multiple of %d)' % (g['file'], g['line'], n, TN, TI, m), flush=True); continue
    model = cp_model.CpModel(); x = [[model.NewBoolVar('') for c in range(m)] for y in range(n)]
    for y in range(n):
        model.AddExactlyOne(x[y])
        for c in range(m):
            for c2 in C[c]: model.Add(sum(x[u][c2] for u in X[y]) == 1).OnlyEnforceIf(x[y][c])
    model.Add(x[0][0] == 1); solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = LIMIT; solver.parameters.num_search_workers = 1
    st = solver.Solve(model)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        img = [next(c for c in range(m) if solver.Value(x[y][c])) for y in range(n)]
        assert all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(m))
        word = 'covers CVT[%d,%d]' % (TN, TI)
    elif st == cp_model.INFEASIBLE: word = 'does NOT cover CVT[%d,%d]' % (TN, TI)
    else: word = 'GAVE UP CVT[%d,%d]' % (TN, TI)
    print('%s line %d (%d points): %s (the solver, %.0f s)' % (g['file'], g['line'], n, word, time.time() - t0), flush=True)
