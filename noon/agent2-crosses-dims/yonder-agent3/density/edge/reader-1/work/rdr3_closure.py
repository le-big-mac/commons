# Reader, third look: a remark tried.  A box of MA by MB by h cells (MA >= 8 across the faces B's rows, MB >= 10) holds an
# arrangement; put two empty layers after its h layers and let it repeat with period h + 2: an arrangement of the beam
# that repeats.  The reckoning for beams then says 7|C| <= MA*MB*(h + 2).  Tried here in whole numbers.
# usage: python -I -B rdr3_closure.py TABLE [solver-box-json ...]
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr3_boxlib as bl
tab = bl.Table(sys.argv[1])
n = bad = 0; closest = None
def near(Cs, c):
    x, y, z = c
    for dx in range(-2, 3):
        for dy in range(-2 + abs(dx), 3 - abs(dx)):
            r = 2 - abs(dx) - abs(dy)
            for dz in range(-r, r + 1):
                if (x + dx, y + dy, z + dz) in Cs: return True
    return False
def trial(name, MA, MB, h, C):
    """C: cells (a, b, t), 1 <= a <= MA, 1 <= b <= MB, 1 <= t <= h"""
    global n, bad, closest
    P = h + 2
    Cp = [(a, b, t - 1) for (a, b, t) in C]
    total, surplus, worst, facegaps, esums = bl.beam_period(tab, MA, MB, P, Cp)
    n += 1
    ok = surplus <= total <= 0 and all(g <= 0 for g in facegaps) and worst <= 0 and all(e <= 0 for e in esums) and 7 * len(C) <= MA * MB * P
    if not ok: bad += 1
    room = (MA * MB * P - 7 * len(C)) / 7.0
    if closest is None or room < closest[0]: closest = (room, name, MA, MB, h, len(C))
    print("%-26s box %2d by %2d by %3d: centres %4d; a seventh of the cells of h + 2 layers %8.2f; (sum of phi) - U a period %7.1f <= sum of L %9.3f <= 0: %s" % (
        name, MA, MB, h, len(C), MA * MB * P / 7.0, surplus / (63.0 * tab.S), total / (63.0 * tab.S), "ok" if ok else "FAILS"))
for (MA, MB) in ((8, 10), (9, 10), (10, 10), (8, 13), (11, 12)):
    for h in (1, 2, 3, 5, 8, 14, 33):
        cells = [(a, b, t) for a in range(1, MA + 1) for b in range(1, MB + 1) for t in range(1, h + 1)]
        for s in range(3):
            trial("tiling+%d" % s, MA, MB, h, [c for c in cells if (c[0] + 2 * c[1] + 3 * c[2] + s) % 7 == 0])
        for seed in range(3):
            rng = random.Random(seed); o = cells[:]; rng.shuffle(o)
            if seed == 2: o.sort(key=lambda c: -((c[0] in (1, MA)) + (c[1] in (1, MB)) + (c[2] in (1, h))))
            Cs = set()
            for c in o:
                if not near(Cs, c): Cs.add(c)
            trial("random:%d" % seed if seed < 2 else "faces-first", MA, MB, h, sorted(Cs))
        if h == 1:          # the one-layer packing
            trial("one layer, x + 2y", MA, MB, 1, [c for c in cells if (c[0] + 2 * c[1]) % 5 == 0])
        if h == 2:          # the two-layer packing
            trial("two layers, x+2y+3z", MA, MB, 2, [c for c in cells if (c[0] + 2 * c[1] + 3 * c[2]) % 6 == 0])
for fn in sys.argv[2:]:
    for rec in json.load(open(fn)):
        d = rec["dims"]; C = [tuple(c) for c in rec["centres"]]
        for axis in range(3):
            a, b = [k for k in range(3) if k != axis]
            for (ia, ib) in ((a, b), (b, a)):
                if d[ia] >= 8 and d[ib] >= 10:
                    trial("solver:" + rec["name"][:14], d[ia], d[ib], d[axis], [(c[ia], c[ib], c[axis]) for c in C])
print("arrangements tried:", n, " with a failure:", bad, " the least room under MA*MB*(h + 2)/7:", closest)
