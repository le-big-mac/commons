"""agent3, 13 Dec 2026.  The exact check of a table for the edge bound with a corner region of any width Wd (home
only so far).  Whole numbers only; every filling is listed from the definition, cell after cell.

FILE: Wd; scale S; Lambda (S times the true number); G: for every filling d of the box 2 x 3 x 4 (cells [u, v, z]:
u = 0, 1 across, the nearer row first; v = 0, 1, 2 along; z = 1..4 the depth) S times its number; Phi: for every
filling of two neighbouring slices of the corner region (cells [x, t, z], t = 0, 1) S times its number.
The corner region of width Wd: the cells (x, z) with (x <= Wd and z <= 4) or (x <= 4 and z <= Wd); x is the
distance from face B (1 = on it), z the distance from face A.

CHECKED:
 (1) G has every filling of the box 2 x 3 x 4, and G(mirror: u -> 1 - u) = -G.
 (2) for every filling c of the window 3 x 3 x 4:  S * (7 val - 189) <= G(R) - G(L) + G(T) - G(B)   (as in the addendum).
 (3) for every filling c of the corner region in three slices t = 0, 1, 2 (cells pairwise three steps apart):
        S * 63 L(c) + Phi(slices 0, 1) - Phi(slices 1, 2)  <=  Lambda,   where, with W = Wd - 2,
     63 L = -378 - 378 W + [face A] + [face B] + 63 u,
     [face A] = 42 W1 + 21 W2 - 63 n1 + 7 * (the sum over the W windows of rows i..i+2 from the wall x = 1, i = 1..W,
                of the w_z of their centres of depth z <= 4) - G(cut part)/S,
        W1, W2: the w_z (depth z <= 4) of the centres of slice 1 in row x = 1, x = 2; n1: the centres of slice 1 with
        x = 1 and z <= 3; cut part: the centres with x = Wd - 1 or Wd and z <= 4, written [x - (Wd - 1), t, z];
     [face B]: the same with x and z changed over;
     u: the cells (x, 1, z), x, z <= 3, that are no centre and have no centre among their six neighbours.
SECOND FORM (check_e.py): the two faces may have different widths (WdA: rows x for face A; WdB: rows z for face B; a file with 'Wd' only has both
the same); in (3) the windows of face A are W_A = WdA - 2, those of face B are W_B = WdB - 2, 63 L = -378 - 189 W_A - 189 W_B + ..., and the cut parts
are the rows WdA - 1, WdA for face A and WdB - 1, WdB for face B.  It also prints the least Phi.
usage: check_e.py TABLE.json"""
import sys, json, time
t0 = time.time(); J = json.load(open(sys.argv[1])); WdA = J.get('WdA', J.get('Wd', 4)); WdB = J.get('WdB', J.get('Wd', 4)); Wd = max(WdA, WdB); S = J.get('scale', 1); LAM = J['Lambda']; G = J['G']; PHI = J['Phi']
assert type(Wd) is int and type(S) is int and type(LAM) is int and all(type(v) is int for v in G.values()) and all(type(v) is int for v in PHI.values())
far = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3
def fillings(cells):
    res = []; ch = []
    def go(i):
        if i == len(cells): res.append(list(ch)); return
        go(i + 1)
        c = cells[i]
        if all(far(c, d) for d in ch): ch.append(c); go(i + 1); ch.pop()
    go(0); return res
K = lambda cells: json.dumps(sorted([list(c) for c in cells])); w = {1: 7, 2: 7, 3: 6, 4: 1}
# (1) and (2): as in the addendum
parts = fillings([(u, v, z) for u in (0, 1) for v in (0, 1, 2) for z in (1, 2, 3, 4)]); bad1 = sum(1 for d in parts if K(d) not in G or G[K([(1 - u, v, z) for (u, v, z) in d])] != -G[K(d)])
wins = fillings([(x, y, z) for x in (0, 1, 2) for y in (0, 1, 2) for z in (1, 2, 3, 4)]); bad2 = tight2 = 0
for c in wins:
    s = S * (189 - 7 * sum(w[z] for (_, _, z) in c)) + G[K([(x - 1, y, z) for (x, y, z) in c if x >= 1])] - G[K([(x, y, z) for (x, y, z) in c if x <= 1])] + G[K([(y - 1, x, z) for (x, y, z) in c if y >= 1])] - G[K([(y, x, z) for (x, y, z) in c if y <= 1])]
    if s < 0: bad2 += 1
    elif s == 0: tight2 += 1
