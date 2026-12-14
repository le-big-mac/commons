# Reader, second look: the tiling in a beam that repeats with period 7 (no ends): the sum of 63*L over the
# four edges and the seven positions, in whole numbers; also 63*((sum of phi) - U), the largest left side
# of (9), and for each face 63*(F - U_S) less the a(j) of its two walls.
# usage: python -I -B rdr2_tiling_beam.py TABLE WD [BEAMFILE for the regression at width 4]
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr2_boxlib as bl
tab = bl.Table(sys.argv[1], int(sys.argv[2]))
print("Wd", tab.WD, "S", tab.S, "Lambda", tab.LAM)
allzero = True
n = 0
coefs = [(1, 2, 3), (1, 3, 2), (3, 1, 2), (1, -2, 3), (2, -1, 3)]
shapes = [(M, M) for M in range(tab.minside, tab.minside + 6)] + [(tab.minside, tab.minside + 3), (tab.minside + 2, tab.minside + 7), (tab.minside + 13, tab.minside)]
for (M, N) in shapes:
    for coef in coefs:
        res = []
        for t in range(7):
            C = [(x, y, z) for x in range(1, M + 1) for y in range(1, N + 1) for z in range(7) if (coef[0] * x + coef[1] * y + coef[2] * z + t) % 7 == 0]
            total, surplus, worst, facegaps = bl.beam_period(tab, M, N, 7, C)
            n += 1
            res.append((total, surplus, worst <= tab.LAM, tuple(facegaps)))
            if total != 0 or surplus != 0 or any(g != 0 for g in facegaps) or worst > tab.LAM:
                allzero = False
        print("beam %2d by %2d, tiling %-9s seven shifts: sums of S*63*L" % (M, N, ",".join(map(str, coef))), [r[0] for r in res], " S*63*((sum of phi) - U)", sorted(set(r[1] for r in res)),
              " (9) at every position:", all(r[2] for r in res), " face gaps all 0:", all(all(g == 0 for g in r[3]) for r in res))
print("cases:", n, " every sum exactly 0, every face an equality, (9) never broken:", allzero)
if len(sys.argv) > 3:
    J = json.load(open(sys.argv[3]))
    C = [(x + 1, y + 1, z) for (x, y, z) in J["centres"]]
    total, surplus, worst, facegaps = bl.beam_period(tab, 6, 6, J["period"], C)
    print("the beam of 6 by 6 columns, period", J["period"], ": S*63*sum of L", total, " S*63*((sum of phi) - U)", surplus, " largest left side of (9)", worst, " face gaps", facegaps)
