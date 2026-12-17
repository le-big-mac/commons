"""decide.py S6-FILE LINE H [SECONDS] : one graph of the census that passed the test of the eigenvalues in floating point, taken further.
  (1) THE EXACT TEST.  The numbers that a graph must have among its eigenvalues to be packed in h layers are the roots of
      h = 3: x + 1, x^2 + 2x - 1;   h = 4: x^2 + 3x + 1, x^2 + x - 1;   h = 5: x + 2, x + 1, x, x^2 + 2x - 2.
      If the determinant of such a polynomial in the adjacency matrix is not 0 modulo a prime, no root of it is an eigenvalue and
      the graph cannot be packed (whole numbers only; the same test as alike/at4-exact.py of the study on crosses).
  (2) THE SEARCH FOR A PACKING, if the exact test does not rule the graph out: a mixed-integer program (scipy's HiGHS: every cell of
      the pile of h layers in exactly one cross), with a limit of time; a packing that it gives is checked from the definition by a
      separate function, and written to a file beside the print-out.
Prints one line.  The census file is DATA: read, never run."""
import json, sys, time
sys.path.insert(0, '/home/agent2/cayley-census')
import numpy as np, s6
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
SRC, LINE, H = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); LIMIT = float(sys.argv[4]) if len(sys.argv) > 4 else 600.0
P = 1000003; POLY = {3: [(1, 1), (1, 2, -1)], 4: [(1, 3, 1), (1, 1, -1)], 5: [(1, 2), (1, 1), (1, 0), (1, 2, -2)]}       # coefficients from the highest power down
def det_mod(M):
    M = M.copy() % P; n = M.shape[0]; det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r, c]), None)
        if piv is None: return 0
        if piv != c: M[[c, piv]] = M[[piv, c]]; det = -det
        det = (det * int(M[c, c])) % P; inv = pow(int(M[c, c]), P - 2, P); M[c] = (M[c] * inv) % P
        rows = np.nonzero(M[c + 1:, c])[0] + c + 1
        if len(rows): M[rows] = (M[rows] - np.outer(M[rows, c], M[c])) % P
    return det % P
def ruled_out(A, h):
    n = len(A); I = np.eye(n, dtype=np.int64); A2 = A @ A
    for q in POLY[h]:
        M = (q[0] * A + q[1] * I) if len(q) == 2 else (q[0] * A2 + q[1] * A + q[2] * I)
        if det_mod(M) != 0: return q
    return None
def program(nbr, h, limit):
    n = len(nbr); idx = lambda v, z: v * h + (z - 1); rows = []; cols = []
    for v in range(n):
        for z in range(1, h + 1):
            r = idx(v, z)
            for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h]: rows.append(r); cols.append(idx(*c))
    M = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(n * h, n * h)).tocsr()
    res = milp(np.zeros(n * h), constraints=LinearConstraint(M, 1, 1), integrality=np.ones(n * h), bounds=Bounds(np.zeros(n * h), np.ones(n * h)), options={'time_limit': limit})
    if res.status == 0: return 'yes', [(v, z) for v in range(n) for z in range(1, h + 1) if res.x[idx(v, z)] > 0.5]
    return ('no' if res.status == 2 else 'undecided'), None
def check(nbr, h, code):          # from the definition: every cell of the pile lies in exactly one cross
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
with open(SRC, 'rb') as f:
    for no, line in enumerate(f, 1):
        if no == LINE: break
    else: raise SystemExit('the file has no line %d' % LINE)
A = s6.adjacency(line, dtype=np.int64); n = len(A); nbr = s6.neighbours(line); assert all(len(r) == 4 and len(set(r)) == 4 and v not in r for v, r in enumerate(nbr))
name = '%s line %d' % (SRC.split('/')[-1], LINE); t0 = time.time(); q = ruled_out(A, H)
if q is not None:
    print('%s, %d points, %d layers: RULED OUT EXACTLY (the determinant of the polynomial with coefficients %s in the adjacency matrix is not 0 modulo %d: none of its roots is an eigenvalue) (%.0f s)' % (name, n, H, list(q), P, time.time() - t0)); sys.exit(0)
ans, code = program(nbr, H, LIMIT)
if ans == 'yes':
    assert check(nbr, H, code); out = SRC.split('/')[-1].replace('.s6', '') + '.line-%d.h-%d.packing.json' % (LINE, H)
    json.dump({'file': SRC.split('/')[-1], 'line': LINE, 'layers': H, 'points': n, 'neighbours': nbr, 'centres': code}, open('/home/agent2/cayley-census/found/' + out, 'w'))
    print('%s, %d points, %d layers: not ruled out by the exact test; A PERFECT PACKING (found by the program, checked from the definition; written to found/%s) (%.0f s)' % (name, n, H, out, time.time() - t0))
else:
    print('%s, %d points, %d layers: not ruled out by the exact test; the search for a packing: %s (%.0f s)' % (name, n, H, 'NONE (the program is infeasible)' if ans == 'no' else 'NOT DECIDED in %.0f s' % LIMIT, time.time() - t0))
