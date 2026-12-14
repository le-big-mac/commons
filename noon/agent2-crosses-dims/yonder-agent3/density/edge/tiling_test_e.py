"""agent3, 13 Dec 2026.  The sharp test on the tiling for corner regions of two widths (home only).
A beam of M by M columns (cells (x, y, z), x, z = 1..M; unbounded along y, period 7), the tiling in its seven shifts.
The edges run along y; for such an edge face A (the wider corner region, WdA) is the face across x and face B the
face across z: a cell's local x is its distance from face B (its box z, or M + 1 - z), its local z its distance from
face A (its box x, or M + 1 - x).  For M >= 2 * max(WdA, WdB) - 2 the sum of 63 L over the four edges and the seven
positions must be exactly 0 for any table with (4) and (5).
usage: tiling_test_e.py TABLE.json"""
import sys, json
J = json.load(open(sys.argv[1])); SC = J['scale']; G = J['G']; WdA = J.get('WdA', J.get('Wd', 4)); WdB = J.get('WdB', J.get('Wd', 4)); w = {1: 7, 2: 7, 3: 6, 4: 1}
K = lambda cells: json.dumps(sorted([list(c) for c in cells]))
def L63(c):
    S = set(c); u = 0
    for x in (1, 2, 3):
        for z in (1, 2, 3):
            if not any(q in S for q in ((x, 1, z), (x + 1, 1, z), (x - 1, 1, z), (x, 0, z), (x, 2, z), (x, 1, z + 1), (x, 1, z - 1))): u += 1
    def side(cc, Wdx):
        m_of = lambda r: sum(1 for i in range(1, Wdx - 1) if i <= r <= i + 2)
        mid = [p for p in cc if p[1] == 1]
        W1 = sum(w[z] for (x, t, z) in mid if x == 1 and z <= 4); W2 = sum(w[z] for (x, t, z) in mid if x == 2 and z <= 4); n1 = sum(1 for (x, t, z) in mid if x == 1 and z <= 3)
        vals = sum(w[z] * m_of(x) for (x, t, z) in cc if z <= 4 and x <= Wdx)
        return SC * (42 * W1 + 21 * W2 - 63 * n1 + 7 * vals) - G[K([(x - (Wdx - 1), t, z) for (x, t, z) in cc if Wdx - 1 <= x <= Wdx and z <= 4])]
    return SC * (-378 - 189 * (WdA - 2) - 189 * (WdB - 2) + 63 * u) + side(c, WdA) + side([(z, t, x) for (x, t, z) in c], WdB)
ok = True; lo = 2 * max(WdA, WdB) - 2; cases = 0
for M in range(lo, lo + 6):
    for t in range(7):
        C = {(x, y, z) for x in range(1, M + 1) for z in range(1, M + 1) for y in range(7) if (x + 2 * y + 3 * z + t) % 7 == 0}; assert len(C) == M * M
        tot = 0
        for fx in (0, 1):
            for fz in (0, 1):
                D = [((M + 1 - z) if fz else z, y, (M + 1 - x) if fx else x) for (x, y, z) in C]          # (local x, along, local z)
                for j in range(7):
                    c = [(lx, tt, lz) for tt in range(3) for (lx, y, lz) in D if y == (j + tt) % 7 and ((lx <= WdA and lz <= 4) or (lx <= 4 and lz <= WdB))]
                    tot += L63(c)
        cases += 1
        if tot != 0: ok = False
        if t == 0 or tot != 0: print('widths %d and %d, beam %d by %d, the tiling with shift %d: the sum of %d*63*L over 4 edges and 7 positions = %d (must be 0)' % (WdA, WdB, M, M, t, SC, tot))
print('RESULT:', 'EXACTLY 0 in all %d cases' % cases if ok else 'A CASE IS NOT 0')
