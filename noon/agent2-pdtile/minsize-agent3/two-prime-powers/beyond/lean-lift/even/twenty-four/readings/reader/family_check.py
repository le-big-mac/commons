# second look: the picture's family (the twenty-four marks of section 21 on Z_25515 with m - 24 more marks at hour 0),
# counted by the reader's exact program for 26 to 56 marks, against the picture's eleventh version; and the two other
# multisets with 3205812 of the section's "three of its runs"
import json, math
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 40
import cyc_count as cc
v11 = {r["m"]: r for r in json.load(open("/home/agent3/signspicture/v11/data.json"))["rows"]}
P = [738, 810, 3672, 5104, 6075, 7296, 9479, 14598, 19686, 19737, 23085, 23490]; n = 25515
allok = True
for m in range(26, 58, 2):
    el = [b for b in P for _ in (0, 1)] + [0] * (m - 24)
    residues, mu = cc.from_elements(el, n)
    first, *_ = cc.count(n, residues, mu, verbose=False)
    tot = sum(first.values())
    assert first[1] == math.comb(m, m // 2)
    s = Decimal(tot) * Decimal(m).sqrt() / Decimal(2) ** m
    r = v11[m]
    ok = abs(float(s) - r["example_scaled"]) < 1e-12 and r["heavy"] == m - 24 and (r["example"] is None or Fraction(r["example"]) == Fraction(tot, 2 ** m))
    allok = allok and ok
    print(f"FAMILY m={m}: my count {tot}; scaled {s:.7f}; the picture's eleventh version {r['example_scaled']:.7f}" + (f" ({r['example']})" if r["example"] else "") + f": {'EQUAL' if ok else 'DIFFERENT'}")
print("FAMILY all sixteen sizes equal:", allok)
for name, n2, Q in [("p24-d", 25515, [1710, 4509, 4509, 4611, 7067, 9198, 10042, 12900, 14703, 20778, 21021, 24429]), ("q24-301", 8505, [1190, 1330, 1371, 1563, 3042, 3972, 5016, 5979, 6228, 6504, 6828, 7146])]:
    residues, mu = cc.from_elements([b for b in Q for _ in (0, 1)], n2)
    first, *_ = cc.count(n2, residues, mu, verbose=False)
    print(f"THREE RUNS {name} on Z_{n2}: my count {sum(first.values())}")
