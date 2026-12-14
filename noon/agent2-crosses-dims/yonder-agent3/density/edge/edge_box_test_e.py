"""agent3, 13 Dec 2026.  The edge reckoning of width Wd tried on arrangements in boxes (home only), in whole numbers.

For a box m x n x h with every side at least 2*Wd - 2 and cells C pairwise three steps apart, the reckoning says
   (7|C| - mnh)  <=  (the sum over the 12 edges and the positions j = 1 .. length - 2 along each of L)  +  GAPMAX,
   GAPMAX = (6 * K_face + 24 * 9 * 63) / 63,   K_face = 8 * 504 + 4 * W * W * 189 + 8 * W * g,   W = Wd - 2,
and, for each edge,   the sum of 63 L along it  <=  Lambda * (length - 2) + (largest Phi - least Phi).
L is computed from the box itself: for the edge where faces A and B meet, a cell's x is its distance from B (1 = on
it), z its distance from A, t runs along the edge; the corner region at position j is the centres with
(x <= Wd and z <= 4) or (x <= 4 and z <= Wd) in the slices j, j+1, j+2.
Arrangements: the tiling in seven shifts; cells picked at random until no more fit; cells on the most faces picked
first; the empty box; a centre at each corner; the cube of side 8 of 12 December.
SECOND FORM (edge_box_test_e.py): the two faces of an edge may have corner regions of different widths (WdA, WdB in the file); the wider one
(face A) is dealt round the edges: for an edge along x it is the face across z, along y the face across x, along z the face across y; and
K_face = 8 * 504 + 4 * W_A * W_B * 189 + 4 * (W_A + W_B) * g.  Sides at least 2 * max(WdA, WdB) - 2.
usage: edge_box_test_e.py TABLE.json"""
import sys, json, random, itertools
from fractions import Fraction as Fr
J = json.load(open(sys.argv[1])); WdA = J.get('WdA', J.get('Wd', 4)); WdB = J.get('WdB', J.get('Wd', 4)); Wd = max(WdA, WdB); SC = J['scale']; G = J['G']; LAM = J['Lambda']; WA = WdA - 2; WB = WdB - 2
g = max(abs(v) for v in G.values()); phis = list(J['Phi'].values()); frange = max(phis) - min(phis)
K = lambda cells: json.dumps(sorted([list(c) for c in cells])); w = {1: 7, 2: 7, 3: 6, 4: 1}
mA = lambda r: sum(1 for i in range(1, WA + 1) if i <= r <= i + 2); mB = lambda r: sum(1 for i in range(1, WB + 1) if i <= r <= i + 2)
def L63(c):          # SC * 63 * L for the corner region c: cells (x, t, z), t = 0, 1, 2
    S = set(c); u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            if not any(q in S for q in ((x, 1, z), (x + 1, 1, z), (x - 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z + 1), (x, 1, z - 1))): u += 1
    def side(cc, m_of, Wdx):          # the face whose depth is z and whose wall is x = 1, with its own windows and cut
        mid = [p for p in cc if p[1] == 1]
        W1 = sum(w[z] for (x, t, z) in mid if x == 1 and z <= 4); W2 = sum(w[z] for (x, t, z) in mid if x == 2 and z <= 4); n1 = sum(1 for (x, t, z) in mid if x == 1 and z <= 3)
        vals = sum(w[z] * m_of(x) for (x, t, z) in cc if z <= 4 and x <= Wdx)
        return SC * (42 * W1 + 21 * W2 - 63 * n1 + 7 * vals) - G[K([(x - (Wdx - 1), t, z) for (x, t, z) in cc if Wdx - 1 <= x <= Wdx and z <= 4])]
    return SC * (-378 - 189 * WA - 189 * WB + 63 * u) + side(c, mA, WdA) + side([(z, t, x) for (x, t, z) in c], mB, WdB)
def edge_sums(C, dims):
    res = []
    for gax in range(3):
        a, b = {0: (2, 1), 1: (0, 2), 2: (1, 0)}[gax]          # face A (the wider corner) is across axis a, face B across axis b: along x: A across z; along y: A across x; along z: A across y
        for sa in (0, 1):
            for sb in (0, 1):
                da = (lambda v: v) if sa == 0 else (lambda v, M=dims[a]: M + 1 - v); db = (lambda v: v) if sb == 0 else (lambda v, M=dims[b]: M + 1 - v)
                near = {}
                for c in C:
                    z, x = da(c[a]), db(c[b])
                    if (x <= WdA and z <= 4) or (x <= 4 and z <= WdB): near.setdefault(c[gax], []).append((x, z))
                tot = sum(L63([(x, t, z) for t in range(3) for (x, z) in near.get(j + t, [])]) for j in range(1, dims[gax] - 1))
                res.append((tot, dims[gax] - 2))
    return res
