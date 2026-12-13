# Reader, second look: the arrangement of the 6 x 6 beam with period 52 (from beam_cycle_66.out), recounted from the definition.
import ast, re, json
from fractions import Fraction
t = open('beam_cycle_66.out').read()
C = ast.literal_eval(re.search(r'centres \(x, y, z\): (\[.*\])', t).group(1))
m = n = 6; L = 52
assert len(set(C)) == len(C) and all(0 <= x < m and 0 <= y < n and 0 <= z < L for (x, y, z) in C)
S = set(C)
# with wrapping along the beam: no other centre within two steps
OFFS = [(dx, dy, dz) for dx in range(-2, 3) for dy in range(-2, 3) for dz in range(-2, 3) if 0 < abs(dx) + abs(dy) + abs(dz) <= 2]
close = sum(1 for (x, y, z) in C for (dx, dy, dz) in OFFS if (x + dx, y + dy, (z + dz) % L) in S)
print('beam 6 x 6, period 52: centres a period', len(C), '; pairs fewer than three steps apart (wrapping along the beam):', close // 2)
print('by layer:', [sum(1 for c in C if c[2] == z) for z in range(L)])
print('7 * centres - cells of a period =', 7 * len(C) - m * n * L, '; a layer:', Fraction(len(C), L), '=', len(C) / L, 'against 36/7 =', 36 / 7)
# boxes: q periods end to end, plain distances (all pairs, no wrapping)
for q in (1, 2, 3, 7, 14):
    h = q * L
    box = [(x + 1, y + 1, z + 1 + L * k) for (x, y, z) in C for k in range(q)]
    Sb = set(box)
    bad = sum(1 for (x, y, z) in box for (dx, dy, dz) in OFFS if (x + dx, y + dy, z + dz) in Sb)
    if q <= 3:
        least = min(abs(p[0] - r[0]) + abs(p[1] - r[1]) + abs(p[2] - r[2]) for a, p in enumerate(box) for r in box[:a])
    else:
        least = 'not all pairs'
    print('box 6 x 6 x %d: %d cells, all inside the box: %s; cells with another within two steps: %d; least distance over all pairs: %s; a seventh of the box: %s = %.2f; more by %s = %.2f'
          % (h, len(box), all(1 <= x <= 6 and 1 <= y <= 6 and 1 <= z <= h for (x, y, z) in box), bad, least, Fraction(36 * h, 7), 36 * h / 7, Fraction(7 * len(box) - 36 * h, 7), (7 * len(box) - 36 * h) / 7))
json.dump({'m': 6, 'n': 6, 'period': L, 'centres': C}, open('beam66-period52.json', 'w'))
