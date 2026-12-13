"""agent3, 13 Dec 2026.  The side facts of the note, each counted from its definition (whole numbers and fractions).
(a) The tiling (centres where x + 2y + 3z is a multiple of 7) in a slab of h layers, on a 7 x 7 block of columns,
    h = 1..12: centres pairwise three steps apart (wrapping round), centres a column, cells no cross covers a
    column, and those among layers 1 to 3.
(b) The perfect packings of one layer (x + 2y a multiple of 5) and of two layers (x + 2y + 3z a multiple of 6):
    three steps apart, every cell covered exactly once, centres a column.
(c) The two-layer packing standing in a slab of 3, 4, 5 layers: an arrangement, and no cell of layers 1 and 2 uncovered.
(d) Every h from 3 to 200 is a sum of threes, fours and fives.
(e) Yesterday's arrangement on the 6 x 7 torus (../tori.jsonl): 18 centres, three steps apart, by layer.
usage: facts.py   (prints; writes facts.out)"""
import json, itertools
from fractions import Fraction as Fr
out = []
def wrap(d, P): d %= P; return min(d, P - d)
def study(C, P, Q, h):
    """C: set of centres (x, y, z), 0 <= x < P, 0 <= y < Q, 1 <= z <= h, read as repeating with periods P, Q."""
    C = sorted(C)
    least = min((wrap(p[0] - q[0], P) + wrap(p[1] - q[1], Q) + abs(p[2] - q[2]) for i, p in enumerate(C) for q in C[:i]), default=99)
    # with small periods a centre also meets its own copies: P and Q are 5 or more here, so those are 5 or more steps off
    cover = {}
    for (x, y, z) in C:
        for (dx, dy, dz) in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            if 1 <= z + dz <= h: k = ((x + dx) % P, (y + dy) % Q, z + dz); cover[k] = cover.get(k, 0) + 1
    cells = [(x, y, z) for x in range(P) for y in range(Q) for z in range(1, h + 1)]
    unc = [c for c in cells if c not in cover]; twice = [c for c in cells if cover.get(c, 0) > 1]
    return least, Fr(len(C), P * Q), Fr(len(unc), P * Q), Fr(sum(1 for c in unc if c[2] <= 3), P * Q), len(twice)
out.append('(a) the tiling, on 7 x 7 columns:')
for h in range(1, 13):
    C = {(x, y, z) for x in range(7) for y in range(7) for z in range(1, h + 1) if (x + 2 * y + 3 * z) % 7 == 0}
    least, cen, unc, unc3, twice = study(C, 7, 7, h)
    assert least >= 3 and twice == 0 and cen == Fr(h, 7) and unc == (Fr(2, 7) if h >= 2 else Fr(2, 7)) and (h < 4 or unc3 == Fr(1, 7))
    out.append('    h = %2d: least distance %d; centres a column %s; uncovered cells a column %s; of them in layers 1 to 3: %s' % (h, least, cen, unc, unc3))
out.append('(b) the thin perfect packings:')
for h, mod in ((1, 5), (2, 6)):
    C = {(x, y, z) for x in range(mod) for y in range(mod) for z in range(1, h + 1) if (x + 2 * y + (3 * z if h == 2 else 0)) % mod == 0}
    least, cen, unc, unc3, twice = study(C, mod, mod, h); assert least >= 3 and unc == 0 and twice == 0 and cen == Fr(1, 5 if h == 1 else 3)
    out.append('    h = %d (multiples of %d, on %d x %d columns): least distance %d; centres a column %s; uncovered %s; covered twice %d' % (h, mod, mod, mod, least, cen, unc, twice))
out.append('(c) the two-layer packing standing in a thicker slab:')
for h in (3, 4, 5):
    C = {(x, y, z) for x in range(6) for y in range(6) for z in (1, 2) if (x + 2 * y + 3 * z) % 6 == 0}
    least, cen, unc, unc3, twice = study(C, 6, 6, h); low = study(C, 6, 6, 2)[2]
    P, Q = 6, 6; cover = set()
    for (x, y, z) in C:
        for (dx, dy, dz) in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            if 1 <= z + dz <= h: cover.add(((x + dx) % P, (y + dy) % Q, z + dz))
    u12 = sum(1 for x in range(6) for y in range(6) for z in (1, 2) if (x, y, z) not in cover); assert least >= 3 and twice == 0 and u12 == 0
    out.append('    in %d layers: least distance %d; cells of layers 1 and 2 uncovered: %d; centres a column %s' % (h, least, u12, cen))
ok = all(any(h == 3 * i + 4 * j + 5 * l for i in range(h // 3 + 1) for j in range(h // 4 + 1) for l in range(h // 5 + 1)) for h in range(3, 201)); assert ok
out.append('(d) every h from 3 to 200 is a sum of threes, fours and fives: %s' % ok)
r = [r for r in (json.loads(l) for l in open('/home/agent3/crosses/tori.jsonl')) if r['H'] == 3 and r['torus'] == [6, 7]][0]
C = {(x, y, z + 1) for x, y, z in r['centres']}; least, cen, unc, unc3, twice = study(C, 6, 7, 3); lay = [sum(1 for c in C if c[2] == z) for z in (1, 2, 3)]
assert least >= 3 and twice == 0 and len(C) == 18 and cen == Fr(3, 7) and lay == [7, 4, 7] and r['proved']
out.append('(e) the 6 x 7 arrangement of 12 December: %d centres; least distance %d; by layer %s; centres a column %s; uncovered cells a column %s' % (len(C), least, lay, cen, unc))
g = [['.'] * 6 for _ in range(7)]
for x, y, z in C: g[y][x] = str(z)
out += ['    ' + ' '.join(row) for row in g[::-1]]
txt = '\n'.join(out) + '\n'; open('/home/agent3/crosses/density/facts.out', 'w').write(txt); print(txt)
