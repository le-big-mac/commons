# Reader: the beam of 6 by 6 columns with its period 52 (no ends): the sum of 63*L over the four
# long edges and the 52 positions, in whole numbers, with the table of the file.
# usage: python -I -B rdr_beam_period.py TABLE BEAMFILE
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rdr_boxlib as bl

tab = bl.Table(sys.argv[1])
J = json.load(open(sys.argv[2]))
P = J["period"]
C = sorted(set((x + 1, y + 1, z) for (x, y, z) in J["centres"]))   # x, y from 1 to 6; z from 0 to P-1 (cyclic)
print("centres a period:", len(C), " period:", P)
Cs = set(C)
assert all(1 <= x <= 6 and 1 <= y <= 6 and 0 <= z < P for (x, y, z) in C)
# an arrangement of the beam?
bad = 0
for (x, y, z) in C:
    for dx in range(-2, 3):
        for dy in range(-2 + abs(dx), 3 - abs(dx)):
            r = 2 - abs(dx) - abs(dy)
            for dz in range(-r, r + 1):
                if (dx, dy, dz) != (0, 0, 0) and (x + dx, y + dy, (z + dz) % P) in Cs:
                    bad += 1
print("pairs less than three steps apart:", bad)
cov = set()
for (x, y, z) in C:
    for d in ((0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        q = (x + d[0], y + d[1], (z + d[2]) % P)
        if 1 <= q[0] <= 6 and 1 <= q[1] <= 6:
            assert q not in cov
            cov.add(q)
U = 36 * P - len(cov)
sumphi = sum((x == 1) + (x == 6) + (y == 1) + (y == 6) for (x, y, z) in C)
print("7|C| - 36*period =", 7 * len(C) - 36 * P, "  (sum of phi) - U =", sumphi - U, " sum of phi", sumphi, " U", U)

S = tab.S
total = 0
total_with_phi_ok = True
worst = None
for sa in (0, 1):          # face A: x = 1 or x = 6
    for sb in (0, 1):      # face B: y = 1 or y = 6
        esum = 0
        gsumA = gsumB = 0
        for j in range(P):
            beam = []
            for (x, y, z) in C:
                dA = x if sa == 0 else 7 - x
                dB = y if sb == 0 else 7 - y
                t = (z - j) % P
                if dA <= 4 and dB <= 4 and t <= 2:
                    beam.append((dB, t, dA))
            # u straight from the beam's own cover
            ubox = 0
            for xx in (1, 2, 3):
                for zz in (1, 2, 3):
                    cell = ((zz if sa == 0 else 7 - zz), (xx if sb == 0 else 7 - xx), (j + 1) % P)
                    if cell not in cov:
                        ubox += 1
            assert ubox == bl.u_from_beam(beam)
            L = bl.L_from_beam(tab, beam)
            left, ph, ph2 = bl.nine_left(tab, beam)
            if left > tab.LAM:
                total_with_phi_ok = False
            if worst is None or left > worst:
                worst = left
            esum += L
        print("edge", sa, sb, ": sum of S*63*L over the", P, "positions =", esum, " that is 63*L summed =", esum / S)
        total += esum
print("sum over the four edges, S-fold:", total, " so the sum of 63*L is", total // S if total % S == 0 else total / S, "; 63*4 =", 252)
print("exactly 252:", total == S * 252)
print("(9) at every position:", total_with_phi_ok, " largest left side", worst, "of", tab.LAM)
