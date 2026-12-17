"""cubic/beyond/test-graph.py FILE [SECONDS] : can the graph of a json file (key "neighbours": three at every point) be filled with crosses in
three layers?  Three ways, each printed: (T) the test of the eigenvalues in floating point (the distance of -1, -1 + sqrt 2 and
-1 - sqrt 2 from the nearest eigenvalue, and how many eigenvalues lie within a millionth of each); (C) a covering map onto the
Coxeter graph by the C search with a larger table (beyond/covers-big: covers-small.c with MAXN raised, nothing else changed), the
map checked from the definition and a filling of the Coxeter graph pulled back and checked; (S) the CP-SAT solver with a centre at
point 0 of the first layer or, since that point may be of any colour, of the middle layer, SECONDS each (default 600); a filling
is checked from the definition.  One thread.  The first argument is DATA of my own making."""
import itertools, json, subprocess, sys, time
import numpy as np
from ortools.sat.python import cp_model
H = '/home/agent2/cayley-census/cubic/'; FILE = sys.argv[1]; LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 else 600.0
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
g = json.load(open(FILE)); X = g['neighbours']; n = len(X); assert all(len(set(r)) == 3 and v not in r for v, r in enumerate(X)) and all(v in X[u] for v, r in enumerate(X) for u in r)
name = FILE.split('/')[-1]; print('%s: %d points (a multiple of 14: %s; of 336: %s)' % (name, n, n % 14 == 0, n % 336 == 0), flush=True)
# (T)
t0 = time.time(); A = np.zeros((n, n));
for v, r in enumerate(X): A[v, r] = 1.0
ev = np.linalg.eigvalsh(A); del A
for label, x in (('-1', -1.0), ('-1 + sqrt 2', -1.0 + 2 ** 0.5), ('-1 - sqrt 2', -1.0 - 2 ** 0.5)):
    print('(T) %s: the nearest eigenvalue is %.1e away; eigenvalues within a millionth: %d' % (label, float(np.min(np.abs(ev - x))), int(np.sum(np.abs(ev - x) < 1e-6))), flush=True)
print('(T) took %.0f s' % (time.time() - t0), flush=True)
# (C)
LINES = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)]
T = [t for t in itertools.combinations(range(7), 3) if t not in {tuple(sorted(l)) for l in LINES}]
C = [[j for j, u in enumerate(T) if not set(t) & set(u)] for t in T]
fill = None
for B in itertools.combinations(range(28), 4):
    near = [set(C[b]) | {b} for b in B]
    if len(set().union(*near)) != 16: continue
    rest = [v for v in range(28) if not any(v in s for s in near)]; pairs = sorted({tuple(sorted((v, u))) for v in rest for u in C[v] if u in rest})
    if len(pairs) != 6 or len({x for p in pairs for x in p}) != 12: continue
    for bits in itertools.product((0, 1), repeat=6):
        code = [(p[b], 1) for p, b in zip(pairs, bits)] + [(v, 2) for v in B] + [(p[1 - b], 3) for p, b in zip(pairs, bits)]
        if check(C, 3, code): fill = dict(code); break
    if fill: break
assert fill
t0 = time.time(); p = subprocess.run([H + 'beyond/covers-big', '50000000'], input='%d\n%s\n%d\n%s\n' % (28, ' '.join(str(u) for x in C for u in x), n, ' '.join(str(u) for x in X for u in x)), capture_output=True, text=True); assert p.returncode == 0, (p.returncode, p.stderr[-200:])
ans = p.stdout.split()
if ans[0] == 'COVERS':
    img = [int(x) for x in ans[2:]]; assert len(img) == n and all(sorted(img[u] for u in X[v]) == sorted(C[img[v]]) for v in range(n)) and set(img) == set(range(28))
    code = sorted((v, fill[img[v]]) for v in range(n) if img[v] in fill); ok = check(X, 3, code); assert ok and not check(X, 3, code[1:])
    print('(C) COVERS the Coxeter graph (choices tried: %s; the map checked from the definition); the filling pulled back (%d centres) is A PERFECT PACKING by the definition, and with one centre taken away it is not (%.0f s)' % (ans[1], len(code), time.time() - t0), flush=True)
    json.dump({'file': name, 'layers': 3, 'points': n, 'neighbours': X, 'centres': code, 'found by': 'a covering map onto the Coxeter graph'}, open(FILE.replace('.json', '.by-cover.h-3.packing.json'), 'w'))
else: print('(C) %s (choices tried: %s; %.0f s)' % ('does NOT cover the Coxeter graph' if ans[0] == 'NONE' else 'the covering search GAVE UP', ans[1], time.time() - t0), flush=True)
# (S)
for start, word in (((0, 1), 'a centre at point 0 of the first layer'), ((0, 2), 'a centre at point 0 of the middle layer')):
    t0 = time.time(); model = cp_model.CpModel(); x = {(v, z): model.NewBoolVar('x_%d_%d' % (v, z)) for v in range(n) for z in (1, 2, 3)}
    for v in range(n):
        for z in (1, 2, 3): model.AddExactlyOne([x[(v, z)]] + [x[(u, z)] for u in X[v]] + [x[(v, y)] for y in (z - 1, z + 1) if 1 <= y <= 3])
    model.Add(x[start] == 1); solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = LIMIT; solver.parameters.num_search_workers = 1
    st = solver.Solve(model)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        code = sorted(c for c in x if solver.Value(x[c])); assert check(X, 3, code) and not check(X, 3, code[1:])
        print('(S) with %s: A PERFECT PACKING (%d centres; checked from the definition; a spoiled copy fails) (%.0f s)' % (word, len(code), time.time() - t0), flush=True)
        json.dump({'file': name, 'layers': 3, 'points': n, 'neighbours': X, 'centres': code, 'found by': 'the CP-SAT solver'}, open(FILE.replace('.json', '.by-solver.h-3.packing.json'), 'w')); break
    print('(S) with %s: %s (%d conflicts; %.0f s)' % (word, 'NONE (the solver says infeasible)' if st == cp_model.INFEASIBLE else 'NOT DECIDED in the time', solver.NumConflicts(), time.time() - t0), flush=True)