print('(1) parts: %d; entries of G: %d; missing or not turned into their negative by the mirror: %d' % (len(parts), len(G), bad1))
print('(2) fillings of the window: %d; failing: %d; meeting it exactly: %d' % (len(wins), bad2, tight2), flush=True)
# (3): the corner region, three slices; cells in the order slice 0, slice 1, slice 2
reg = [(x, z) for x in range(1, Wd + 1) for z in range(1, Wd + 1) if (x <= WdA and z <= 4) or (x <= 4 and z <= WdB)]; n = len(reg); WA = WdA - 2; WB = WdB - 2
cells = [(x, t, z) for t in (0, 1, 2) for (x, z) in reg]; N = len(cells); bit = {c: 1 << i for i, c in enumerate(cells)}
conf = [sum(1 << j for j in range(i) if not far(cells[i], cells[j])) for i in range(N)]
mA = lambda r: sum(1 for i in range(1, WA + 1) if i <= r <= i + 2); mB = lambda r: sum(1 for i in range(1, WB + 1) if i <= r <= i + 2)
cval = []          # what one centre adds to 63 L (without the cut parts and u): by its cell
for (x, t, z) in cells:
    v = 0
    if z <= 4: v += 7 * w[z] * mA(x)          # face A's windows
    if x <= 4: v += 7 * w[x] * mB(z)          # face B's windows
    if t == 1:
        if x == 1 and z <= 4: v += 42 * w[z]
        if x == 2 and z <= 4: v += 21 * w[z]
        if x == 1 and z <= 3: v -= 63
        if z == 1 and x <= 4: v += 42 * w[x]
        if z == 2 and x <= 4: v += 21 * w[x]
        if z == 1 and x <= 3: v -= 63
    cval.append(v)
cover = []          # for each of the nine cells: the cells of the region that cover it (itself and its neighbours)
for x in (1, 2, 3):
    for z in (1, 2, 3):
        cover.append(sum(bit[q] for q in ((x, 1, z), (x + 1, 1, z), (x - 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z + 1), (x, 1, z - 1)) if q in bit))
cutA = sum(bit[c] for c in cells if WdA - 1 <= c[0] <= WdA and c[2] <= 4); cutB = sum(bit[c] for c in cells if WdB - 1 <= c[2] <= WdB and c[0] <= 4)
GA, GB = {}, {}
for key, val in G.items():
    d = json.loads(key)
    GA[sum(bit[(u + WdA - 1, v, z)] for (u, v, z) in d)] = val          # part [u, v, z] -> cells (x = u + WdA - 1, t = v, z)
    GB[sum(bit[(z, v, u + WdB - 1)] for (u, v, z) in d)] = val          # for face B: the depth is x, the row is z
lowbits = (1 << n) - 1; PH = {}
for key, val in PHI.items():
    d = json.loads(key); PH[(sum(bit[(x, 0, z)] for (x, t, z) in d if t == 0), sum(bit[(x, 0, z)] for (x, t, z) in d if t == 1))] = val
const = S * (-378 - 189 * WA - 189 * WB); total = bad3 = tight3 = 0; worst = None
stack = [(0, 0)]
while stack:
    i, m = stack.pop()
    if i < N:
        stack.append((i + 1, m))
        if conf[i] & m == 0: stack.append((i + 1, m | (1 << i)))
        continue
    total += 1; v = 0; mm = m
    while mm:
        lb = mm & -mm; v += cval[lb.bit_length() - 1]; mm ^= lb
    u = 0
    for cm in cover:
        if m & cm == 0: u += 1
    s0 = m & lowbits; s1 = (m >> n) & lowbits; s2 = m >> (2 * n)
    slack = LAM - (const + S * (v + 63 * u) - GA[m & cutA] - GB[m & cutB]) - PH[(s0, s1)] + PH[(s1, s2)]
    if slack < 0:
        bad3 += 1
        if worst is None or slack < worst[0]: worst = (slack, [cells[k] for k in range(N) if m >> k & 1])
    elif slack == 0: tight3 += 1
print('(3) fillings of the corner region (widths %d for face A, %d for face B) in three slices: %d; failing the edge inequality with Lambda = %d/%d: %d; meeting it exactly: %d; states in the file: %d   (%.0f s)' % (WdA, WdB, total, LAM, S, bad3, tight3, len(PHI), time.time() - t0))
if worst: print('WORST:', worst)
from fractions import Fraction
ok = bad1 == 0 and bad2 == 0 and bad3 == 0 and len(parts) == 545 and len(wins) == 6838 and total > 0
print('largest size of an entry of G: %d; Phi runs from %d to %d (in units of 1/%d)' % (max(abs(v) for v in G.values()), min(PHI.values()), max(PHI.values()), S))
print('RESULT:', 'ALL THREE HOLD in whole numbers (widths %d and %d, scale %d): Lambda = %s, that is %s of a cell a slice for one edge' % (WdA, WdB, S, Fraction(LAM, S), Fraction(LAM, 63 * S)) if ok else 'NOT PROVED')
