"""agent3, 12 Dec 2026.  On every torus L1 x L2 with 5 <= L1 <= L2 <= LMAX: the most cells of a slab of H layers (the torus
wrapped both ways, two free faces), any two at least three steps apart; against the tiling's share H*L1*L2/7.
CP-SAT, "at most one" for the centres that could cover each cell of the slab and of the layers just outside, and for
every 2 x 2 square in a plane.  Every arrangement returned is checked again by its distances.  Appends to OUT.jsonl.
usage: tori.py OUT.jsonl H LMAX SECONDS [WORKERS]"""
import sys, json, time, itertools
from ortools.sat.python import cp_model
out = sys.argv[1]; H = int(sys.argv[2]); LMAX = int(sys.argv[3]); limit = float(sys.argv[4]); workers = int(sys.argv[5]) if len(sys.argv) > 5 else 4
def solve(L1, L2):
    M = cp_model.CpModel(); V = {(i, j, k): M.NewBoolVar('c%d_%d_%d' % (i, j, k)) for i, j, k in itertools.product(range(L1), range(L2), range(H))}
    cell = lambda i, j, k: V[(i % L1, j % L2, k)] if 0 <= k < H else None; seen = set()
    def most_one(vs):
        vs = [v for v in vs if v is not None]; key = tuple(sorted(v.Index() for v in vs))
        if len(vs) > 1 and key not in seen: seen.add(key); M.AddAtMostOne(vs)
    for a, b in itertools.product(range(L1), range(L2)):
        for c in range(-1, H + 1): most_one([cell(a, b, c), cell(a - 1, b, c), cell(a + 1, b, c), cell(a, b - 1, c), cell(a, b + 1, c), cell(a, b, c - 1), cell(a, b, c + 1)])
    for i, j, k in itertools.product(range(L1), range(L2), range(H)):
        most_one([cell(i, j, k), cell(i + 1, j, k), cell(i, j + 1, k), cell(i + 1, j + 1, k)])
        if k + 1 < H: most_one([cell(i, j, k), cell(i + 1, j, k), cell(i, j, k + 1), cell(i + 1, j, k + 1)]); most_one([cell(i, j, k), cell(i, j + 1, k), cell(i, j, k + 1), cell(i, j + 1, k + 1)])
    M.Maximize(sum(V.values())); S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = limit; S.parameters.num_search_workers = workers
    t0 = time.time(); st = S.Solve(M); pts = [p for p, v in V.items() if S.Value(v)] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else []
    t1 = lambda u, v: min((u - v) % L1, (v - u) % L1); t2 = lambda u, v: min((u - v) % L2, (v - u) % L2)
    assert all(t1(p[0], q[0]) + t2(p[1], q[1]) + abs(p[2] - q[2]) >= 3 for n_, p in enumerate(pts) for q in pts[n_ + 1:])
    return len(pts), st == cp_model.OPTIMAL, S.BestObjectiveBound(), [sum(1 for p in pts if p[2] == z) for z in range(H)], time.time() - t0, pts
best = None
for L1 in range(5, LMAX + 1):
    for L2 in range(L1, LMAX + 1):
        k, proved, bound, lay, sec, pts = solve(L1, L2); cols = L1 * L2; share = H * cols / 7; above = k > share + 1e-9
        rec = {'H': H, 'torus': [L1, L2], 'found': k, 'proved': proved, 'bound': bound, 'columns': cols, 'share': share, 'above_the_share': above, 'surplus_a_column': k / cols - H / 7, 'by_layer': lay, 'seconds': round(sec, 1), 'centres': pts}
        open(out, 'a').write(json.dumps(rec) + '\n')
        if best is None or rec['surplus_a_column'] > best['surplus_a_column']: best = rec
        print('h %d, torus %2d x %2d: %s %3d %s  the share %.2f  %s  a column: %+.4f  by layer %s  %.0f s' % (H, L1, L2, 'most' if proved else 'at least', k, 'proved' if proved else '(not proved; ceiling %d)' % round(bound), share, 'ABOVE' if above else 'not above', rec['surplus_a_column'], lay, sec), flush=True)
print('h %d: the best torus: %d x %d, %d centres (%s), %+.4f a column above the tiling\'s %d/7' % (H, best['torus'][0], best['torus'][1], best['found'], 'proved the most' if best['proved'] else 'found', best['surplus_a_column'], H), flush=True)