def is_arr(C):
    C = sorted(C); by = {}
    for c in C: by.setdefault(c[0], []).append(c)
    for c in C:
        for dx in (0, 1, 2):
            for d in by.get(c[0] + dx, []):
                if d > c and abs(c[0] - d[0]) + abs(c[1] - d[1]) + abs(c[2] - d[2]) < 3: return False
    return True
def greedy(dims, order):
    occ = set(); C = set()
    for c in order:
        if c in occ: continue
        C.add(c)
        for dx in range(-2, 3):
            for dy in range(-2 + abs(dx), 3 - abs(dx)):
                r = 2 - abs(dx) - abs(dy)
                for dz in range(-r, r + 1): occ.add((c[0] + dx, c[1] + dy, c[2] + dz))
    return C
lo = 2 * Wd - 2; GAPMAX = Fr(6 * (8 * 504 * SC + 4 * WA * WB * 189 * SC + 4 * (WA + WB) * g) + 24 * 9 * 63 * SC, 63 * SC)
rows = []; fail = 0
def trial(name, C, dims):
    global fail
    assert is_arr(C), name
    es = edge_sums(C, dims); m, n, h = dims; lhs = 7 * len(C) - m * n * h; tot = sum(e[0] for e in es)
    gap = Fr(lhs) - Fr(tot, 63 * SC); worst_edge = max(Fr(e[0] - LAM * e[1], 63 * SC) for e in es)          # how far an edge's sum is above Lambda a position
    bad = gap > GAPMAX or any(e[0] > LAM * e[1] + frange for e in es) or Fr(lhs) > Fr(LAM * (4 * (m + n + h) - 24) + 12 * frange, 63 * SC) + GAPMAX
    if bad: fail += 1
    rows.append((name, dims, len(C), lhs, float(Fr(tot, 63 * SC)), float(gap), float(worst_edge), bad))
for dims in ((lo, lo, lo), (lo, lo + 1, lo + 3), (lo + 2, lo + 2, lo + 2), (lo, 16, 16), (14, 14, 14), (lo, lo, 40), (21, 21, 21)):
    cells = [(x, y, z) for x in range(1, dims[0] + 1) for y in range(1, dims[1] + 1) for z in range(1, dims[2] + 1)]
    for t in range(7): trial('tiling, shift %d' % t, {c for c in cells if (c[0] + 2 * c[1] + 3 * c[2] + t) % 7 == 0}, dims)
    for seed in range(3):
        rnd = random.Random(seed); o = cells[:]; rnd.shuffle(o); trial('greedy, seed %d' % seed, greedy(dims, o), dims)
    nf = lambda c: sum(1 for k in range(3) if c[k] in (1, dims[k]))
    rnd = random.Random(7); o = cells[:]; rnd.shuffle(o); o.sort(key=lambda c: -nf(c)); trial('most faces first', greedy(dims, o), dims)
    trial('the empty box', set(), dims); trial('a centre at each corner', {(x, y, z) for x in (1, dims[0]) for y in (1, dims[1]) for z in (1, dims[2])}, dims)
if lo <= 8:
    D = json.load(open('/home/agent3/crosses/count3-7-8.json')); trial('the cube of 12 December', {(x + 1, y + 1, z + 1) for x, y, z in D['8']['centres']}, (8, 8, 8))
for r in rows:
    if r[0].startswith('tiling') and r[0] != 'tiling, shift 0' and not r[7]: continue
    print('%-26s box %-10s centres %5d; 7|C| - cells = %6d; edge sums = %9.2f; GAP = %9.2f; an edge above Lambda a position by at most %8.2f%s' % (r[0], 'x'.join(str(d) for d in r[1]), r[2], r[3], r[4], r[5], r[6], '   FAILS' if r[7] else ''))
print('widths %d and %d, table scale %d, Lambda %s; GAPMAX = %.2f; largest Phi less least = %.3f (true units), i.e. %.2f for an edge' % (WdA, WdB, SC, Fr(LAM, SC), float(GAPMAX), frange / SC, frange / (63 * SC)))
print('%d arrangements; the largest GAP %.2f; the largest excess of an edge %.2f; failures of the three lines: %d' % (len(rows), max(r[5] for r in rows), max(r[6] for r in rows), fail))
