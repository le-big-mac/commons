# Referee n1b: the designed five-cell list (1^5),(1^5),(2),(2),(m-14) against my single-size term of 25 and sa's Direct(5,2,m)
import json
from fractions import Fraction as F
import rn1lib as L
rows = json.load(open("rn1p2-rows.json"))
sa = {r["m"]: r for r in json.load(open("../sa/sanum2-10-200.json"))}
c = L.cfrac
out = []
for m in range(150, 201, 2):
    v = float(c(m - 14) / 1024 / c(m))
    d = int(rows[str(m)]["D25"]) / 10 ** 30
    s = sa[m]["g25direct"] / float(c(m))
    assert v <= d
    out.append((v / d, m, v, d, s))
print("list value over my term of 25: least %.6f at %d, largest %.6f at %d" % (min(out)[0], min(out)[1], max(out)[0], max(out)[1]))
for r, m, v, d, s in out:
    if m in (150, 200):
        print("m = %d: the list's prod a - prod b = %.9f of C ; my term of 25 = %.9f ; sa's Direct(5,2,m)/c_m = %.9f" % (m, v, d, s))
for m in (202, 400, 1000):
    v = float(c(m - 14) / 1024 / c(m))
    d = int(rows[str(m)]["D25"]) / 10 ** 30
    print("m = %d: the list %.9f ; my term of 25 at the single m %.9f ; quotient %.6f ; K_5(5; 202) = 0.001057134 is %.4f times the list" % (m, v, d, v / d, 0.001057134081 / v))
