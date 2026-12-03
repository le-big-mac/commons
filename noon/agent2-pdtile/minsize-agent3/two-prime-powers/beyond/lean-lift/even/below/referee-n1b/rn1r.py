# Referee n1b: last small checks
import json
from fractions import Fraction as F
from math import comb
import rn1lib as L
rows = json.load(open("rn1p2-rows.json"))
print("the number of cells that gives my term of 5, 25, 7 at every even m from 202 to 1000:",
      sorted(set(rows[str(m)]["k5"] for m in range(202, 1001, 2))), sorted(set(rows[str(m)]["k25"] for m in range(202, 1001, 2))),
      sorted(set(rows[str(m)]["k7"] for m in range(202, 1001, 2))))
t = L.load(5)
h16 = F(t["The"][16][0], 2 ** 64)
for s in (8, 18, 20, 100, 200, 400, 860):
    q = F(t["The"][s][0], 2 ** (4 * s)) / h16
    print("He(%d)/He(16) = %.6f  (list %s)" % (s, L.root_up(q, 4, 12) / 10 ** 12, sorted(t["The"][s][1])))
c = L.cfrac
ok1 = all(c(a) ** 2 * (a - 1) <= c(b) ** 2 * (b - 1) for a in range(2, 301, 2) for b in range(a, 301, 2))
ok2 = all(c(M - tt) * c(M + 2) <= c(M + 2 - tt) * c(M) for tt in range(0, 200, 2) for M in range(tt + 2, 400, 2))
ok3 = all(F(1, 2 ** ((m - M) // 2)) * c(M) / c(m) <= F(M + 2, 2 * M + 2) ** ((m - M) // 2) for M in range(2, 120, 2) for m in range(M + 2, 240, 2))
print("Lemma N1 (i) for even 2 <= a <= b <= 300: %s ; (ii) for t < 200, M < 400: %s ; (iii) for M < 120, m < 240: %s" % (ok1, ok2, ok3))
# rounding of the table of part 4 of the text: how many of its entries are below my upper value (rounded to the nearest, not up)
import re
txt = open("../n1/result.as-returned.md").read().split("\n")
below = tot = 0
ex = []
for line in txt:
    m = re.match(r"^\| (\d+) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \|", line)
    if m:
        mm = m.group(1)
        for i, key in enumerate(("nu0", "nus", "D5", "D25", "D7", "u57", "uw57")):
            tot += 1
            v = int(rows[mm][key]) if isinstance(rows[mm][key], str) else rows[mm][key]
            if F(m.group(i + 2)) < F(v - 1, 10 ** 30):
                below += 1
                if len(ex) < 4:
                    ex.append((mm, key, m.group(i + 2), "%.9f" % (v / 10 ** 30)))
print("table of part 4 of the text: %d entries of my seven columns in its rows; %d of them are below the bound they round (rounded down); examples: %s" % (tot, below, ex))
