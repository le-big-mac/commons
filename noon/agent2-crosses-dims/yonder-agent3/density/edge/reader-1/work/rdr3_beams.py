# Reader, third look: beams that repeat (no ends), in whole numbers, with the table of the third addendum.
# (a) the tiling, turned and mirrored, seven shifts: the sum of 63 L over the four edges and the period must be 0;
# (b) arrangements that are not the tiling (picked at random until no more fit, in a beam that repeats): the chain
#     63((sum of phi) - U) <= sum over the faces of ... <= sum of 63 L <= 0 must hold, each edge's sum being <= 0.
# usage: python -I -B rdr3_beams.py TABLE WDA WDB [solver-beam-json ...]
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr3_boxlib as bl
tab = bl.Table(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
print("WdA", tab.WDA, "WdB", tab.WDB, "S", tab.S, "Lambda", tab.LAM)
la = 2 * tab.WB + 2; lb = 2 * tab.WA + 2          # least MA (across the faces A), least MB
ok = True; n = 0
coefs = [(1, 2, 3), (1, 3, 2), (3, 1, 2), (2, 3, 1), (1, -2, 3), (2, -1, 3)]
shapes = [(la, lb), (la + 1, lb), (lb, lb), (lb + 1, lb + 1), (lb + 2, lb + 2), (lb + 3, lb + 3), (lb + 4, lb + 4), (lb + 5, lb + 5), (la, lb + 5), (la + 9, lb), (la + 3, lb + 8)]
for (MA, MB) in shapes:
    for coef in coefs:
        res = []
        for t in range(7):
            C = [(x, y, z) for x in range(1, MA + 1) for y in range(1, MB + 1) for z in range(7) if (coef[0] * x + coef[1] * y + coef[2] * z + t) % 7 == 0]
            total, surplus, worst, facegaps, esums = bl.beam_period(tab, MA, MB, 7, C)
            n += 1
            res.append((total, surplus, worst, tuple(facegaps), tuple(esums)))
            if total != 0 or surplus != 0 or any(g != 0 for g in facegaps) or worst > tab.LAM or (tab.LAM == 0 and any(e != 0 for e in esums)):
                ok = False
        print("beam %2d by %2d, tiling %-9s seven shifts: sums of S*63*L" % (MA, MB, ",".join(map(str, coef))), [r[0] for r in res], " S*63*((sum of phi) - U)", sorted(set(r[1] for r in res)),
              " largest left side of (9)", max(r[2] for r in res), " face gaps all 0:", all(all(g == 0 for g in r[3]) for r in res), " each edge's sum 0:", all(all(e == 0 for e in r[4]) for r in res))
print("the tiling: cases:", n, " every sum exactly 0, every face an equality, (9) never broken:", ok)

def near(Cs, c, P):
    x, y, z = c
    for dx in range(-2, 3):
        for dy in range(-2 + abs(dx), 3 - abs(dx)):
            r = 2 - abs(dx) - abs(dy)
            for dz in range(-r, r + 1):
                if (x + dx, y + dy, (z + dz) % P) in Cs: return True
    return False
bad = 0; m = 0; most = None
def other(name, MA, MB, P, C):
    global bad, m, most
    total, surplus, worst, facegaps, esums = bl.beam_period(tab, MA, MB, P, C)
    m += 1
    fine = surplus <= total and all(g <= 0 for g in facegaps) and worst <= tab.LAM and all(e <= tab.LAM * P for e in esums)
    if not fine: bad += 1
    if most is None or surplus > most[0]: most = (surplus / (63.0 * tab.S), name, MA, MB, P)
    print("%-22s beam %2d by %2d period %3d: centres %5d; (sum of phi) - U = %7.1f; sum of L = %9.3f; edge sums %s; face gaps <= 0: %s; %s" % (
        name, MA, MB, P, len(C), surplus / (63.0 * tab.S), total / (63.0 * tab.S), ["%.2f" % (e / (63.0 * tab.S)) for e in esums], all(g <= 0 for g in facegaps), "ok" if fine else "FAILS"))
for (MA, MB, P) in ((la, lb, 9), (la, lb, 20), (lb, lb, 13), (lb, lb, 31), (lb + 2, lb + 1, 16), (la + 1, lb + 3, 24), (lb, lb, 60)):
    for seed in range(4):
        rng = random.Random(seed)
        cells = [(x, y, z) for x in range(1, MA + 1) for y in range(1, MB + 1) for z in range(P)]
        rng.shuffle(cells)
        if seed >= 2:          # cells on the faces first
            cells.sort(key=lambda c: -((c[0] in (1, MA)) + (c[1] in (1, MB))))
        Cs = set()
        for c in cells:
            if not near(Cs, c, P): Cs.add(c)
        other("random:%d" % seed if seed < 2 else "faces-first:%d" % seed, MA, MB, P, sorted(Cs))
for fn in sys.argv[4:]:
    for rec in json.load(open(fn)):
        if rec["MA"] >= la and rec["MB"] >= lb and rec["P"] >= 3:
            other("solver(%s)" % rec["status"], rec["MA"], rec["MB"], rec["P"], [tuple(c) for c in rec["centres"]])
print("arrangements that are not the tiling:", m, " with a failure:", bad, " the largest (sum of phi) - U a period:", most)
