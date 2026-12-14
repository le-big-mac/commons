"""agent3, 13 Dec 2026.  A test of the whole reckoning for the edge bound on arrangements in boxes (home only).

Claim to be tried: for a box m x n x h, every side 6 or more, and cells C pairwise three steps apart,
      7|C| - mnh  <=  (the sum over the 12 edges and over the positions j along each of L(corner beam at j))  +  K0,
K0 a fixed number (not worked out).  So the GAP = (7|C| - mnh) - (that sum) must stay below one fixed number, however
large the box.  L is computed as in edge_check.py (with the table's scale), from the box itself: for an edge where
faces A and B meet, a cell's x is its distance from face B (1 = on it), z its distance from face A, t runs along
the edge; the corner beam at position j is the centres with x, z <= 4 in slices j, j+1, j+2.
Arrangements tried: the tiling in all seven shifts; cells picked at random (greedy) from several seeds; the cubes
of 12 December (sides 6, 7, 8); the reader's beam of 6 by 6 columns laid out as boxes 6 x 6 x 52 and 6 x 6 x 104.
usage: edge_box_test.py TABLE.json"""
import sys, json, random, itertools
from fractions import Fraction as Fr
J = json.load(open(sys.argv[1])); SC = J.get('scale', 1); G = J['G']; LAM = J['Lambda']
K = lambda cells: json.dumps(sorted([list(c) for c in cells])); w = {1: 7, 2: 7, 3: 6, 4: 1}
def side(c):
    mid = [p for p in c if p[1] == 1]
    W1 = sum(w[z] for (x, t, z) in mid if x == 1); W2 = sum(w[z] for (x, t, z) in mid if x == 2); n1 = sum(1 for (x, t, z) in mid if x == 1 and z <= 3)
    v1 = sum(w[z] for (x, t, z) in c if x <= 3); v2 = sum(w[z] for (x, t, z) in c if x >= 2)
    return SC * (42 * W1 + 21 * W2 - 63 * n1 + 7 * (v1 + v2)) - G[K([(x - 3, t, z) for (x, t, z) in c if x >= 3])]
def L63(c):          # SC * 63 * L
    S = set(c); u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            if not any(q in S for q in ((x, 1, z), (x + 1, 1, z), (x - 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z + 1), (x, 1, z - 1))): u += 1
    return SC * (-378 - 756 + 63 * u) + side(c) + side([(z, t, x) for (x, t, z) in c])
def edge_sum(C, dims):
    """C: set of cells (c0, c1, c2), 1-indexed; dims = (m, n, h)"""
    tot = 0; npos = 0
    for g in range(3):          # the axis the edge runs along
        a, b = [k for k in range(3) if k != g]          # the two other axes: face A is across axis a, face B across axis b
        for sa in (0, 1):
            for sb in (0, 1):
                da = (lambda v: v) if sa == 0 else (lambda v, M=dims[a]: M + 1 - v); db = (lambda v: v) if sb == 0 else (lambda v, M=dims[b]: M + 1 - v)
                near = {}
                for c in C:
                    z, x = da(c[a]), db(c[b])
                    if x <= 4 and z <= 4: near.setdefault(c[g], []).append((x, z))
                for j in range(1, dims[g] - 1):
                    cb = [(x, t, z) for t in range(3) for (x, z) in near.get(j + t, [])]
                    tot += L63(cb); npos += 1
    return tot, npos
def gap(C, dims):
    m, n, h = dims; s, npos = edge_sum(C, dims)
    assert all(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3 for p, q in itertools.combinations(sorted(C), 2)) if len(C) < 400 else True
    return Fr(SC * 63 * (7 * len(C) - m * n * h) - s, SC * 63), Fr(s, SC * 63), npos
def greedy(dims, seed):
    rnd = random.Random(seed); cells = [(x, y, z) for x in range(1, dims[0] + 1) for y in range(1, dims[1] + 1) for z in range(1, dims[2] + 1)]; rnd.shuffle(cells)
    occ = set(); C = set()
    for c in cells:
        if c in occ: continue
        C.add(c)
        for dx in range(-2, 3):
            for dy in range(-2 + abs(dx), 3 - abs(dx)):
                r = 2 - abs(dx) - abs(dy)
                for dz in range(-r, r + 1): occ.add((c[0] + dx, c[1] + dy, c[2] + dz))
    return C
rows = []
for dims in ((6, 6, 6), (6, 7, 9), (8, 8, 8), (7, 10, 13), (10, 10, 10), (14, 14, 14), (6, 20, 20), (20, 20, 20), (8, 8, 40), (28, 28, 28)):
    best = None
    for t in range(7):
        C = {(x, y, z) for x in range(1, dims[0] + 1) for y in range(1, dims[1] + 1) for z in range(1, dims[2] + 1) if (x + 2 * y + 3 * z + t) % 7 == 0}
        gp, es, npos = gap(C, dims); rows.append(('tiling, shift %d' % t, dims, len(C), gp, es, npos))
    for seed in range(3):
        C = greedy(dims, seed); gp, es, npos = gap(C, dims); rows.append(('greedy, seed %d' % seed, dims, len(C), gp, es, npos))
for f, sides in (('/home/agent3/crosses/count3-3-6.json', ('6',)), ('/home/agent3/crosses/count3-7-8.json', ('7', '8'))):
    D = json.load(open(f))
    for s in sides:
        C = {(x + 1, y + 1, z + 1) for x, y, z in D[s]['centres']}; dims = (int(s),) * 3; gp, es, npos = gap(C, dims); rows.append(('the cube of 12 December', dims, len(C), gp, es, npos))
B = json.load(open('/home/agent3/crosses/density/reader-1/work/beam66-period52.json'))
for q in (1, 2, 7):
    C = {(x + 1, y + 1, z + 1 + 52 * r) for (x, y, z) in B['centres'] for r in range(q)}; dims = (6, 6, 52 * q); gp, es, npos = gap(C, dims); rows.append(('the reader\'s beam, %d periods' % q, dims, len(C), gp, es, npos))
worst = max(rows, key=lambda r: r[3])
for r in rows:
    if r[0].startswith('tiling') and r[0] != 'tiling, shift 0' and r is not worst: continue
    print('%-28s box %-14s centres %6d; 7|C| - cells = %6d; edge sum = %9.2f over %4d positions (a position: %7.4f); GAP = %8.2f' % (r[0], 'x'.join(str(d) for d in r[1]), r[2], 7 * r[2] - r[1][0] * r[1][1] * r[1][2], float(r[4]), r[5], float(r[4]) / r[5], float(r[3])))
print('the largest GAP over all %d arrangements: %.3f (%s, box %s); the largest edge sum a position: %.4f (the bound is 1/3 = 0.3333)' % (len(rows), float(worst[3]), worst[0], 'x'.join(str(d) for d in worst[1]), max(float(r[4]) / r[5] for r in rows)))
