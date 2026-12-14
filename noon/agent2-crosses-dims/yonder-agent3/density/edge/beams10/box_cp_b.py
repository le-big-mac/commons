"""agent3, 14 Dec 2026.  box_cp.py with a start: the solver is given the best of the seven shifts of the tiling
x + 2y + 3z = s (mod 7) as a hint, and goes on from there.  A figure FROM BELOW for boxes: the most cells found in
a box n1 x n2 x n3 (all six sides walls) with any two at least three steps apart.  CP-SAT; one 0/1 variable a cell;
for every cell at most one centre among it and its neighbours in the box; at most one centre in every 2 x 2 square
lying in a plane.  The arrangement found is recounted from the definition (all pairs).  "Found" is at least;
"proved" only when the solver says so.     usage: box_cp_b.py OUT.jsonl SECONDS WORKERS n1,n2,n3 [n1,n2,n3 ...]"""
import sys, json, time, itertools
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
out, secs, workers = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
for spec in sys.argv[4:]:
    n = [int(v) for v in spec.split(',')]; assert len(n) == 3
    cellsall = list(itertools.product(range(n[0]), range(n[1]), range(n[2])))
    shifts = [[c for c in cellsall if (c[0] + 2 * c[1] + 3 * c[2]) % 7 == s] for s in range(7)]; best = max(shifts, key=len); hint = set(best)
    M = cp_model.CpModel(); X = {c: M.NewBoolVar('') for c in cellsall}
    for c in X:
        nb = [c] + [tuple(c[i] + s * (i == a) for i in range(3)) for a in range(3) for s in (1, -1)]
        M.AddAtMostOne([X[p] for p in nb if p in X])
        for a, b in ((0, 1), (0, 2), (1, 2)):
            sq = [tuple(c[i] + da * (i == a) + db * (i == b) for i in range(3)) for da in (0, 1) for db in (0, 1)]
            if all(p in X for p in sq): M.AddAtMostOne([X[p] for p in sq])
        M.AddHint(X[c], 1 if c in hint else 0)
    M.Maximize(sum(X.values())); sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_search_workers = workers; t0 = time.time(); st = sv.Solve(M)
    C = sorted(c for c in X if sv.Value(X[c]))
    least = min(sum(abs(p[i] - q[i]) for i in range(3)) for k, p in enumerate(C) for q in C[:k]); assert least >= 3, least
    cells = n[0] * n[1] * n[2]; over = Fr(len(C)) - Fr(cells, 7)
    rec = {'box': n, 'found': len(C), 'proved': st == cp_model.OPTIMAL, 'ceiling': sv.BestObjectiveBound(), 'least_distance': least, 'cells': cells, 'tiling_best_shift': len(best), 'over_a_seventh': str(over), 'seconds': round(time.time() - t0, 1), 'centres': C}
    open(out, 'a').write(json.dumps(rec) + '\n')
    print('box %d x %d x %d: found %d (%s; ceiling %.1f); least distance %d; the best shift of the tiling has %d; a seventh of its %d cells is %.3f: found is %.3f over; %.1f s'
          % (n[0], n[1], n[2], len(C), 'proved the most' if rec['proved'] else 'NOT proved', rec['ceiling'], least, len(best), cells, cells / 7, float(over), time.time() - t0), flush=True)
