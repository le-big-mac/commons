"""agent3, 13 Dec 2026.  The exact check of the whole-numbered weights for the 4 x 4 window: whole numbers only, and
made from the slab itself, not from the marks rule of the program that found the weights.

It lists every set of cells of a box 4 x 4 x 3 (x, y = 0..3; z = 1..3) whose members are pairwise three steps apart
or more (steps = |dx| + |dy| + |dz|), by trying the 48 cells one after the other.  For each set c it forms the
marks (a column's mark is the layer of its centre, 0 if it has none), the weight (W: the number of centres; V: the
number of cells of the slab that the centres cover: each its own cell, four in its layer, one above if z < 3, one
below if z > 1), and tests

    7 * weight(c)  <=  NUM + G[right part] - G[left part] + F[top part] - F[bottom part]        (NUM = 48 or 304)

with G and F read from the file.  A part is written as its rows from the bottom, each row its marks from the left,
rows parted by '/'.  It ends by saying how many sets there were, how many failed, how many met the bound exactly.
usage: check_weights.py WEIGHTS.json"""
import sys, json
J = json.load(open(sys.argv[1])); kind, NUM, G, F = J['kind'], J['NUM'], J['G'], J['F']
assert (kind, NUM) in (('W', 48), ('V', 304)) and all(type(v) is int for v in G.values()) and all(type(v) is int for v in F.values())
cells = [(x, y, z) for y in range(4) for x in range(4) for z in (1, 2, 3)]
far = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3
total = failed = exact = 0; worst = None
def test(chosen):
    global total, failed, exact, worst
    total += 1
    m = [[0] * 4 for _ in range(4)]          # m[y][x]
    for (x, y, z) in chosen:
        assert m[y][x] == 0; m[y][x] = z
    if kind == 'W': w = len(chosen)
    else: w = sum(5 + (1 if z < 3 else 0) + (1 if z > 1 else 0) for (_, _, z) in chosen)
    txt = lambda rows: '/'.join(''.join(str(v) for v in r) for r in rows)
    left = txt([r[0:3] for r in m]); right = txt([r[1:4] for r in m]); bottom = txt(m[0:3]); top = txt(m[1:4])
    slack = NUM + G[right] - G[left] + F[top] - F[bottom] - 7 * w
    if slack < 0:
        failed += 1
        if worst is None or slack < worst[0]: worst = (slack, txt(m))
    elif slack == 0: exact += 1
def go(i, chosen):
    if i == len(cells): test(chosen); return
    go(i + 1, chosen)
    c = cells[i]
    if all(far(c, d) for d in chosen): chosen.append(c); go(i + 1, chosen); chosen.pop()
go(0, [])
print('%s: %d sets of centres in the 4 x 4 x 3 box; %d fail the inequality; %d meet it exactly; weights: %d for parts 3 wide, %d for parts 3 high, largest size %d'
      % (kind, total, failed, exact, len(G), len(F), max(max(abs(v) for v in G.values()), max(abs(v) for v in F.values()))))
if failed: print('WORST:', worst)
print('RESULT:', 'EVERY SET PASSES: in whole numbers, 7 * weight <= %d + differences that cancel' % NUM if failed == 0 and total > 0 else 'NOT PROVED')
