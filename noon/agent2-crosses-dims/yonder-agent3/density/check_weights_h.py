"""agent3, 13 Dec 2026.  The exact check of whole-numbered weights for a window bound, for any number of layers:
whole numbers only, and made from the slab itself, not from the column rules of the program that found the weights.

It reads h, a, b, the layer weights w and the tables G and F from the file, and lists every set of cells of a box
a x b x h (x = 0..a-1, y = 0..b-1, z = 1..h) whose members are pairwise three steps apart or more
(steps = |dx| + |dy| + |dz|), by trying the cells one after the other.  For each set c: val(c) = the sum of w_z
over its cells; its four parts (without the last column, without the first column, without the top row, without
the bottom row) as text; and the test

    7 * val(c)  <=  a*b*(w_1 + ... + w_h) + G[right part] - G[left part] + F[top part] - F[bottom part].

A part is written row by row from the bottom (y upward), rows parted by '/', the columns of a row from the left
parted by ',', a column as its layers in a row ('0' if it has no centre).  A part that the file does not have ends
the run with an error.  It also says whether the tiling (x + 2y + 3z a multiple of 7) meets the bound exactly on
all seven of its windows, which shows that the bound cannot be lowered.
usage: check_weights_h.py WEIGHTS.json"""
import sys, json
J = json.load(open(sys.argv[1])); h, a, b, w, G, F = J['h'], J['a'], J['b'], J['w'], J['G'], J['F']
assert len(w) == h and all(type(v) is int for v in w) and all(type(v) is int for v in G.values()) and all(type(v) is int for v in F.values())
NUM = a * b * sum(w); assert J['NUM'] == NUM
cells = [(x, y, z) for y in range(b) for x in range(a) for z in range(1, h + 1)]
far = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) >= 3
txt = lambda rows: '/'.join(','.join(''.join(str(z) for z in c) or '0' for c in r) for r in rows)
def slack_of(chosen):
    m = [[[] for _ in range(a)] for _ in range(b)]          # m[y][x]: the layers of the column's centres
    for (x, y, z) in chosen: m[y][x].append(z)
    for r in m:
        for c in r: c.sort()
    v = sum(w[z - 1] for (_, _, z) in chosen)
    return NUM + G[txt([r[1:] for r in m])] - G[txt([r[:-1] for r in m])] + F[txt(m[1:])] - F[txt(m[:-1])] - 7 * v
total = failed = exact = 0; worst = None
def go(i, chosen):
    global total, failed, exact, worst
    if i == len(cells):
        total += 1; s = slack_of(chosen)
        if s < 0:
            failed += 1
            if worst is None or s < worst[0]: worst = (s, sorted(chosen))
        elif s == 0: exact += 1
        return
    go(i + 1, chosen)
    c = cells[i]
    if all(far(c, d) for d in chosen): chosen.append(c); go(i + 1, chosen); chosen.pop()
go(0, [])
til = [slack_of([(x, y, z) for (x, y, z) in cells if (x + 2 * y + 3 * z + t) % 7 == 0]) for t in range(7)]
print('h = %d, window %d x %d, layer weights %s: %d sets of centres in the box; %d fail the inequality; %d meet it exactly; %d + %d weights, largest size %d'
      % (h, a, b, w, total, failed, exact, len(G), len(F), max(max(abs(v) for v in G.values()), max(abs(v) for v in F.values()))))
print('the tiling\'s seven windows: slack', til, '(their sum must be 0 for the bound to be met by the tiling: %s)' % ('it is' if sum(til) == 0 else 'IT IS NOT'))
if failed: print('WORST:', worst)
print('RESULT:', ('EVERY SET PASSES: 7 * (sum of w_z over the centres) <= %d + differences that cancel; so at most %d/7 a column' % (NUM, sum(w))) if failed == 0 and total > 0 else 'NOT PROVED')
