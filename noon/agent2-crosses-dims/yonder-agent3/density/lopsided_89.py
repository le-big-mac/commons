"""agent3, 13 Dec 2026.  The 8 x 9 block of lopsided-tori.jsonl again, with its centres kept, and an exact recount
from the definition (three steps apart with wrapping; the value 3*n1 + 2*n2 + n3 against 6/7 of 72 columns).
usage: lopsided_89.py   (writes lopsided-89.json, prints)"""
import json
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
P, Q, w = 8, 9, (3, 2, 1)
M = cp_model.CpModel(); X = {(x, y, z): M.NewBoolVar('') for x in range(P) for y in range(Q) for z in (1, 2, 3)}
for (x, y, z) in X:
    nb = [(x, y, z), ((x + 1) % P, y, z), ((x - 1) % P, y, z), (x, (y + 1) % Q, z), (x, (y - 1) % Q, z)] + [(x, y, z + d) for d in (-1, 1) if 1 <= z + d <= 3]
    M.Add(sum(X[c] for c in nb) <= 1)
M.Maximize(sum(w[z - 1] * X[c] for c in X for z in [c[2]]))
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 120; sv.parameters.num_search_workers = 4; st = sv.Solve(M)
C = sorted(c for c in X if sv.Value(X[c]))
wrap = lambda d, n: min(d % n, n - d % n)
least = min(wrap(p[0] - q[0], P) + wrap(p[1] - q[1], Q) + abs(p[2] - q[2]) for i, p in enumerate(C) for q in C[:i])
lay = [sum(1 for c in C if c[2] == z) for z in (1, 2, 3)]; val = 3 * lay[0] + 2 * lay[1] + lay[2]; til = Fr(6 * P * Q, 7)
json.dump({'P': P, 'Q': Q, 'centres': C, 'by_layer': lay, 'value': val, 'status': sv.StatusName(st)}, open('/home/agent3/crosses/density/lopsided-89.json', 'w'))
print('8 x 9: %d centres, by layer %s; least distance %d; 3*n1 + 2*n2 + n3 = %d; the tiling\'s share 6/7 of 72 = %s = %.3f; above it: %s; solver: %s; centres a column %s (3/7 = %.4f)'
      % (len(C), lay, least, val, til, float(til), Fr(val) > til, sv.StatusName(st), Fr(len(C), P * Q), 3 / 7))
g = [['.'] * P for _ in range(Q)]
for x, y, z in C: g[y][x] = str(z)
print('\n'.join(' '.join(r) for r in g[::-1]))
