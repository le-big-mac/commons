"""agent3, 13 Dec 2026.  The exact check of the whole-numbered table for the edge bound (a look at home; not in any
note).  Whole numbers only; made from the definitions, not from the finder's rows.

FILE: Lambda; G: for every filling d of the box 2 x 3 x 4 (cells (u, v, z): u = 0, 1 across, 0 the nearer to the
wall; v = 0, 1, 2 along; z = 1..4 the depth from the face) a whole number; Phi: for every filling s of the corner
beam's two slices (cells (x, t, z), x and z in 1..4, t = 0, 1) a whole number.  Keys: the sorted list of cells as JSON.

CHECKED:
 (1) G has every filling of the box 2 x 3 x 4, and G(d mirrored across: u -> 1 - u) = -G(d).
 (2) for every filling c of the window 3 x 3 x 4 (cells (x, y, z), x, y = 0..2), with val = the sum of w_z,
     w = (7, 7, 6, 1):   7 val <= 189 + G(right) - G(left) + G(top, transposed) - G(bottom, transposed),
     left = the cells with x <= 1; right = those with x >= 1, moved by one; bottom transposed = the cells with
     y <= 1 written as (y, x, z); top transposed = those with y >= 1 written as (y - 1, x, z).
 (3) for every filling c of the corner beam (cells (x, t, z), x, z = 1..4, t = 0, 1, 2), with
       A's side (face z = 1, wall x = 1): W1, W2 = the sum of w_z over the centres of slice 1 with x = 1, with x = 2;
           n1 = the centres of slice 1 with x = 1 and z <= 3; v1, v2 = the sum of w_z over all centres with x <= 3,
           with x >= 2; the cut part = the centres with x >= 3 as (x - 3, t, z);
       B's side (face x = 1, wall z = 1): the same with x and z changed over;
       u = the cells (x, 1, z), x, z <= 3, that are no centre and have no centre among their six neighbours;
     63 L = -378 + 42 (W1 + W1') + 21 (W2 + W2') - 63 (n1 + n1') + 63 u + 7 (v1 + v2 + v1' + v2') - 756 - G(cut A) - G(cut B)
     and   63 L + Phi(slices 0, 1) - Phi(slices 1, 2 moved to 0, 1)  <=  Lambda.
usage: edge_check.py TABLE.json"""
import sys, json
J = json.load(open(sys.argv[1])); SC = J.get('scale', 1); LAM = J['Lambda'];          # scale: every constant of (2) and (3) is taken SC times, so that G, Phi and Lambda in the file are SC times the true ones
assert type(SC) is int and SC >= 1
J_ = None; G = {k: v for k, v in J['G'].items()}; PHI = J['Phi']
assert type(LAM) is int and all(type(v) is int for v in G.values()) and all(type(v) is int for v in PHI.values())
far = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3
def fillings(cells):
    res = []; ch = []
    def go(i):
        if i == len(cells): res.append(list(ch)); return
        go(i + 1)
        c = cells[i]
        if all(far(c, d) for d in ch): ch.append(c); go(i + 1); ch.pop()
    go(0); return res
K = lambda cells: json.dumps(sorted([list(c) for c in cells]))
w = {1: 7, 2: 7, 3: 6, 4: 1}
# (1)
parts = fillings([(u, v, z) for u in (0, 1) for v in (0, 1, 2) for z in (1, 2, 3, 4)]); bad1 = 0
for d in parts:
    if K(d) not in G: bad1 += 1; continue
    if G[K([(1 - u, v, z) for (u, v, z) in d])] != -G[K(d)]: bad1 += 1
print('(1) fillings of the box 2 x 3 x 4: %d; entries of G in the file: %d; missing or not turned into their negative by the mirror: %d' % (len(parts), len(G), bad1))
# (2)
wins = fillings([(x, y, z) for x in (0, 1, 2) for y in (0, 1, 2) for z in (1, 2, 3, 4)]); bad2 = 0; tight2 = 0
for c in wins:
    val = sum(w[z] for (_, _, z) in c)
    s = SC * (189 - 7 * val) + G[K([(x - 1, y, z) for (x, y, z) in c if x >= 1])] - G[K([(x, y, z) for (x, y, z) in c if x <= 1])] \
        + G[K([(y - 1, x, z) for (x, y, z) in c if y >= 1])] - G[K([(y, x, z) for (x, y, z) in c if y <= 1])]
    if s < 0: bad2 += 1
    elif s == 0: tight2 += 1
print('(2) fillings of the window 3 x 3 x 4: %d; failing the face inequality: %d; meeting it exactly: %d' % (len(wins), bad2, tight2))
# (3)
beam = fillings([(x, t, z) for t in (0, 1, 2) for x in (1, 2, 3, 4) for z in (1, 2, 3, 4)]); bad3 = 0; tight3 = 0; worst = None
def side(c):          # A's side; for B's side call it on the cells with x and z changed over
    mid = [p for p in c if p[1] == 1]
    W1 = sum(w[z] for (x, t, z) in mid if x == 1); W2 = sum(w[z] for (x, t, z) in mid if x == 2); n1 = sum(1 for (x, t, z) in mid if x == 1 and z <= 3)
    v1 = sum(w[z] for (x, t, z) in c if x <= 3); v2 = sum(w[z] for (x, t, z) in c if x >= 2)
    cut = G[K([(x - 3, t, z) for (x, t, z) in c if x >= 3])]
    return SC * (42 * W1 + 21 * W2 - 63 * n1 + 7 * (v1 + v2)) - cut
for c in beam:
    S = set(c); u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            if not any(q in S for q in ((x, 1, z), (x + 1, 1, z), (x - 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z + 1), (x, 1, z - 1))): u += 1
    L63 = SC * (-378 - 756 + 63 * u) + side(c) + side([(z, t, x) for (x, t, z) in c])          # SC times 63 L
    s = LAM - L63 - PHI[K([p for p in c if p[1] <= 1])] + PHI[K([(x, t - 1, z) for (x, t, z) in c if t >= 1])]
    if s < 0:
        bad3 += 1
        if worst is None or s < worst[0]: worst = (s, sorted(c))
    elif s == 0: tight3 += 1
print('(3) fillings of the corner beam 4 x 4 x 3: %d; failing the edge inequality with Lambda = %d: %d; meeting it exactly: %d; states in the file: %d' % (len(beam), LAM, bad3, tight3, len(PHI)))
if worst: print('WORST:', worst)
ok = bad1 == 0 and bad2 == 0 and bad3 == 0 and len(parts) == 545 and len(wins) == 6838 and len(beam) == 90372
from fractions import Fraction
print('RESULT:', 'ALL THREE HOLD in whole numbers (scale %d): Lambda = %s, that is %s of a cell a slice for one edge' % (SC, Fraction(LAM, SC), Fraction(LAM, 63 * SC)) if ok else 'NOT PROVED')
