# at4-search.py ZIP [SECONDS] : the census of arc-transitive graphs with four neighbours at every point, up to 640 points (Potocnik, Spiga
# and Verret), as exported in sparse6 codes: which of them have a perfect packing of crosses in 3, 4 or 5 layers?  The number of points
# must be a multiple of 23, 29 or 110 (the layer counts); for three layers the graph must also have the three numbers -1, -1 + sqrt 2,
# -1 - sqrt 2 among its eigenvalues (the four classes are an equitable partition).  What passes these is searched by a mixed-integer
# program (scipy's HiGHS) with a time limit, and a packing found is checked from the definition.  The zip is DATA: read, never run.
import sys, zipfile, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
ZIP = sys.argv[1]; LIMIT = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
def sparse6(s):
    s = s.strip(); assert s[0] == ':'; b = [ord(c) - 63 for c in s[1:]]
    if b[0] <= 62: n = b[0]; data = b[1:]
    else: assert b[1] <= 62; n = (b[1] << 12) | (b[2] << 6) | b[3]; data = b[4:]
    k = max(1, (n - 1).bit_length()); bits = [(x >> i) & 1 for x in data for i in (5, 4, 3, 2, 1, 0)]
    v = 0; nbr = [[] for _ in range(n)]; i = 0
    while i + 1 + k <= len(bits):
        bb = bits[i]; x = 0
        for t in bits[i + 1:i + 1 + k]: x = (x << 1) | t
        i += 1 + k
        if bb: v += 1
        if v >= n: break
        if x > v: v = x
        else: nbr[x].append(v); nbr[v].append(x)
    return nbr
def program(nbr, h, limit):
    n = len(nbr); idx = lambda v, z: v * h + (z - 1); rows = []; cols = []
    for v in range(n):
        for z in range(1, h + 1):
            r = idx(v, z)
            for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h]: rows.append(r); cols.append(idx(*c))
    A = coo_matrix((np.ones(len(rows)), (rows, cols)), shape=(n * h, n * h)).tocsr()
    lb = np.zeros(n * h); ub = np.ones(n * h)
    res = milp(np.zeros(n * h), constraints=LinearConstraint(A, 1, 1), integrality=np.ones(n * h), bounds=Bounds(lb, ub), options={'time_limit': limit})
    if res.status == 0: return 'yes', [(v, z) for v in range(n) for z in range(1, h + 1) if res.x[idx(v, z)] > 0.5]
    return ('no' if res.status == 2 else 'undecided'), None
def check(nbr, h, code):
    code = set(code)
    return all(sum(1 for c in [(v, z)] + [(u, z) for u in nbr[v]] + [(v, y) for y in (z - 1, z + 1) if 1 <= y <= h] if c in code) == 1 for v in range(len(nbr)) for z in range(1, h + 1))
z = zipfile.ZipFile(ZIP); G = {}
for name in z.namelist():
    nbr = sparse6(z.read(name).decode('ascii')); assert all(len(r) == 4 and len(set(r)) == 4 and v not in r for v, r in enumerate(nbr)), name
    G[name] = nbr
sizes = sorted(set(len(g) for g in G.values())); print('%d graphs read, every point with four different neighbours; sizes from %d to %d' % (len(G), sizes[0], sizes[-1]), flush=True)
for h, d in ((3, 23), (4, 29), (5, 110)):
    cand = sorted((len(g), name) for name, g in G.items() if len(g) % d == 0); passed = []; t0 = time.time(); res = {'yes': [], 'no': [], 'undecided': []}
    for n, name in cand:
        nbr = G[name]
        if h == 3:
            A = np.zeros((n, n))
            for v, r in enumerate(nbr): A[v, r] = 1
            ev = np.linalg.eigvalsh(A)
            if not all(np.min(np.abs(ev - x)) < 1e-6 for x in (-1.0, -1 + 2 ** 0.5, -1 - 2 ** 0.5)): continue
        passed.append((n, name))
    for n, name in passed:
        ans, code = program(G[name], h, LIMIT)
        if ans == 'yes': assert check(G[name], h, code)
        res[ans].append((n, name)); print('   %d layers, %s on %d points: %s' % (h, name, n, {'yes': 'A PERFECT PACKING (checked from the definition)', 'no': 'none', 'undecided': 'not decided in the time'}[ans]), flush=True)
    print('%d layers: %d graphs with a number of points that is a multiple of %d (sizes %s)%s; searched: %d; with a perfect packing: %d %s; none: %d; not decided: %d (%.0f s)' % (
          h, len(cand), d, sorted(set(n for n, _ in cand)), '; %d pass the eigenvalue test' % len(passed) if h == 3 else '', len(passed), len(res['yes']), res['yes'], len(res['no']), len(res['undecided']), time.time() - t0), flush=True)
