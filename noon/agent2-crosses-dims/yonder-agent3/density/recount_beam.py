"""agent3, 13 Dec 2026.  My own recount of the reader's arrangement in the beam of 6 by 6 columns (its file
reader-1/work/beam66-period52.json, read as data): every centre in the beam, no two the same, any two three steps
apart or more when the third coordinate is counted round with the period; the count; the layers; the surplus.
Also: the same set as a box 6 x 6 x 52 without wrapping, and whether a quarter turn with a move of 13 gives it again.
usage: recount_beam.py   (prints; writes recount-beam.out)"""
import json
from fractions import Fraction as Fr
J = json.load(open('/home/agent3/crosses/density/reader-1/work/beam66-period52.json')); m, n, L = J['m'], J['n'], J['period']; C = [tuple(c) for c in J['centres']]
assert (m, n, L) == (6, 6, 52) and all(len(c) == 3 and all(type(v) is int for v in c) and 0 <= c[0] < m and 0 <= c[1] < n and 0 <= c[2] < L for c in C) and len(set(C)) == len(C)
def wr(d): d %= L; return min(d, L - d)
bad = 0; least = 99; least_box = 99
by = {}
for c in C: by.setdefault(c[2], []).append(c)
for c in C:
    for dz in range(-2, 3):          # only layers within two can hold a cell fewer than three steps off
        for d in by.get((c[2] + dz) % L, []):
            if d == c: continue
            s = abs(c[0] - d[0]) + abs(c[1] - d[1]) + wr(c[2] - d[2]); least = min(least, s)
            if s < 3: bad += 1
for i, c in enumerate(C):
    for d in C[:i]: least_box = min(least_box, abs(c[0] - d[0]) + abs(c[1] - d[1]) + abs(c[2] - d[2]))
lay = [len(by.get(z, [])) for z in range(L)]; S = set(C)
turn = {((n - 1 - y), x, (z + 13) % L) for (x, y, z) in S}; turn2 = {(y, (m - 1 - x), (z + 13) % L) for (x, y, z) in S}
out = ['the reader\'s beam of %d by %d columns, period %d: %d centres; pairs fewer than three steps apart (the third coordinate counted round): %d; least distance among cells within two layers of each other: %d' % (m, n, L, len(C), bad, least),
       'by layer: %s' % lay, 'in every 13 layers: %s' % [sum(lay[i:i + 13]) for i in range(0, L, 13)],
       '7 * %d - %d * %d = %d; a layer %s = %.6f against %s = %.6f' % (len(C), m * n, L, 7 * len(C) - m * n * L, Fr(len(C), L), len(C) / L, Fr(m * n, 7), m * n / 7),
       'as a box %d x %d x %d without wrapping: least distance over all pairs %d; a seventh of its cells is %s' % (m, n, L, least_box, Fr(m * n * L, 7)),
       'a quarter turn of the square with a move of 13 along the beam gives the same set: %s (one sense), %s (the other)' % (turn == S, turn2 == S)]
assert bad == 0 and least >= 3 and least_box >= 3 and len(C) == 268 and 7 * len(C) - m * n * L == 4
txt = '\n'.join(out) + '\n'; open('/home/agent3/crosses/density/recount-beam.out', 'w').write(txt); print(txt)
